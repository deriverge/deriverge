// Spustí sestavení v Xcode Cloud z dané větve (když se nemá čekat na push do main), nebo jen vypíše stav.
//   node store/tool/xcode-cloud-run.mjs status            poslední běhy
//   node store/tool/xcode-cloud-run.mjs run <větev>       spustí pracovní postup z větve (větev už musí Xcode Cloud znát)
// Když Xcode Cloud větev ještě nezná (gitReferences ji nevrací ani dlouho po pushi), pomůže ji dočasně přidat do
// podmínky spuštění pracovního postupu a pushnout změnu v mobile/ (viz audit/xcode-cloud-default-branchStartCondition.json).
import { asc, ASC_APP } from './clients.mjs';

const api = await asc();
const [cmd, branch] = process.argv.slice(2);
const product = (await api('GET', `/v1/apps/${ASC_APP}/ciProduct`)).data;
const workflows = (await api('GET', `/v1/ciProducts/${product.id}/workflows`)).data;
const wf = workflows.find((w) => w.attributes.isEnabled) || workflows[0];
console.log('pracovní postup:', wf.attributes.name);

if (cmd === 'run') {
  if (!branch) throw new Error('chybí větev');
  const repos = (await api('GET', `/v1/ciProducts/${product.id}/primaryRepositories`)).data;
  let ref = null;
  let url = `/v1/scmRepositories/${repos[0].id}/gitReferences?limit=200`;
  while (url && !ref) {
    const page = await api('GET', url);
    ref = page.data.find((r) => r.attributes.kind === 'BRANCH' && r.attributes.name === branch && !r.attributes.isDeleted);
    url = page.links && page.links.next;
  }
  if (!ref) throw new Error(`Xcode Cloud větev ${branch} nezná`);
  const run = await api('POST', '/v1/ciBuildRuns', { data: { type: 'ciBuildRuns', attributes: {}, relationships: {
    workflow: { data: { type: 'ciWorkflows', id: wf.id } }, sourceBranchOrTag: { data: { type: 'scmGitReferences', id: ref.id } } } } });
  console.log('spuštěno: běh č.', run.data.attributes.number, run.data.id);
} else {
  const runs = (await api('GET', `/v1/ciWorkflows/${wf.id}/buildRuns?limit=5&sort=-number`)).data;
  for (const r of runs) {
    const a = r.attributes;
    console.log(`č. ${a.number}  ${a.executionProgress}  ${a.completionStatus || ''}  ${a.sourceCommit ? a.sourceCommit.commitSha.slice(0, 7) : ''}  ${a.createdDate}`);
  }
}
