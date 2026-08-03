#!/usr/bin/env python3
"""빌드된 HWPX의 조판 쪽수를 구역별로 추정한다.

한글 오피스의 실제 조판을 대체하지는 못하는 근사치다. 문단별로 글자 수와
글자 크기·줄간격·여백을 이용해 줄 수를 계산하고, 표는 지정된 높이를 쓴다.
쪽 나눔(pageBreakBefore)과 구역의 홀수 쪽 시작 규칙까지 반영한다.

사용법: python3 tools/pagecount.py [경로.hwpx]
"""

from __future__ import annotations

import math
import sys
import zipfile
from io import BytesIO
from pathlib import Path

from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from book_styles import (  # noqa: E402
    BODY_W, MARGIN_BOTTOM, MARGIN_TOP, PAGE_H,
)

HP = "{http://www.hancom.co.kr/hwpml/2011/paragraph}"
HH = "{http://www.hancom.co.kr/hwpml/2011/head}"
HC = "{http://www.hancom.co.kr/hwpml/2011/core}"

HEADER_BAND = 1200                                   # 머리말이 차지하는 세로 폭
TEXT_H = PAGE_H - MARGIN_TOP - MARGIN_BOTTOM - HEADER_BAND

NAMES = ["앞부속(약표제지·표제지·차례)", "서문", "PART 1", "PART 2", "PART 3",
         "PART 4", "PART 5", "PART 6", "부록", "판권"]


def load(path: Path):
    z = zipfile.ZipFile(path)
    head = etree.parse(BytesIO(z.read("Contents/header.xml"))).getroot()
    chars = {c.get("id"): int(c.get("height")) for c in head.iter(HH + "charPr")}
    paras = {}
    for p in head.iter(HH + "paraPr"):
        d = p.find(HP + "switch/" + HP + "default")
        if d is None:
            d = p
        m = d.find(".//" + HH + "margin")
        ls = d.find(".//" + HH + "lineSpacing")
        bs = p.find(HH + "breakSetting")
        val = lambda k: int(m.find(HC + k).get("value")) if m is not None else 0  # noqa: E731
        paras[p.get("id")] = dict(
            left=val("left"), right=val("right"), prev=val("prev"), next=val("next"),
            line=int(ls.get("value")) if ls is not None else 160,
            pb=(bs is not None and bs.get("pageBreakBefore") == "1"))
    secs = sorted(n for n in z.namelist() if n.startswith("Contents/section"))
    return z, chars, paras, secs


def para_height(p, chars, paras) -> tuple[float, bool]:
    pp = paras[p.get("paraPrIDRef")]
    tbl = p.find(".//" + HP + "tbl")
    if tbl is not None:
        return int(tbl.find(HP + "sz").get("height")) + 500, pp["pb"]
    size, count = 1000, 0
    for run in p.iter(HP + "run"):
        cid = run.get("charPrIDRef")
        for t in run.iter(HP + "t"):
            s = "".join(t.itertext())
            if s:
                size = max(size, chars.get(cid, 1000))
                count += len(s)
    per_line = max(6, (BODY_W - pp["left"] - pp["right"]) / size)
    lines = max(1, math.ceil(count / per_line))
    return lines * size * pp["line"] / 100 + pp["prev"] + pp["next"], pp["pb"]


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else \
        Path(__file__).resolve().parent.parent / "build" / "미국은_이미_다음_단계다.hwpx"
    z, chars, paras, secs = load(path)

    total = 0
    blanks = 0
    print(f"{'구역':<28} {'쪽수':>5} {'누적':>6}")
    print("-" * 42)
    for i, name in enumerate(secs):
        root = etree.parse(BytesIO(z.read(name))).getroot()
        pages, y = 1, 0.0
        for p in root.findall(HP + "p"):
            h, pb = para_height(p, chars, paras)
            if pb and y > 0:
                pages, y = pages + 1, 0.0
            if y + h > TEXT_H:
                pages, y = pages + 1, 0.0
            y += h
        # 본문 구역은 홀수 쪽에서 시작 — 앞 구역이 홀수 쪽으로 끝나면 백지 한 장
        if i > 0 and total % 2 == 1:
            total += 1
            blanks += 1
        total += pages
        label = NAMES[i] if i < len(NAMES) else name
        print(f"{label:<28} {pages:5d} {total:6d}")
    print("-" * 42)
    print(f"{'합계(백지 %d쪽 포함)' % blanks:<28} {total:5d}")
    print(f"\n판면: 한 줄 {round(BODY_W / 1050)}자 × {round(TEXT_H / (1050 * 1.75))}줄 "
          f"(신국판 152×225mm, 본문 10.5pt)")


if __name__ == "__main__":
    main()
