// pw-cdp: a tiny stand-in for playwright-core, enough for the Tapkasa screenshot scripts (store/shots/capture.mjs,
// store/shots/cpp-shots.mjs). It starts the locally installed Google Chrome headless with its own temporary profile
// (never the user's profile), talks to it over the Chrome DevTools Protocol with Node's built-in WebSocket (Node 22+)
// and needs no npm packages and no downloads.
//
//   PLAYWRIGHT_CORE=$PWD/store/tool/pw-cdp/index.mjs node store/shots/cpp-shots.mjs --pages de-tombola --step capture --out <dir>
//
// Implemented subset (same behaviour as Playwright where the scripts rely on it):
//   chromium.launch({ headless })                               -> browser   (env CHROME_PATH overrides the Chrome binary)
//   browser.newContext({ viewport, deviceScaleFactor, isMobile, hasTouch }), browser.close()
//   context.addInitScript(fn, arg), context.newPage(), context.close()
//   page.addInitScript(fn, arg), page.goto(url) (waits for load), page.evaluate(fn|string, arg),
//   page.waitForTimeout(ms), page.waitForFunction(fn|string, arg, { timeout }), page.screenshot({ path }) (viewport,
//   device pixels, caret hidden), page.on('pageerror', cb), page.close()
//   page.locator(css).first()/.nth(i)/.click({ timeout })/.fill(value)
// Selectors are plain CSS only. click() waits until the element exists, is visible, enabled and has not moved for two
// animation frames, scrolls it into view the way Playwright does (including its retries when something covers the
// element) and clicks its centre with real mouse events. fill() focuses, selects the content and inserts the text like typing.
// Every Chrome this module starts is closed by browser.close() and, as a safety net, when the Node process exits.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const CHROME = process.env.CHROME_PATH || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const DEFAULT_TIMEOUT = 30000;
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
const fnSource = (fn, arg) => (typeof fn === 'function' ? `(${fn})(${arg === undefined ? '' : JSON.stringify(arg)})` : String(fn));

class Connection {
  constructor(ws) {
    this.ws = ws; this.id = 0; this.pending = new Map(); this.listeners = new Map();
    ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(typeof ev.data === 'string' ? ev.data : Buffer.from(ev.data).toString('utf8'));
      if (msg.id !== undefined) {
        const p = this.pending.get(msg.id); if (!p) return; this.pending.delete(msg.id);
        if (msg.error) p.reject(new Error(`${p.method}: ${msg.error.message}`)); else p.resolve(msg.result);
      } else {
        for (const cb of this.listeners.get((msg.sessionId || '') + '|' + msg.method) || []) cb(msg.params);
      }
    });
    ws.addEventListener('close', () => { for (const p of this.pending.values()) p.reject(new Error('CDP connection closed')); this.pending.clear(); });
  }
  send(method, params = {}, sessionId) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject, method });
      this.ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
    });
  }
  on(sessionId, method, cb) {
    const k = (sessionId || '') + '|' + method;
    if (!this.listeners.has(k)) this.listeners.set(k, []);
    this.listeners.get(k).push(cb);
  }
  off(sessionId, method, cb) {
    const k = (sessionId || '') + '|' + method, a = this.listeners.get(k) || [], i = a.indexOf(cb);
    if (i >= 0) a.splice(i, 1);
  }
}

