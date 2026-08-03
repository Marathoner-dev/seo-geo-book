#!/usr/bin/env python3
"""manuscript/*.md 원고를 단행본 조판 HWPX로 빌드한다.

사용법:
    python3 tools/build_book.py [출력경로.hwpx]

책 구조 (HWPX 구역 = 조판상의 부(部) 단위):
    구역 0  앞부속 — 약표제지 · 표제지 · 차례 (쪽번호 없음)
    구역 1  서문
    구역 2~7  Part 1~6
    구역 8  부록
    구역 9  판권지 (쪽번호 없음)

각 본문 구역은 홀수 쪽에서 시작하며, 홀수 쪽 머리말에는 해당 부의 제목이,
짝수 쪽에는 책 제목이 들어간다. 쪽번호는 판면 바깥쪽에 배치한다.
"""

from __future__ import annotations

import math
import re
import shutil
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from book_styles import (  # noqa: E402
    BODY_W, GUTTER, MARGIN_BOTTOM, MARGIN_FOOTER, MARGIN_HEADER, MARGIN_LR,
    MARGIN_TOP, PAGE_H, PAGE_W, build_header,
    B_TBL_CELL, B_TBL_HEAD, B_TBL_OUT,
    C_BODY, C_BODY_B, C_BOX, C_BOX_B, C_BOX_LABEL, C_CAPTION, C_CHAPTER,
    C_CODE, C_COVER_AUTHOR, C_COVER_SUB, C_COVER_TAG, C_COVER_TITLE, C_FOOTER,
    C_HALFTITLE, C_ICODE, C_LEAD, C_PART_LABEL, C_PART_TITLE, C_RUNHEAD,
    C_SECTION, C_TBL, C_TBL_B, C_TBL_HEAD, C_TOC_CH, C_TOC_PART, C_TOC_TITLE,
    P_BODY, P_BOX, P_CAPTION, P_CHAPTER, P_CHAPTER_NB, P_CODE, P_COVER_SPACE,
    P_COVER_SUB, P_COVER_TITLE, P_FOOT_EVEN, P_FOOT_ODD, P_HEAD_EVEN,
    P_HEAD_ODD, P_LEAD, P_LIST, P_PART_LABEL, P_PART_TITLE, P_SECTION, P_TBL,
    P_TBLCAP, P_TBL_HEAD, P_TBL_NUM, P_TOC_CH, P_TOC_PART, P_TOC_TITLE,
)

ROOT = Path(__file__).resolve().parent.parent
MS = ROOT / "manuscript"
SKILL_DIR = Path("/root/.claude/skills/hwpx")
BASE = SKILL_DIR / "templates" / "base"

BOOK_TITLE = "미국은 이미 다음 단계다"
BOOK_SUBTITLE = "SEO에서 GEO로, 한국 시장 적용 가이드"
BOOK_AUTHOR = "OOO"
BOOK_TAGLINE = "현직 스타트업 CTO가 논문과 1차 자료로 검증한\nSEO · GEO 실전 가이드"
MANUSCRIPT_DATE = "2026년 상반기"

FILES = [
    ("00_intro.md", "front"),
    ("part1_seo_basics.md", "part"),
    ("part2_us_seo_trends.md", "part"),
    ("part3_geo_deep_dive.md", "part"),
    ("part4_korea_us_gap.md", "part"),
    ("part5_practical_guide.md", "part"),
    ("part6_future_outlook.md", "part"),
]

NS = (
    'xmlns:ha="http://www.hancom.co.kr/hwpml/2011/app" '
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
    'xmlns:config="urn:oasis:names:tc:opendocument:xmlns:config:1.0"'
)

# ═══════════════════════════════════════════════════════════════════════════
# 마크다운 파서
# ═══════════════════════════════════════════════════════════════════════════

FENCE = re.compile(r"^```")
TABLE_SEP = re.compile(r"^\|[\s:|-]+\|$")


