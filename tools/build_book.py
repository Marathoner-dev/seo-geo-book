#!/usr/bin/env python3
"""manuscript/*.md 원고를 단행본 조판 HWPX로 빌드한다.

사용법:
    python3 tools/build_book.py [출력경로.hwpx]

구성: 표지 → 차례 → 서문 → Part 1~6 → 부록 → 판권
"""

from __future__ import annotations

import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from book_styles import (  # noqa: E402
    BODY_W, MARGIN_BOTTOM, MARGIN_FOOTER, MARGIN_HEADER, MARGIN_LR, MARGIN_TOP,
    PAGE_H, PAGE_W, build_header,
    B_TBL_CELL, B_TBL_HEAD, B_TBL_OUT,
    C_BODY, C_BODY_B, C_BOX, C_BOX_B, C_BOX_LABEL, C_CAPTION, C_CHAPTER,
    C_CODE, C_COVER_AUTHOR, C_COVER_SUB, C_COVER_TAG, C_COVER_TITLE, C_FOOTER,
    C_ICODE, C_LEAD, C_PART_LABEL, C_PART_TITLE, C_SECTION, C_TBL, C_TBL_B,
    C_TBL_HEAD, C_TOC_CH, C_TOC_PART, C_TOC_TITLE,
    P_BODY, P_BOX, P_CAPTION, P_CHAPTER, P_CHAPTER_NB, P_CODE, P_COVER_SPACE,
    P_COVER_SUB, P_COVER_TITLE, P_FOOTER, P_HR, P_LEAD, P_LIST, P_PART_LABEL,
    P_PART_TITLE, P_SECTION, P_TBL, P_TBL_HEAD, P_TBL_NUM, P_TOC_CH,
    P_TOC_PART, P_TOC_TITLE,
)

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
SKILL_DIR = Path("/root/.claude/skills/hwpx")

BOOK_TITLE = "미국은 이미 다음 단계다"
BOOK_SUBTITLE = "SEO에서 GEO로, 한국 시장 적용 가이드"
BOOK_AUTHOR = "OOO"
BOOK_TAGLINE = "현직 스타트업 CTO가 논문과 1차 자료로 검증한\nSEO · GEO 실전 가이드"

FILES = [
    ("00_intro.md", "front"),
    ("part1_seo_basics.md", "part"),
    ("part2_us_seo_trends.md", "part"),
    ("part3_geo_deep_dive.md", "part"),
    ("part4_korea_us_gap.md", "part"),
    ("part5_practical_guide.md", "part"),
    ("part6_future_outlook.md", "part"),
]

# ═══════════════════════════════════════════════════════════════════════════
# 마크다운 파서
# ═══════════════════════════════════════════════════════════════════════════

FENCE = re.compile(r"^```")
TABLE_SEP = re.compile(r"^\|[\s:|-]+\|$")