class Locator {
  constructor(page, selector, index = 0) { this.page = page; this.selector = selector; this.index = index; }
  first() { return new Locator(this.page, this.selector, 0); }
  nth(i) { return new Locator(this.page, this.selector, i); }
  async click(opts = {}) {
    // Playwright's order: wait until the element is visible, enabled and stable; scroll it into view (first try:
    // Chrome's DOM.scrollIntoViewIfNeeded; when the centre is covered, retry with scrollIntoView end/center/start in
    // turn after 0/20/100/100/500 ms, like Playwright, which can also scroll the page itself by the odd pixel); then
    // click at the centre with mouse events.
    const p = this.page, deadline = Date.now() + (opts.timeout ?? DEFAULT_TIMEOUT);
    const SCROLL = [null, { block: 'end', inline: 'end' }, { block: 'center', inline: 'center' }, { block: 'start', inline: 'start' }];
    const WAIT = [0, 20, 100, 100, 500];
    let last = 'not found', retry = 0;
    const late = () => { if (Date.now() > deadline) throw new Error(`locator(${JSON.stringify(this.selector)}).nth(${this.index}).click: timeout, ${last}`); };
    while (true) {
      if (retry) await sleep(WAIT[Math.min(retry - 1, WAIT.length - 1)]);
      const st = await p._eval(async ([sel, idx]) => {
        const el = document.querySelectorAll(sel)[idx];
        if (!el) return 'not found';
        const box = el.getBoundingClientRect();
        if (getComputedStyle(el).visibility !== 'visible' || !box.width || !box.height) return 'not visible';
        if (el.disabled || el.getAttribute('aria-disabled') === 'true') return 'disabled';
        const frame = () => new Promise((res) => requestAnimationFrame(() => res()));
        await frame(); const a = el.getBoundingClientRect(); await frame(); const b = el.getBoundingClientRect();
        if (a.x !== b.x || a.y !== b.y || a.width !== b.width || a.height !== b.height) return 'not stable';
        return '';
      }, [this.selector, this.index]);
      if (st) { last = st; late(); await sleep(st === 'not stable' ? 0 : 50); continue; }
      const how = SCROLL[retry % SCROLL.length];
      if (how) {
        await p._eval(([sel, idx, o]) => { const el = document.querySelectorAll(sel)[idx]; if (el) el.scrollIntoView(o); }, [this.selector, this.index, how]);
      } else {
        const h = await p._send('Runtime.evaluate', { expression: `document.querySelectorAll(${JSON.stringify(this.selector)})[${this.index}]` });
        if (h.result && h.result.objectId) {
          await p._send('DOM.scrollIntoViewIfNeeded', { objectId: h.result.objectId }).catch(() => { });
          await p._send('Runtime.releaseObject', { objectId: h.result.objectId }).catch(() => { });
        }
      }
      const r = await p._eval(([sel, idx]) => {
        const el = document.querySelectorAll(sel)[idx];
        if (!el) return { err: 'not found' };
        const b = el.getBoundingClientRect();
        const x = b.x + b.width / 2, y = b.y + b.height / 2, hit = document.elementFromPoint(x, y);
        if (!hit || !(hit === el || el.contains(hit))) return { err: 'covered by ' + (hit ? hit.tagName.toLowerCase() + (hit.className ? '.' + String(hit.className).split(' ')[0] : '') : 'nothing') };
        return { x, y };
      }, [this.selector, this.index]);
      if (!r.err) { await p._mouseClick(r.x, r.y); return; }
      last = r.err; retry++; late();
      if (process.env.PW_CDP_DEBUG) console.error(`pw-cdp: ${this.selector} ${r.err}, retry ${retry}`);
    }
  }
  async fill(value, opts = {}) {
    const p = this.page, deadline = Date.now() + (opts.timeout ?? DEFAULT_TIMEOUT);
    while (true) {
      const r = await p._eval(([sel, idx]) => {
        const el = document.querySelectorAll(sel)[idx];
        if (!el) return 'not found';
        const box = el.getBoundingClientRect();
        if (!box.width || !box.height || getComputedStyle(el).visibility !== 'visible') return 'not visible';
        if (el.disabled || el.readOnly) return 'not editable';
        el.focus();
        if (typeof el.select === 'function') el.select();
        else { const rg = document.createRange(); rg.selectNodeContents(el); const s = getSelection(); s.removeAllRanges(); s.addRange(rg); }
        return '';
      }, [this.selector, this.index]);
      if (!r) break;
      if (Date.now() > deadline) throw new Error(`locator(${JSON.stringify(this.selector)}).fill: timeout, ${r}`);
      await sleep(50);
    }
    if (value) await p._send('Input.insertText', { text: value });
    else await p._send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Delete', code: 'Delete', windowsVirtualKeyCode: 46 }).then(() => p._send('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Delete', code: 'Delete', windowsVirtualKeyCode: 46 }));
  }
}