def parse_markdown(text: str) -> list[dict]:
    """마크다운을 블록 목록으로 변환한다. 코드펜스 안의 #/|/- 는 본문으로 취급."""
    lines = text.split("\n")
    blocks: list[dict] = []
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]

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

        if stripped.startswith("|"):
            rows: list[list[str]] = []
            while i < n and lines[i].strip().startswith("|"):
                raw = lines[i].strip()
                if TABLE_SEP.match(raw):
                    i += 1
                    continue
                rows.append([c.strip() for c in raw.strip("|").split("|")])
                i += 1
            if rows:
                blocks.append({"t": "table", "rows": rows})
            continue

        if stripped.startswith(">"):
            buf = [stripped.lstrip(">").strip()]
            i += 1
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            blocks.append({"t": "quote", "text": " ".join(x for x in buf if x)})
            continue

        if re.match(r"^[-*]\s+", stripped):
            items: list[dict] = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                item = re.sub(r"^[-*]\s+", "", lines[i].strip())
                check = False
                if item.startswith("[ ]") or item.lower().startswith("[x]"):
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
        para_text = " ".join(buf)
        if re.fullmatch(r"\*\*[^*]+\*\*", para_text):
            blocks.append({"t": "lead", "text": para_text[2:-2]})
        else:
            blocks.append({"t": "p", "text": para_text})
    return blocks


# ═══════════════════════════════════════════════════════════════════════════
# XML 유틸
# ═══════════════════════════════════════════════════════════════════════════

_ID = [1000000000]


def nid() -> int:
    _ID[0] += 1
    return _ID[0]


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


INLINE = re.compile(r"\*\*(.+?)\*\*|`([^`]+)`")


def _run(t: str, cid: int) -> str:
    return "" if t == "" else f'<hp:run charPrIDRef="{cid}"><hp:t>{esc(t)}</hp:t></hp:run>'


def runs(text: str, base: int, bold: int, code: int = 0) -> str:
    """인라인 마크업(**굵게**, `코드`)을 hp:run 목록으로 변환."""
    code = code or C_ICODE
    out: list[str] = []
    pos = 0
    for m in INLINE.finditer(text):
        if m.start() > pos:
            out.append(_run(text[pos:m.start()], base))
        out.append(_run(m.group(1), bold) if m.group(1) is not None else _run(m.group(2), code))
        pos = m.end()
    if pos < len(text):
        out.append(_run(text[pos:], base))
    return "".join(out) or f'<hp:run charPrIDRef="{base}"><hp:t/></hp:run>'


def para(ppr: int, inner: str, style: int = 0) -> str:
    return (f'<hp:p id="{nid()}" paraPrIDRef="{ppr}" styleIDRef="{style}" '
            f'pageBreak="0" columnBreak="0" merged="0">{inner}</hp:p>')


def text_para(ppr: int, text: str, base: int, bold: int, style: int = 0) -> str:
    return para(ppr, runs(text, base, bold), style)


def blank(ppr: int = P_BODY, cid: int = C_BODY) -> str:
    return para(ppr, f'<hp:run charPrIDRef="{cid}"><hp:t/></hp:run>')


def plain_len(text: str) -> int:
    return len(INLINE.sub(lambda m: m.group(1) or m.group(2), text))


# ═══════════════════════════════════════════════════════════════════════════
# 표
# ═══════════════════════════════════════════════════════════════════════════

CELL_MARGIN = 240
TBL_FONT = 950
_TBL_SEQ = [0, 0]      # [파트 번호, 해당 파트 내 표 순번]


def table_label() -> str:
    _TBL_SEQ[1] += 1
    return f"〈표 {_TBL_SEQ[0]}-{_TBL_SEQ[1]}〉" if _TBL_SEQ[0] else f"〈표 {_TBL_SEQ[1]}〉"


