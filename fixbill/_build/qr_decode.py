#!/usr/bin/env python3
"""Decodes QR codes for test_faktura_cz.mjs: each argument is an .svg written by fixbill/czpay.js (qrSvg) or a .png.
An SVG is drawn into a bitmap from its path (squares "M x y h1v1h-1z", 10 pixels per module, quiet zone kept), a PNG
is read as it is; both go to OpenCV's QRCodeDetector. Prints one JSON line: {"file": "decoded text" or null}.

Needs OpenCV and numpy, for example without installing anything into the system Python:
  uv run --offline --no-project --with opencv-python --with numpy python fixbill/_build/qr_decode.py a.svg b.png
"""
import json
import re
import sys

import cv2
import numpy as np

SCALE = 10


def svg_bitmap(text):
    w = int(re.search(r'viewBox="0 0 (\d+) (\d+)"', text).group(1))
    img = np.full((w * SCALE, w * SCALE), 255, np.uint8)
    d = re.search(r'<path[^>]* d="([^"]*)"', text).group(1)
    for x, y in re.findall(r'M(\d+) (\d+)h1v1h-1z', d):
        x, y = int(x), int(y)
        img[y * SCALE:(y + 1) * SCALE, x * SCALE:(x + 1) * SCALE] = 0
    return img


def main():
    det = cv2.QRCodeDetector()
    # the classic detector misses some dense codes (version 13 with long uniform runs); the ArUco based detector of
    # the same OpenCV reads them, it is tried when the first one returns nothing
    det2 = cv2.QRCodeDetectorAruco() if hasattr(cv2, 'QRCodeDetectorAruco') else None
    out = {}
    for f in sys.argv[1:]:
        if f.endswith('.svg'):
            img = svg_bitmap(open(f, encoding='utf-8').read())
        else:
            img = cv2.imread(f, cv2.IMREAD_GRAYSCALE)
        text, _, _ = det.detectAndDecode(img)
        if not text and det2 is not None:
            text, _, _ = det2.detectAndDecode(img)
        out[f] = text or None
    print(json.dumps(out, ensure_ascii=False))


if __name__ == '__main__':
    main()
