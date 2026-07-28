#!/usr/bin/env python3
"""파트별 조판 쪽수 추정 — 판면(한 줄 30자 × 29줄) 기준 근사치."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_book import MS, parse_markdown, plain_len  # noqa: E402

CPL, LPP = 30, 29
TARGET = {"00_intro.md": 5, "part1_seo_basics.md": 45, "part2_us_seo_trends.md": 65,
          "part3_geo_deep_dive.md": 70, "part4_korea_us_gap.md": 55,
          "part5_practical_guide.md": 45, "part6_future_outlook.md": 15}
APPENDIX_TARGET = 18


def lines(blocks) -> float:
    n = 0.0
    for b in blocks:
        t = b["t"]
        if t == "p":
            n += math.ceil(plain_len(b["text"]) / CPL) + 0.4
        elif t == "h":
            n += 5 if b["level"] <= 2 else 3
        elif t == "lead":
            n += 2.5
        elif t == "quote":
            n += math.ceil(plain_len(b["text"]) / (CPL - 3)) + 1.5
        elif t in ("ul", "ol"):
            n += sum(math.ceil(plain_len(i["text"]) / (CPL - 2)) + 0.2 for i in b["items"])
        elif t == "table":
            for r in b["rows"]:
                n += max(1.4, max(math.ceil(plain_len(c) / 8) for c in r))
            n += 1.5
        elif t == "code":
            n += len(b["lines"]) * 0.95 + 1.5
        elif t == "hr":
            n += 1
    return n


def main() -> None:
    tot = tgt_tot = 0.0
    print(f"{'파일':<26} {'현재':>6} {'목표':>5} {'차이':>7}")
    print("-" * 48)
    for f, tgt in TARGET.items():
        blocks = parse_markdown((MS / f).read_text(encoding="utf-8"))
        ap = []
        if f == "part6_future_outlook.md":
            for i, b in enumerate(blocks):
                if b["t"] == "h" and b["level"] <= 2 and b["text"].strip() == "부록":
                    ap, blocks = blocks[i + 1:], blocks[:i]
                    break
        nch = sum(1 for b in blocks if b["t"] == "h" and b["level"] <= 2)
        pages = lines(blocks) / LPP + nch * 0.45
        tot += pages
        tgt_tot += tgt
        print(f"{f:<26} {pages:6.1f} {tgt:5d} {pages - tgt:+7.1f}")
        if ap:
            apg = lines(ap) / LPP + 1.5
            tot += apg
            tgt_tot += APPENDIX_TARGET
            print(f"{'  └ 부록':<26} {apg:6.1f} {APPENDIX_TARGET:5d} {apg - APPENDIX_TARGET:+7.1f}")
    print("-" * 48)
    print(f"{'합계':<26} {tot:6.1f} {tgt_tot:5.0f} {tot - tgt_tot:+7.1f}")


if __name__ == "__main__":
    main()