def render_table(rows: list[list[str]]) -> str:
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]

    weights = []
    for c in range(ncol):
        w = min(max(max(plain_len(r[c]) for r in rows), 3), 46)
        weights.append(w ** 0.75)
    total = sum(weights)
    min_w = max(2200, int(BODY_W / (ncol * 2.6)))
    widths = [max(min_w, int(BODY_W * w / total)) for w in weights]
    scale = (BODY_W - sum(widths)) / len(widths)
    widths = [int(w + scale) for w in widths]
    widths[-1] += BODY_W - sum(widths)

    heights = []
    for r in rows:
        lines = 1
        for c in range(ncol):
            per_line = max(4, (widths[c] - 2 * CELL_MARGIN) / TBL_FONT)
            lines = max(lines, math.ceil(plain_len(r[c]) / per_line))
        heights.append(max(1700, int(lines * TBL_FONT * 1.55) + 2 * CELL_MARGIN + 120))
    total_h = sum(heights)

    parts = [
        f'<hp:tbl id="{nid()}" zOrder="0" numberingType="TABLE" textWrap="TOP_AND_BOTTOM" '
        f'textFlow="BOTH_SIDES" lock="0" dropcapstyle="None" pageBreak="CELL" '
        f'repeatHeader="1" rowCnt="{len(rows)}" colCnt="{ncol}" cellSpacing="0" '
        f'borderFillIDRef="{B_TBL_OUT}" noAdjust="0">',
        f'<hp:sz width="{BODY_W}" widthRelTo="ABSOLUTE" height="{total_h}" '
        f'heightRelTo="ABSOLUTE" protect="0"/>',
        '<hp:pos treatAsChar="1" affectLSpacing="0" flowWithText="1" allowOverlap="0" '
        'holdAnchorAndSO="0" vertRelTo="PARA" horzRelTo="COLUMN" vertAlign="TOP" '
        'horzAlign="LEFT" vertOffset="0" horzOffset="0"/>',
        '<hp:outMargin left="0" right="0" top="60" bottom="200"/>',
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
            inner = runs(cell, cpr, bpr) if cell else \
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

    caption = para(P_TBLCAP,
                   f'<hp:run charPrIDRef="{C_CAPTION}"><hp:t>{esc(table_label())}</hp:t></hp:run>')
    return caption + para(P_BODY, f'<hp:run charPrIDRef="{C_TBL}">' + "".join(parts) + "</hp:run>")


# ═══════════════════════════════════════════════════════════════════════════
# 블록 → 문단 XML
# ═══════════════════════════════════════════════════════════════════════════

QUOTE_LABEL = re.compile(r"^\*\*(.+?)\*\*\s*:?\s*")


def render_quote(text: str) -> str:
    m = QUOTE_LABEL.match(text)
    if m:
        inner = (f'<hp:run charPrIDRef="{C_BOX_LABEL}"><hp:t>{esc(m.group(1))}</hp:t></hp:run>'
                 f'<hp:run charPrIDRef="{C_BOX}"><hp:t>  </hp:t></hp:run>'
                 + runs(text[m.end():], C_BOX, C_BOX_B))
    else:
        inner = runs(text, C_BOX, C_BOX_B)
    return para(P_BOX, inner, style=27)


def render_code(lines: list[str]) -> str:
    out = []
    for ln in lines:
        ln = ln.replace("\t", "    ")
        inner = (f'<hp:run charPrIDRef="{C_CODE}"><hp:t>{esc(ln)}</hp:t></hp:run>'
                 if ln.strip() else f'<hp:run charPrIDRef="{C_CODE}"><hp:t/></hp:run>')
        out.append(para(P_CODE, inner))
    return "".join(out)


def render_blocks(blocks: list[dict], chapter_ppr: int = P_CHAPTER,
                  section_from_h2: bool = False) -> str:
    out: list[str] = []
    for b in blocks:
        t = b["t"]
        if t == "h":
            if b["level"] <= 2 and not section_from_h2:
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
                out.append(para(P_LIST,
                                f'<hp:run charPrIDRef="{C_BODY}"><hp:t>{mark}</hp:t></hp:run>'
                                + runs(it["text"], C_BODY, C_BODY_B)))
        elif t == "ol":
            for it in b["items"]:
                out.append(para(P_LIST,
                                f'<hp:run charPrIDRef="{C_BODY_B}"><hp:t>{it["num"]}.  </hp:t></hp:run>'
                                + runs(it["text"], C_BODY, C_BODY_B)))
        elif t == "table":
            out.append(render_table(b["rows"]))
        elif t == "code":
            out.append(render_code(b["lines"]))
        elif t == "hr":
            out.append(blank())
    return "".join(out)


# ═══════════════════════════════════════════════════════════════════════════
# 구역(section) 조립
# ═══════════════════════════════════════════════════════════════════════════

def sec_pr(*, page_start: int = 0, starts_on: str = "BOTH", hide_first: bool = False) -> str:
    hf = "1" if hide_first else "0"
    return (
        '<hp:secPr id="" textDirection="HORIZONTAL" spaceColumns="1134" tabStop="8000" '
        'tabStopVal="4000" tabStopUnit="HWPUNIT" outlineShapeIDRef="1" memoShapeIDRef="0" '
        'textVerticalWidthHead="0" masterPageCnt="0">'
        '<hp:grid lineGrid="0" charGrid="0" wonggojiFormat="0"/>'
        f'<hp:startNum pageStartsOn="{starts_on}" page="{page_start}" pic="0" tbl="0" equation="0"/>'
        f'<hp:visibility hideFirstHeader="{hf}" hideFirstFooter="{hf}" hideFirstMasterPage="0" '
        f'border="SHOW_ALL" fill="SHOW_ALL" hideFirstPageNum="{hf}" hideFirstEmptyLine="0" '
        'showLineNumber="0"/>'
        '<hp:lineNumberShape restartType="0" countBy="0" distance="0" startNumber="0"/>'
        f'<hp:pagePr landscape="WIDELY" width="{PAGE_W}" height="{PAGE_H}" gutterType="LEFT_RIGHT">'
        f'<hp:margin header="{MARGIN_HEADER}" footer="{MARGIN_FOOTER}" gutter="{GUTTER}" '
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


def _sub_list(inner: str, has_num: bool = False) -> str:
    return ('<hp:subList id="" textDirection="HORIZONTAL" lineWrap="BREAK" vertAlign="TOP" '
            'linkListIDRef="0" linkListNextIDRef="0" textWidth="0" textHeight="0" '
            f'hasTextRef="0" hasNumRef="{1 if has_num else 0}">' + inner + '</hp:subList>')


def head_foot_ctrls(running_head: str) -> str:
    """홀·짝 머리말(러닝헤드)과 바깥쪽 쪽번호 꼬리말."""
    out = []
    for kind, ppr, text in (("ODD", P_HEAD_ODD, running_head),
                            ("EVEN", P_HEAD_EVEN, BOOK_TITLE)):
        body = para(ppr, f'<hp:run charPrIDRef="{C_RUNHEAD}"><hp:t>{esc(text)}</hp:t></hp:run>')
        out.append(f'<hp:ctrl><hp:header id="{nid()}" applyPageType="{kind}">'
                   + _sub_list(body) + '</hp:header></hp:ctrl>')
    for kind, ppr in (("ODD", P_FOOT_ODD), ("EVEN", P_FOOT_EVEN)):
        body = para(ppr, f'<hp:run charPrIDRef="{C_FOOTER}">'
                         '<hp:autoNum num="0" numType="PAGE"/></hp:run>')
        out.append(f'<hp:ctrl><hp:footer id="{nid()}" applyPageType="{kind}">'
                   + _sub_list(body, has_num=True) + '</hp:footer></hp:ctrl>')
    return "".join(out)


def open_section(ppr: int, *, running_head: str | None, page_start: int = 0,
                 starts_on: str = "BOTH", hide_first: bool = False) -> str:
    """구역의 첫 문단(secPr · colPr · 머리말/꼬리말을 담는다)."""
    ctrls = head_foot_ctrls(running_head) if running_head else ""
    return (
        f'<hp:p id="{nid()}" paraPrIDRef="{ppr}" styleIDRef="0" '
        'pageBreak="0" columnBreak="0" merged="0">'
        f'<hp:run charPrIDRef="{C_BODY}">'
        + sec_pr(page_start=page_start, starts_on=starts_on, hide_first=hide_first) +
        '<hp:ctrl><hp:colPr id="" type="NEWSPAPER" layout="LEFT" colCount="1" '
        'sameSz="1" sameGap="0"/></hp:ctrl>'
        + ctrls +
        '</hp:run>'
        f'<hp:run charPrIDRef="{C_BODY}"><hp:t/></hp:run>'
        '</hp:p>'
    )


def wrap_section(body: str) -> str:
    return ("<?xml version='1.0' encoding='UTF-8'?>\n"
            f'<hs:sec {NS}>' + body + '</hs:sec>')


# ═══════════════════════════════════════════════════════════════════════════
# 앞부속 · 판권
# ═══════════════════════════════════════════════════════════════════════════

def build_front(toc: list[tuple[str, str]]) -> str:
    out = [open_section(P_COVER_SPACE, running_head=None, hide_first=True)]

    # 약표제지 — 제목만 놓인 첫 장
    out += [blank(P_COVER_SPACE, C_COVER_AUTHOR) for _ in range(7)]
    out.append(para(P_COVER_TITLE,
                    f'<hp:run charPrIDRef="{C_HALFTITLE}"><hp:t>{esc(BOOK_TITLE)}</hp:t></hp:run>'))

    # 표제지
    out.append(para(P_TOC_TITLE, f'<hp:run charPrIDRef="{C_COVER_AUTHOR}"><hp:t/></hp:run>'))
    out += [blank(P_COVER_SPACE, C_COVER_AUTHOR) for _ in range(4)]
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

    # 차례
    out.append(para(P_TOC_TITLE, f'<hp:run charPrIDRef="{C_TOC_TITLE}"><hp:t>차례</hp:t></hp:run>'))
    for kind, title in toc:
        if kind == "part":
            out.append(para(P_TOC_PART,
                            f'<hp:run charPrIDRef="{C_TOC_PART}"><hp:t>{esc(title)}</hp:t></hp:run>'))
        else:
            out.append(para(P_TOC_CH,
                            f'<hp:run charPrIDRef="{C_TOC_CH}"><hp:t>{esc(title)}</hp:t></hp:run>'))
    return wrap_section("".join(out))


def build_colophon() -> str:
    out = [open_section(P_COVER_SPACE, running_head=None, starts_on="ODD", hide_first=True)]
    out += [blank(P_COVER_SPACE, C_COVER_AUTHOR) for _ in range(9)]
    out.append(para(P_COVER_TITLE,
                    f'<hp:run charPrIDRef="{C_COVER_SUB}"><hp:t>{esc(BOOK_TITLE)}</hp:t></hp:run>'))
    out.append(para(P_COVER_SUB,
                    f'<hp:run charPrIDRef="{C_COVER_TAG}"><hp:t>{esc(BOOK_SUBTITLE)}</hp:t></hp:run>'))
    out.append(blank(P_COVER_SPACE, C_COVER_AUTHOR))
    for k, v in (("지은이", BOOK_AUTHOR),
                 ("원고 기준 시점", MANUSCRIPT_DATE),
                 ("구성", "서문, 본문 6부, 부록(용어집·참고문헌·체크리스트 요약본)")):
        out.append(para(P_COVER_SPACE,
                        f'<hp:run charPrIDRef="{C_BODY_B}"><hp:t>{esc(k)}   </hp:t></hp:run>'
                        f'<hp:run charPrIDRef="{C_BODY}"><hp:t>{esc(v)}</hp:t></hp:run>'))
    out.append(blank(P_COVER_SPACE, C_COVER_AUTHOR))
    out.append(para(P_CAPTION,
                    f'<hp:run charPrIDRef="{C_CAPTION}"><hp:t>'
                    '본문에 인용된 통계와 발표 시점은 원고 집필 시점 기준입니다. '
                    '각 자료의 원 출처와 기준 시점은 부록 〈참고문헌〉을 참고하십시오.'
                    '</hp:t></hp:run>'))
    return wrap_section("".join(out))


def build_part_head(label: str | None, title: str) -> str:
    if label:
        return (para(P_PART_LABEL,
                     f'<hp:run charPrIDRef="{C_PART_LABEL}"><hp:t>{esc(label)}</hp:t></hp:run>',
                     style=23)
                + para(P_PART_TITLE,
                       f'<hp:run charPrIDRef="{C_PART_TITLE}"><hp:t>{esc(title)}</hp:t></hp:run>',
                       style=23))
    return (para(P_PART_LABEL,
                 f'<hp:run charPrIDRef="{C_PART_TITLE}"><hp:t>{esc(title)}</hp:t></hp:run>',
                 style=23)
            + blank(P_PART_TITLE, C_PART_TITLE))


# ═══════════════════════════════════════════════════════════════════════════
# 패키징
# ═══════════════════════════════════════════════════════════════════════════

def package(header: str, sections: list[str], out_path: Path) -> None:
    tmp = Path(tempfile.mkdtemp(prefix="hwpxbook_"))
    root = tmp / "pkg"
    shutil.copytree(BASE, root)

    (root / "Contents" / "header.xml").write_text(
        header.replace('version="1.5" secCnt="1"', f'version="1.5" secCnt="{len(sections)}"'),
        encoding="utf-8")
    for i, sec in enumerate(sections):
        (root / "Contents" / f"section{i}.xml").write_text(sec, encoding="utf-8")

    hpf = (root / "Contents" / "content.hpf").read_text(encoding="utf-8")
    items = "".join(f'<opf:item id="section{i}" href="Contents/section{i}.xml" '
                    'media-type="application/xml"/>' for i in range(len(sections)))
    refs = "".join(f'<opf:itemref idref="section{i}" linear="yes"/>' for i in range(len(sections)))
    hpf = hpf.replace('<opf:item id="section0" href="Contents/section0.xml" media-type="application/xml"/>', items)
    hpf = hpf.replace('<opf:itemref idref="section0" linear="yes"/>', refs)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    hpf = hpf.replace("<opf:title/>", f"<opf:title>{esc(BOOK_TITLE)}: {esc(BOOK_SUBTITLE)}</opf:title>")
    hpf = hpf.replace('<opf:meta name="creator" content="text"/>',
                      f'<opf:meta name="creator" content="{esc(BOOK_AUTHOR)}"/>')
    hpf = hpf.replace('<opf:meta name="CreatedDate" content="text"/>',
                      f'<opf:meta name="CreatedDate" content="{now}"/>')
    hpf = hpf.replace('<opf:meta name="ModifiedDate" content="text"/>',
                      f'<opf:meta name="ModifiedDate" content="{now}"/>')
    (root / "Contents" / "content.hpf").write_text(hpf, encoding="utf-8")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(out_path, "w") as z:
        z.write(root / "mimetype", "mimetype", compress_type=ZIP_STORED)
        for f in sorted(root.rglob("*")):
            if f.is_file() and f.name != "mimetype":
                z.write(f, str(f.relative_to(root)), compress_type=ZIP_DEFLATED)
    shutil.rmtree(tmp, ignore_errors=True)


# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    out_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build" / "미국은_이미_다음_단계다.hwpx"

    parsed: list[dict] = []       # {label, title, blocks}
    toc: list[tuple[str, str]] = []

    for fname, kind in FILES:
        blocks = parse_markdown((MS / fname).read_text(encoding="utf-8"))
        head_idx = next(i for i, b in enumerate(blocks) if b["t"] == "h")
        title_raw = blocks[head_idx]["text"]
        rest = blocks[head_idx + 1:]

        if kind == "front":
            toc.append(("part", title_raw))
            parsed.append({"label": None, "title": title_raw, "blocks": rest,
                           "flat": True, "num": 0})
            continue

        m = re.match(r"^Part\s+(\d+)\.\s*(.*)$", title_raw)
        label = f"PART {m.group(1)}" if m else None
        num = int(m.group(1)) if m else 0
        title = m.group(2) if m else title_raw

        appendix: list[dict] = []
        for i, b in enumerate(rest):
            if b["t"] == "h" and b["level"] <= 2 and b["text"].strip() == "부록":
                appendix, rest = rest[i + 1:], rest[:i]
                break

        toc.append(("part", f"{label}  {title}" if label else title))
        toc += [("ch", b["text"]) for b in rest if b["t"] == "h" and b["level"] <= 2]
        parsed.append({"label": label, "title": title, "blocks": rest, "flat": False, "num": num})

        if appendix:
            for b in appendix:
                if b["t"] == "h" and b["level"] == 3:
                    b["level"] = 2
            toc.append(("part", "부록"))
            toc += [("ch", b["text"]) for b in appendix if b["t"] == "h" and b["level"] <= 2]
            parsed.append({"label": None, "title": "부록", "blocks": appendix,
                           "flat": False, "num": 7})

    sections = [build_front(toc)]
    for i, sec in enumerate(parsed):
        _TBL_SEQ[0], _TBL_SEQ[1] = sec["num"], 0
        body = open_section(P_PART_LABEL,
                            running_head=(f'{sec["label"]}  {sec["title"]}'
                                          if sec["label"] else sec["title"]),
                            page_start=1 if i == 0 else 0,
                            starts_on="ODD")
        # open_section이 파트 표제(라벨) 자리를 대신하므로 제목 문단만 이어 붙인다
        if sec["label"]:
            body += para(P_PART_LABEL,
                         f'<hp:run charPrIDRef="{C_PART_LABEL}"><hp:t>{esc(sec["label"])}</hp:t></hp:run>',
                         style=23)
            body += para(P_PART_TITLE,
                         f'<hp:run charPrIDRef="{C_PART_TITLE}"><hp:t>{esc(sec["title"])}</hp:t></hp:run>',
                         style=23)
        else:
            body += para(P_PART_LABEL,
                         f'<hp:run charPrIDRef="{C_PART_TITLE}"><hp:t>{esc(sec["title"])}</hp:t></hp:run>',
                         style=23)
            body += blank(P_PART_TITLE, C_PART_TITLE)
        body += render_blocks(sec["blocks"], section_from_h2=sec["flat"])
        sections.append(wrap_section(body))
    sections.append(build_colophon())

    package(build_header(), sections, out_path)
    total = sum(len(s) for s in sections)
    print(f"완료: {out_path}")
    print(f"  구역 {len(sections)}개 / 본문 XML {total:,} bytes / 문단 {_ID[0] - 1000000000}개")
    print(f"  차례 항목 {len(toc)}개")


if __name__ == "__main__":
    main()