class Page {
  constructor(ctx, targetId, sessionId) {
    this.ctx = ctx; this.conn = ctx.browser.conn; this.targetId = targetId; this.sessionId = sessionId; this.handlers = { pageerror: [] };
    this.conn.on(sessionId, 'Runtime.exceptionThrown', ({ exceptionDetails: d }) => {
      const msg = (d.exception && (d.exception.description || d.exception.value)) || d.text || 'error';
      const err = new Error(String(msg).split('\n')[0].replace(/^\w*Error: /, '')); err.stack = String(msg);
      for (const cb of this.handlers.pageerror) cb(err);
    });
  }
  _send(method, params) { return this.conn.send(method, params, this.sessionId); }
  async _init(opts, scripts) {
    await this._send('Page.enable'); await this._send('Runtime.enable');
    if (opts.viewport) {
      const { width, height } = opts.viewport;
      await this._send('Emulation.setDeviceMetricsOverride', { width, height, screenWidth: width, screenHeight: height,
        deviceScaleFactor: opts.deviceScaleFactor || 1, mobile: !!opts.isMobile,
        screenOrientation: width > height ? { angle: 90, type: 'landscapePrimary' } : { angle: 0, type: 'portraitPrimary' } });
    }
    if (opts.hasTouch) await this._send('Emulation.setTouchEmulationEnabled', { enabled: true, maxTouchPoints: 1 });
    for (const s of scripts) await this._send('Page.addScriptToEvaluateOnNewDocument', { source: s });
  }
  on(event, cb) { if (!this.handlers[event]) throw new Error('pw-cdp: unsupported event ' + event); this.handlers[event].push(cb); return this; }
  async addInitScript(fn, arg) { await this._send('Page.addScriptToEvaluateOnNewDocument', { source: fnSource(fn, arg) }); }
  async goto(url, opts = {}) {
    const timeout = opts.timeout ?? DEFAULT_TIMEOUT;
    let cb; const loaded = new Promise((res) => { cb = res; this.conn.on(this.sessionId, 'Page.loadEventFired', cb); });
    const r = await this._send('Page.navigate', { url });
    if (r.errorText) { this.conn.off(this.sessionId, 'Page.loadEventFired', cb); throw new Error(`goto ${url}: ${r.errorText}`); }
    const t = sleep(timeout).then(() => { throw new Error(`goto ${url}: load timeout`); });
    try { await Promise.race([loaded, t]); } finally { this.conn.off(this.sessionId, 'Page.loadEventFired', cb); }
    return null;
  }
  // Evaluate a function (with one serialisable argument) or an expression; awaits promises, returns JSON-able values.
  async _eval(fn, arg) {
    const expr = `(async () => { const __r = await (${fnSource(fn, arg)}); try { return __r === undefined ? undefined : JSON.parse(JSON.stringify(__r)); } catch (e) { return undefined; } })()`;
    const r = await this._send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true, userGesture: true });
    if (r.exceptionDetails) {
      const d = r.exceptionDetails;
      throw new Error('evaluate: ' + ((d.exception && (d.exception.description || d.exception.value)) || d.text));
    }
    return r.result.value;
  }
  evaluate(fn, arg) { return this._eval(fn, arg); }
  waitForTimeout(ms) { return sleep(ms); }
  async waitForFunction(fn, arg, opts = {}) {
    const deadline = Date.now() + (opts.timeout ?? DEFAULT_TIMEOUT);
    while (true) {
      const v = await this._eval(fn, arg === null ? undefined : arg).catch(() => undefined);
      if (v) return v;
      if (Date.now() > deadline) throw new Error('waitForFunction: timeout');
      await sleep(opts.polling && typeof opts.polling === 'number' ? opts.polling : 50);
    }
  }
  async _mouseClick(x, y) {
    await this._send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y, button: 'none' });
    await this._send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', buttons: 1, clickCount: 1 });
    await this._send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', buttons: 0, clickCount: 1 });
  }
  locator(selector) { return new Locator(this, selector, 0); }
  async screenshot(opts = {}) {
    // Like Playwright's default caret: 'hide'.
    await this._eval(() => { const s = document.createElement('style'); s.id = '__pwcdp_caret'; s.textContent = '*,*::before,*::after{caret-color:transparent!important}'; (document.head || document.documentElement).appendChild(s); });
    await this._eval(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
    const r = await this._send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false, fromSurface: true });
    await this._eval(() => { const s = document.getElementById('__pwcdp_caret'); if (s) s.remove(); });
    const buf = Buffer.from(r.data, 'base64');
    if (opts.path) { fs.mkdirSync(path.dirname(opts.path), { recursive: true }); fs.writeFileSync(opts.path, buf); }
    return buf;
  }
  async close() {
    if (this.closed) return; this.closed = true;
    await this.conn.send('Target.closeTarget', { targetId: this.targetId }).catch(() => { });
  }
}