def parse_markdown(text: str) -> list[dict]:
    """마크다운을 블록 목록으로 변환한다. 코드펜스 안의 #/|/- 는 본문으로 취급."""
    lines = text.split("\n")
    blocks: list[dict] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]

        # 코드 블록
        if FENCE.match(line):
            lang = line[3:].strip()
            i += 1
            code: list[str] = []
            while i < n and not FENCE.match(lines[i]):
                code.append(lines[i])
                i += 1
            i += 1
            while code and not code[-1].strip():
                code.pop()
            blocks.append({"t": "code", "lines": code, "lang": lang})
            continue

        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped == "---":
            blocks.append({"t": "hr"})
            i += 1
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            blocks.append({"t": "h", "level": len(m.group(1)), "text": m.group(2).strip()})
            i += 1
            continue

        # 표
        if stripped.startswith("|"):
            rows: list[list[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                raw = lines[i].strip()
                if TABLE_SEP.match(raw):
                    i += 1
                    continue
                cells = [c.strip() for c in raw.strip("|").split("|")]
                rows.append(cells)
                i += 1
            if rows:
                blocks.append({"t": "table", "rows": rows})
            continue

        # 인용(블록쿼트) — 한 줄 = 한 블록
        if stripped.startswith(">"):
            buf = [stripped.lstrip(">").strip()]
            i += 1
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append({"t": "quote", "text": " ".join(x for x in buf if x)})
            continue

        # 목록
        if re.match(r"^[-*]\s+", stripped):
            items: list[dict] = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                item = re.sub(r"^[-*]\s+", "", lines[i].strip())
                check = False
                if item.startswith("[ ]"):
                    check, item = True, item[3:].strip()
                elif item.lower().startswith("[x]"):
                    check, item = True, item[3:].strip()
                items.append({"text": item, "check": check})
                i += 1
            blocks.append({"t": "ul", "items": items})
            continue

        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                mm = re.match(r"^(\d+)\.\s+(.*)$", lines[i].strip())
                items.append({"num": mm.group(1), "text": mm.group(2)})
                i += 1
            blocks.append({"t": "ol", "items": items})
            continue

        # 단락 (여러 줄이면 이어붙임)
        buf = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith("|") or nxt.startswith(">")
                    or nxt == "---" or re.match(r"^#{1,6}\s", nxt)
                    or re.match(r"^[-*]\s+", nxt) or re.match(r"^\d+\.\s+", nxt)
                    or FENCE.match(lines[i])):
                break
            buf.append(nxt)
            i += 1
        para = " ".join(buf)
        # **소제목** 만으로 이루어진 줄은 강조 소제목으로 승격
        if re.fullmatch(r"\*\*[^*]+\*\*", para):
            blocks.append({"t": "lead", "text": para[2:-2]})
        else:
            blocks.append({"t": "p", "text": para})
    return blocks


# ═══════════════════════════════════════════════════════════════════════════
# XML 유틸
# ═══════════════════════════════════════════════════════════════════════════

_ID = [1000000000]


def nid() -> int:
    _ID[0] += 1
    return _ID[0]


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


INLINE = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`")


def runs(text: str, base: int, bold: int, code: int) -> str:
    """인라인 마크업(**굵게**, `코드`)을 hp:run 목록으로 변환."""
    out: list[str] = []
    pos = 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            out.append(_run(text[pos:m.start()], base))
        if m.group(1) is not None:
            out.append(_run(m.group(1), bold))
        else:
            out.append(_run(m.group(2), code))
        pos = m.end()
    if pos < len(text):
        out.append(_run(text[pos:], base))
    if not out:
        out.append(f'<hp:run charPrIDRef="{base}"><hp:t/></hp:run>')
    return "".join(out)


def _run(t: str, cid: int) -> str:
    if t == "":
        return ""
    return f'<hp:run charPrIDRef="{cid}"><hp:t>{esc(t)}</hp:t></hp:run>'


def para(ppr: int, inner: str, style: int = 0) -> str:
    return (f'<hp:p id="{nid()}" paraPrIDRef="{ppr}" styleIDRef="{style}" '
            f'pageBreak="0" columnBreak="0" merged="0">{inner}</hp:p>')


def text_para(ppr: int, text: str, base: int, bold: int, code: int = C_ICODE,
              style: int = 0) -> str:
    return para(ppr, runs(text, base, bold, code), style)


def blank(ppr: int = P_BODY, cid: int = C_BODY) -> str:
    return para(ppr, f'<hp:run charPrIDRef="{cid}"><hp:t/></hp:run>')


def plain_len(text: str) -> int:
    return len(INLINE.sub(lambda m: m.group(1) or m.group(2), text))


# ═══════════════════════════════════════════════════════════════════════════
# 표 렌더링
# ═══════════════════════════════════════════════════════════════════════════

CELL_MARGIN = 240
TBL_FONT = 950


def render_table(rows: list[list[str]]) -> str:
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]

    # 열 너비: 열별 최대 텍스트 길이에 비례 (하한/상한 보정)
    weights = []
    for c in range(ncol):
        lens = [plain_len(r[c]) for r in rows]
        w = max(max(lens), 3)
        w = min(w, 46)
        weights.append(w ** 0.75)
    total = sum(weights)
    min_w = max(2200, int(BODY_W / (ncol * 2.6)))
    widths = [max(min_w, int(BODY_W * w / total)) for w in weights]
    scale = (BODY_W - sum(widths)) / len(widths)
    widths = [int(w + scale) for w in widths]
    widths[-1] += BODY_W - sum(widths)

    # 행 높이 추정 (한글 오피스가 자동 보정하므로 근사치면 충분)
    heights = []
    for ri, r in enumerate(rows):
        lines = 1
        for c in range(ncol):
            usable = widths[c] - 2 * CELL_MARGIN
            per_line = max(4, usable / TBL_FONT)
            lines = max(lines, math.ceil(plain_len(r[c]) / per_line))
        h = int(lines * TBL_FONT * 1.55) + 2 * CELL_MARGIN + 120
        heights.append(max(1700, h))
    total_h = sum(heights)

    tbl_id = nid()
    parts = [
        f'<hp:tbl id="{tbl_id}" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" '
        f'textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" '
        f'repeatHeader="1" rowCnt="{len(rows)}" colCnt="{ncol}" cellSpacing="0" '
        f'borderFillIDRef="{B_TBL_OUT}" noAdjust="0">',
        f'<hp:sz width="{BODY_W}" widthRelTo="ABSOLUTE" height="{total_h}" '
        f'heightRelTo="ABSOLUTE" protect="0"/>',
        '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" '
        'holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" '
        'horzAlign="LEFT" vertOffset="0" horzOffset="0"/>',
        '<hp:outMargin left="0" right="0" top="140" bottom="200"/>',
        f'<hp:inMargin left="{CELL_MARGIN}" right="{CELL_MARGIN}" top="140" bottom="140"/>',
    ]
    for ri, r in enumerate(rows):
        head = ri == 0
        parts.append("<hp:tr>")
        for ci in range(ncol):
            cell = r[ci]
            bf = B_TBL_HEAD if head else B_TBL_CELL
            cpr = C_TBL_HEAD if head else C_TBL
            bpr = C_TBL_HEAD if head else C_TBL_B
            if head:
                ppr = P_TBL_HEAD
            else:
                ppr = P_TBL_NUM if plain_len(cell) <= 12 and ci > 0 else P_TBL
            inner = runs(cell, cpr, bpr, C_ICODE) if cell else \
                f'<hp:run charPrIDRef="{cpr}"><hp:t/></hp:run>'
            parts.append(
                f'<hp:tc name="" header="{1 if head else 0}" hasMargin="0" protect="0" '
                f'editable="0" dirty="0" borderFillIDRef="{bf}">'
                '<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" '
                'vertAlign="CENTER" linkListIDRef="0" linkListNextIDRef="0" '
                'textWidth="0" textHeight="0" hasTextRef="0" hasNumRef="0">'
                + para(ppr, inner) +
                '</hp:subList>'
                f'<hp:cellAddr colAddr="{ci}" rowAddr="{ri}"/>'
                '<hp:cellSpan colSpan="1" rowSpan="1"/>'
                f'<hp:cellSz width="{widths[ci]}" height="{heights[ri]}"/>'
                f'<hp:cellMargin left="{CELL_MARGIN}" right="{CELL_MARGIN}" top="140" bottom="140"/>'
                '</hp:tc>'
            )
        parts.append("</hp:tr>")
    parts.append("</hp:tbl>")
    return para(P_BODY, f'<hp:run charPrIDRef="{C_TBL}">' + "".join(parts) + "</hp:run>")


# ═══════════════════════════════════════════════════════════════════════════
# 블록 → 문단 XML
# ═══════════════════════════════════════════════════════════════════════════

QUOTE_LABEL = re.compile(r"^\*\*(.+?)\*\*\s*:?\s*")


def render_quote(text: str) -> str:
    """> 로 시작하는 콜아웃. 앞머리의 **라벨**: 은 강조색으로 뽑아낸다."""
    m = QUOTE_LABEL.match(text)
    if m:
        label = m.group(1)
        rest = text[m.end():]
        inner = (f'<hp:run charPrIDRef="{C_BOX_LABEL}"><hp:t>{esc(label)}</hp:t></hp:run>'
                 f'<hp:run charPrIDRef="{C_BOX}"><hp:t>  </hp:t></hp:run>'
                 + runs(rest, C_BOX, C_BOX_B, C_ICODE))
    else:
        inner = runs(text, C_BOX, C_BOX_B, C_ICODE)
    return para(P_BOX, inner, style=27)


def render_code(lines: list[str]) -> str:
    out = []
    for ln in lines:
        ln = ln.replace("\t", "    ")
        if ln.strip():
            inner = f'<hp:run charPrIDRef="{C_CODE}"><hp:t>{esc(ln)}</hp:t></hp:run>'
        else:
            inner = f'<hp:run charPrIDRef="{C_CODE}"><hp:t/></hp:run>'
        out.append(para(P_CODE, inner))
    return "".join(out)


def render_blocks(blocks: list[dict], chapter_ppr: int = P_CHAPTER,
                  section_from_h2: bool = False) -> str:
    """본문 블록들을 문단 XML로. section_from_h2=True면 ## 도 절 제목으로 낮춘다."""
    out: list[str] = []
    for b in blocks:
        t = b["t"]
        if t == "h":
            lvl = b["level"]
            if lvl <= 2 and not section_from_h2:
                out.append(text_para(chapter_ppr, b["text"], C_CHAPTER, C_CHAPTER, style=24))
            else:
                out.append(text_para(P_SECTION, b["text"], C_SECTION, C_SECTION, style=25))
        elif t == "p":
            out.append(text_para(P_BODY, b["text"], C_BODY, C_BODY_B, style=26))
        elif t == "lead":
            out.append(text_para(P_LEAD, b["text"], C_LEAD, C_LEAD))
        elif t == "quote":
            out.append(render_quote(b["text"]))
        elif t == "ul":
            for it in b["items"]:
                mark = "□  " if it["check"] else "•  "
                inner = (f'<hp:run charPrIDRef="{C_BODY}"><hp:t>{mark}</hp:t></hp:run>'
                         + runs(it["text"], C_BODY, C_BODY_B, C_ICODE))
                out.append(para(P_LIST, inner))
        elif t == "ol":
            for it in b["items"]:
                inner = (f'<hp:run charPrIDRef="{C_BODY_B}"><hp:t>{it["num"]}.  </hp:t></hp:run>'
                         + runs(it["text"], C_BODY, C_BODY_B, C_ICODE))
                out.append(para(P_LIST, inner))
        elif t == "table":
            out.append(render_table(b["rows"]))
        elif t == "code":
            out.append(render_code(b["lines"]))
        elif t == "hr":
            out.append(blank())
    return "".join(out)


# ═══════════════════════════════════════════════════════════════════════════
# 책 조립
# ═══════════════════════════════════════════════════════════════════════════

def sec_pr() -> str:
    return (
        '<hp:secPr id="" textDirection="HORIZONTAL" spaceColumns="1134" tabStop="8000" '
        'tabStopVal="4000" tabStopUnit="HWPUNIT" outlineShapeIDRef="1" memoShapeIDRef="0" '
        'textVerticalWidthHead="0" masterPageCnt="0">'
        '<hp:grid lineGrid="0" charGrid="0" wonggojiFormat="0"/>'
        '<hp:startNum pageStartsOn="BOTH" page="0" pic="0" tbl="0" equation="0"/>'
        '<hp:visibility hideFirstHeader="1" hideFirstFooter="1" hideFirstMasterPage="0" '
        'border="SHOW_ALL" fill="SHOW_ALL" hideFirstPageNum="1" hideFirstEmptyLine="0" '
        'showLineNumber="0"/>'
        '<hp:lineNumberShape restartType="0" countBy="0" distance="0" startNumber="0"/>'
        f'<hp:pagePr landscape="WIDELY" width="{PAGE_W}" height="{PAGE_H}" gutterType="LEFT_ONLY">'
        f'<hp:margin header="{MARGIN_HEADER}" footer="{MARGIN_FOOTER}" gutter="0" '
        f'left="{MARGIN_LR}" right="{MARGIN_LR}" top="{MARGIN_TOP}" bottom="{MARGIN_BOTTOM}"/>'
        '</hp:pagePr>'
        '<hp:footNotePr>'
        '<hp:autoNumFormat type="DIGIT" userChar="" prefixChar="" suffixChar=")" supscript="0"/>'
        '<hp:noteLine length="-1" type="SOLID" width="0.12 mm" color="#000000"/>'
        '<hp:noteSpacing betweenNotes="283" belowLine="567" aboveLine="850"/>'
        '<hp:numbering type="CONTINUOUS" newNum="1"/>'
        '<hp:placement place="EACH_COLUMN" beneathText="0"/>'
        '</hp:footNotePr>'
        '<hp:endNotePr>'
        '<hp:autoNumFormat type="DIGIT" userChar="" prefixChar="" suffixChar=")" supscript="0"/>'
        '<hp:noteLine length="14692344" type="SOLID" width="0.12 mm" color="#000000"/>'
        '<hp:noteSpacing betweenNotes="0" belowLine="567" aboveLine="850"/>'
        '<hp:numbering type="CONTINUOUS" newNum="1"/>'
        '<hp:placement place="END_OF_DOCUMENT" beneathText="0"/>'
        '</hp:endNotePr>'
        + "".join(
            f'<hp:pageBorderFill type="{t}" borderFillIDRef="1" textBorder="PAPER" '
            'headerInside="0" footerInside="0" fillArea="PAPER">'
            '<hp:offset left="1417" right="1417" top="1417" bottom="1417"/>'
            '</hp:pageBorderFill>' for t in ("BOTH", "EVEN", "ODD"))
        + '</hp:secPr>'
    )


def footer_ctrl() -> str:
    inner = (f'<hp:run charPrIDRef="{C_FOOTER}"><hp:t>— </hp:t>'
             '<hp:autoNum num="0" numType="PAGE"/>'
             '<hp:t> —</hp:t></hp:run>')
    return (
        '<hp:ctrl><hp:footer id="1" applyPageType="BOTH">'
        '<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="TOP" '
        'linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
        'hasTextRef="0" hasNumRef="1">'
        + para(P_FOOTER, inner) +
        '</hp:subList></hp:footer></hp:ctrl>'
    )


def first_para() -> str:
    """secPr + colPr + 꼬리말을 담은 첫 문단 (표지 상단 여백 역할)."""
    return (
        f'<hp:p id="{nid()}" paraPrIDRef="{P_COVER_SPACE}" styleIDRef="0" '
        'pageBreak="0" columnBreak="0" merged="0">'
        f'<hp:run charPrIDRef="{C_BODY}">'
        + sec_pr() +
        '<hp:ctrl><hp:colPr id="" type="NEWSPAPER" layout="LEFT" colCount="1" '
        'sameSz="1" sameGap="0"/></hp:ctrl>'
        + footer_ctrl() +
        '</hp:run>'
        f'<hp:run charPrIDRef="{C_BODY}"><hp:t/></hp:run>'
        '</hp:p>'
    )


def build_cover() -> str:
    out = [first_para()]
    out += [blank(P_COVER_SPACE, C_COVER_AUTHOR) for _ in range(5)]
    out.append(para(P_COVER_TITLE,
                    f'<hp:run charPrIDRef="{C_COVER_TITLE}"><hp:t>{esc(BOOK_TITLE)}</hp:t></hp:run>'))
    out.append(para(P_COVER_SUB,
                    f'<hp:run charPrIDRef="{C_COVER_SUB}"><hp:t>{esc(BOOK_SUBTITLE)}</hp:t></hp:run>'))
    out += [blank(P_COVER_SPACE, C_COVER_AUTHOR) for _ in range(2)]
    for ln in BOOK_TAGLINE.split("\n"):
        out.append(para(P_COVER_SPACE,
                        f'<hp:run charPrIDRef="{C_COVER_TAG}"><hp:t>{esc(ln)}</hp:t></hp:run>'))
    out += [blank(P_COVER_SPACE, C_COVER_AUTHOR) for _ in range(5)]
    out.append(para(P_COVER_SPACE,
                    f'<hp:run charPrIDRef="{C_COVER_AUTHOR}"><hp:t>{esc(BOOK_AUTHOR)} 지음</hp:t></hp:run>'))
    return "".join(out)


def build_toc(entries: list[tuple[str, str]]) -> str:
    """entries: [('part'|'ch', 제목), ...]"""
    out = [para(P_TOC_TITLE, f'<hp:run charPrIDRef="{C_TOC_TITLE}"><hp:t>차례</hp:t></hp:run>')]
    for kind, title in entries:
        if kind == "part":
            out.append(para(P_TOC_PART,
                            f'<hp:run charPrIDRef="{C_TOC_PART}"><hp:t>{esc(title)}</hp:t></hp:run>'))
        else:
            out.append(para(P_TOC_CH,
                            f'<hp:run charPrIDRef="{C_TOC_CH}"><hp:t>{esc(title)}</hp:t></hp:run>'))
    return "".join(out)


def build_part_head(label: str | None, title: str) -> str:
    out = []
    if label:
        out.append(para(P_PART_LABEL,
                        f'<hp:run charPrIDRef="{C_PART_LABEL}"><hp:t>{esc(label)}</hp:t></hp:run>',
                        style=23))
        out.append(para(P_PART_TITLE,
                        f'<hp:run charPrIDRef="{C_PART_TITLE}"><hp:t>{esc(title)}</hp:t></hp:run>',
                        style=23))
    else:
        out.append(para(P_PART_LABEL,
                        f'<hp:run charPrIDRef="{C_PART_TITLE}"><hp:t>{esc(title)}</hp:t></hp:run>',
                        style=23))
        out.append(blank(P_PART_TITLE, C_PART_TITLE))
    return "".join(out)


def build_colophon() -> str:
    out = [para(P_TOC_TITLE, f'<hp:run charPrIDRef="{C_TOC_TITLE}"><hp:t>이 책에 대하여</hp:t></hp:run>')]
    rows = [
        ("제목", f"{BOOK_TITLE} — {BOOK_SUBTITLE}"),
        ("지은이", BOOK_AUTHOR),
        ("원고 기준 시점", "2026년 상반기"),
        ("구성", "서문, 본문 6부 22장, 부록(용어집·참고문헌·체크리스트 요약본)"),
    ]
    for k, v in rows:
        inner = (f'<hp:run charPrIDRef="{C_BODY_B}"><hp:t>{esc(k)}   </hp:t></hp:run>'
                 f'<hp:run charPrIDRef="{C_BODY}"><hp:t>{esc(v)}</hp:t></hp:run>')
        out.append(para(P_LIST, inner))
    out.append(blank())
    out.append(para(P_CAPTION,
                    f'<hp:run charPrIDRef="{C_CAPTION}"><hp:t>'
                    '본문에 인용된 통계·발표 시점은 원고 집필 시점 기준입니다. '
                    '출처의 상세 URL과 확인 시점은 부록 참고문헌을 참조하십시오.'
                    '</hp:t></hp:run>'))
    return "".join(out)


def main() -> None:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build" / "미국은_이미_다음_단계다.hwpx"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    body: list[str] = []
    toc: list[tuple[str, str]] = []

    for fname, kind in FILES:
        blocks = parse_markdown((MS / fname).read_text(encoding="utf-8"))
        # 첫 헤딩 = 파트(또는 서문) 제목
        head_idx = next(i for i, b in enumerate(blocks) if b["t"] == "h")
        title_raw = blocks[head_idx]["text"]
        rest = blocks[head_idx + 1:]

        if kind == "front":
            toc.append(("part", title_raw))
            body.append(build_part_head(None, title_raw))
            body.append(render_blocks(rest, section_from_h2=True))
            continue

        m = re.match(r"^Part\s+(\d+)\.\s*(.*)$", title_raw)
        label = f"PART {m.group(1)}" if m else None
        title = m.group(2) if m else title_raw

        # part6: '부록'을 별도 최상위 섹션으로 분리 (outline.md 구조에 맞춤)
        appendix: list[dict] = []
        for i, b in enumerate(rest):
            if b["t"] == "h" and b["level"] <= 2 and b["text"].strip() == "부록":
                appendix = rest[i + 1:]
                rest = rest[:i]
                break

        toc.append(("part", f"{label}  {title}" if label else title))
        for b in rest:
            if b["t"] == "h" and b["level"] <= 2:
                toc.append(("ch", b["text"]))

        body.append(build_part_head(label, title))
        body.append(render_blocks(rest))

        if appendix:
            # 부록: ### 소제목들을 장으로 승격
            for b in appendix:
                if b["t"] == "h" and b["level"] == 3:
                    b["level"] = 2
            toc.append(("part", "부록"))
            for b in appendix:
                if b["t"] == "h" and b["level"] <= 2:
                    toc.append(("ch", b["text"]))
            body.append(build_part_head(None, "부록"))
            body.append(render_blocks(appendix))

    body.append(build_colophon())

    section = (
        "<?xml version='1.0' encoding='UTF-8'?>\n"
        '<hs:sec xmlns:ha="http://www.hancom.co.kr/hwpml/2011/app" '
        'xmlns:hp="http://www.hancom.co.kr/hwpml/2011/paragraph" '
        'xmlns:hp10="http://www.hancom.co.kr/hwpml/2016/paragraph" '
        'xmlns:hs="http://www.hancom.co.kr/hwpml/2011/section" '
        'xmlns:hc="http://www.hancom.co.kr/hwpml/2011/core" '
        'xmlns:hh="http://www.hancom.co.kr/hwpml/2011/head" '
        'xmlns:hhs="http://www.hancom.co.kr/hwpml/2011/history" '
        'xmlns:hm="http://www.hancom.co.kr/hwpml/2011/master-page" '
        'xmlns:hpf="http://www.hancom.co.kr/schema/2011/hpf" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:opf="http://www.idpf.org/2007/opf/" '
        'xmlns:ooxmlchart="http://www.hancom.co.kr/hwpml/2016/ooxmlchart" '
        'xmlns:hwpunitchar="http://www.hancom.co.kr/hwpml/2016/HwpUnitChar" '
        'xmlns:epub="http://www.idpf.org/2007/ops" '
        'xmlns:config="urn:oasis:names:tc:opendocument:xmlns:config:1.0">'
        + build_cover() + build_toc(toc) + "".join(body) +
        '</hs:sec>'
    )

    tmp = Path(tempfile.mkdtemp(prefix="hwpxbook_"))
    header_path = tmp / "header.xml"
    section_path = tmp / "section0.xml"
    header_path.write_text(build_header(), encoding="utf-8")
    section_path.write_text(section, encoding="utf-8")

    cmd = [
        sys.executable, str(SKILL_DIR / "scripts" / "build_hwpx.py"),
        "--header", str(header_path),
        "--section", str(section_path),
        "--title", f"{BOOK_TITLE}: {BOOK_SUBTITLE}",
        "--creator", BOOK_AUTHOR,
        "--output", str(out_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"\nsection0.xml: {len(section):,} bytes / 문단 ID {_ID[0] - 1000000000}개")
    print(f"차례 항목: {len(toc)}개")


if __name__ == "__main__":
    main()