class Context {
  constructor(browser, id, opts) { this.browser = browser; this.id = id; this.opts = opts; this.scripts = []; this.pages = []; }
  async addInitScript(fn, arg) {
    const src = fnSource(fn, arg); this.scripts.push(src);
    for (const p of this.pages) await p._send('Page.addScriptToEvaluateOnNewDocument', { source: src });
  }
  async newPage() {
    const conn = this.browser.conn;
    const { targetId } = await conn.send('Target.createTarget', { url: 'about:blank', browserContextId: this.id });
    const { sessionId } = await conn.send('Target.attachToTarget', { targetId, flatten: true });
    const p = new Page(this, targetId, sessionId);
    await p._init(this.opts, this.scripts);
    this.pages.push(p);
    return p;
  }
  async close() {
    for (const p of this.pages) await p.close();
    await this.browser.conn.send('Target.disposeBrowserContext', { browserContextId: this.id }).catch(() => { });
  }
}

class Browser {
  constructor(proc, conn, dir) { this.proc = proc; this.conn = conn; this.dir = dir; }
  async newContext(opts = {}) {
    const { browserContextId } = await this.conn.send('Target.createBrowserContext', { disposeOnDetach: true });
    return new Context(this, browserContextId, opts);
  }
  async close() {
    if (this.closed) return; this.closed = true;
    const exited = new Promise((r) => { if (this.proc.exitCode !== null) r(); else this.proc.once('exit', r); });
    await this.conn.send('Browser.close').catch(() => { });
    await Promise.race([exited, sleep(5000)]);
    if (this.proc.exitCode === null) { this.proc.kill('SIGKILL'); await Promise.race([exited, sleep(2000)]); }
    fs.rmSync(this.dir, { recursive: true, force: true });
    LIVE.delete(this);
  }
}

const LIVE = new Set();
process.on('exit', () => {
  for (const b of LIVE) { try { b.proc.kill('SIGKILL'); } catch (e) { } try { fs.rmSync(b.dir, { recursive: true, force: true }); } catch (e) { } }
});
for (const sig of ['SIGINT', 'SIGTERM']) process.on(sig, () => process.exit(130));

export const chromium = {
  async launch(opts = {}) {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'pw-cdp-profile-'));
    // Flags as Playwright passes them for headless Chrome where they change what pages see or render.
    const args = [
      `--user-data-dir=${dir}`, '--remote-debugging-port=0', '--no-first-run', '--no-default-browser-check',
      '--disable-extensions', '--disable-component-extensions-with-background-pages', '--disable-background-networking',
      '--disable-sync', '--disable-default-apps', '--disable-component-update', '--disable-client-side-phishing-detection',
      '--disable-breakpad', '--disable-dev-shm-usage', '--metrics-recording-only', '--password-store=basic', '--use-mock-keychain',
      '--force-color-profile=srgb', '--disable-background-timer-throttling', '--disable-backgrounding-occluded-windows',
      '--disable-renderer-backgrounding', '--disable-hang-monitor', '--disable-ipc-flooding-protection', '--disable-popup-blocking',
      '--disable-prompt-on-repost', '--no-service-autorun', '--export-tagged-pdf',
      ...(opts.headless === false ? [] : ['--headless=new', '--hide-scrollbars', '--mute-audio',
        '--blink-settings=primaryHoverType=2,availableHoverTypes=2,primaryPointerType=4,availablePointerTypes=4']),
      ...(opts.args || []), 'about:blank',
    ];
    const proc = spawn(opts.executablePath || CHROME, args, { stdio: ['ignore', 'ignore', 'pipe'] });
    const b0 = { proc, dir }; LIVE.add(b0);
    const wsUrl = await new Promise((resolve, reject) => {
      let buf = '';
      const t = setTimeout(() => reject(new Error('pw-cdp: Chrome did not start within 30 s\n' + buf)), 30000);
      const onData = (d) => {
        buf = (buf + d.toString()).slice(-20000);
        const m = buf.match(/DevTools listening on (ws:\/\/\S+)/);
        if (m) { clearTimeout(t); proc.stderr.off('data', onData); resolve(m[1]); }
      };
      proc.stderr.on('data', onData);
      proc.once('exit', (c) => { clearTimeout(t); reject(new Error('pw-cdp: Chrome exited with ' + c + '\n' + buf)); });
      proc.once('error', (e) => { clearTimeout(t); reject(e); });
    });
    proc.stderr.on('data', () => { }); // keep draining Chrome's log so it never blocks
    const ws = new WebSocket(wsUrl);
    await new Promise((res, rej) => { ws.addEventListener('open', res, { once: true }); ws.addEventListener('error', () => rej(new Error('pw-cdp: WebSocket error')), { once: true }); });
    const browser = new Browser(proc, new Connection(ws), dir);
    LIVE.delete(b0); LIVE.add(browser);
    return browser;
  },
};
export default { chromium };
