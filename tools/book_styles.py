"""header.xml 생성 — 단행본(신국판) 조판용 글자/문단/테두리 스타일 정의.

base 템플릿의 header.xml을 읽어 charPr / paraPr / borderFill / style / fontface 를
책 조판용으로 확장한다. 기존 ID(charPr 0~6, paraPr 0~19, borderFill 1~2, style 0~22)는
그대로 두고 뒤에 덧붙이므로 base 템플릿과의 참조 정합성이 유지된다.
"""

from __future__ import annotations

import re
from pathlib import Path

SKILL_DIR = Path("/root/.claude/skills/hwpx")
BASE_HEADER = SKILL_DIR / "templates" / "base" / "Contents" / "header.xml"

# ── 판형: 신국판 152 × 225 mm ──────────────────────────────────────────────
PAGE_W = 43092          # 152mm
PAGE_H = 63788          # 225mm
MARGIN_LR = 5670        # 20mm (좌우 대칭, 제본 여백은 별도)
MARGIN_TOP = 5670       # 20mm
MARGIN_BOTTOM = 5100    # 18mm
MARGIN_HEADER = 3969    # 14mm
MARGIN_FOOTER = 3402    # 12mm
GUTTER = 1134           # 4mm 제본 여백 (맞쪽 — 홀짝 안쪽으로 번갈아 적용)
BODY_W = PAGE_W - MARGIN_LR * 2 - GUTTER   # 30618

# ── 폰트 ID ────────────────────────────────────────────────────────────────
F_GOTHIC = 0   # 함초롬돋움
F_SERIF = 1    # 함초롬바탕
F_MONO = 2     # 굴림체 / Consolas (새로 추가)

# ── charPr ID 상수 ────────────────────────────────────────────────────────
C_COVER_TITLE = 7
C_COVER_SUB = 8
C_COVER_AUTHOR = 9
C_PART_LABEL = 10
C_PART_TITLE = 11
C_CHAPTER = 12
C_SECTION = 13
C_BODY = 14
C_BODY_B = 15
C_BOX = 16
C_BOX_LABEL = 17
C_TBL_HEAD = 18
C_TBL = 19
C_CODE = 20
C_ICODE = 21
C_TOC_CH = 22
C_TOC_PART = 23
C_FOOTER = 24
C_LEAD = 25      # 소제목형 강조 단락 (**굵은 글씨** 단독 줄)
C_CAPTION = 26
C_BOX_B = 27
C_TBL_B = 28
C_COVER_TAG = 29
C_TOC_TITLE = 30
C_RUNHEAD = 31    # 러닝헤드(머리말)
C_HALFTITLE = 32  # 약표제지

# ── paraPr ID 상수 ────────────────────────────────────────────────────────
P_BODY = 20
P_COVER_TITLE = 21
P_COVER_SUB = 22
P_PART_LABEL = 23
P_PART_TITLE = 24
P_CHAPTER = 25        # 쪽 나눔 있음
P_SECTION = 26
P_BOX = 27
P_LIST = 28
P_TBL_HEAD = 29
P_TBL = 30
P_CODE = 31
P_HR = 32
P_TOC_PART = 33
P_TOC_CH = 34
P_CAPTION = 35
P_LEAD = 36
P_CHAPTER_NB = 37     # 쪽 나눔 없음 (서문 등)
P_COVER_SPACE = 38
P_FOOTER = 39
P_TOC_TITLE = 40
P_TBL_NUM = 41        # 표 셀 - 가운데 정렬 본문
P_HEAD_ODD = 42       # 러닝헤드 홀수쪽(바깥=오른쪽)
P_HEAD_EVEN = 43      # 러닝헤드 짝수쪽(바깥=왼쪽)
P_FOOT_ODD = 44       # 쪽번호 홀수쪽(바깥=오른쪽)
P_FOOT_EVEN = 45      # 쪽번호 짝수쪽(바깥=왼쪽)
P_TBLCAP = 46         # 표 캡션 라벨

# ── borderFill ID 상수 ────────────────────────────────────────────────────
B_NONE = 2
B_TBL_OUT = 3
B_TBL_HEAD = 4
B_TBL_CELL = 5
B_BOX = 6
B_CODE = 7
B_CHAPTER_RULE = 8
B_HR = 9
B_RUNHEAD = 10    # 머리말 하단 얇은 선

ACCENT = "#2E6DA4"
ACCENT_DARK = "#1F4E79"
INK = "#1A1A1A"

HH = "{http://www.hancom.co.kr/hwpml/2011/head}"


def _char_pr(cid: int, height: int, font: int, *, bold: bool = False,
             color: str = "#000000", underline: bool = False,
             shade: str = "none", ratio: int = 100, spacing: int = 0) -> str:
    langs = 'hangul="{v}" latin="{v}" hanja="{v}" japanese="{v}" other="{v}" symbol="{v}" user="{v}"'
    ul = ('<hh:underline type="BOTTOM" shape="SOLID" color="%s"/>' % color) if underline else \
         '<hh:underline type="NONE" shape="SOLID" color="#000000"/>'
    return (
        f'<hh:charPr id="{cid}" height="{height}" textColor="{color}" shadeColor="{shade}" '
        f'useFontSpace="0" useKerning="0" symMark="NONE" borderFillIDRef="2">'
        f'<hh:fontRef {langs.format(v=font)}/>'
        f'<hh:ratio {langs.format(v=ratio)}/>'
        f'<hh:spacing {langs.format(v=spacing)}/>'
        f'<hh:relSz {langs.format(v=100)}/>'
        f'<hh:offset {langs.format(v=0)}/>'
        + ('<hh:bold/>' if bold else '')
        + ul
        + '<hh:strikeout shape="NONE" color="#000000"/>'
        '<hh:outline type="NONE"/>'
        '<hh:shadow type="NONE" color="#C0C0C0" offsetX="10" offsetY="10"/>'
        '</hh:charPr>'
    )


def _para_pr(pid: int, align: str, line: int, *, left: int = 0, right: int = 0,
             prev: int = 0, nxt: int = 0, intent: int = 0,
             border: int = B_NONE, off: tuple[int, int, int, int] = (0, 0, 0, 0),
             connect: int = 0, page_break: int = 0, keep_next: int = 0,
             keep_lines: int = 0, widow: int = 0) -> str:
    margin = (
        '<hh:margin>'
        f'<hc:intent value="{intent}" unit="HWPUNIT"/>'
        f'<hc:left value="{left}" unit="HWPUNIT"/>'
        f'<hc:right value="{right}" unit="HWPUNIT"/>'
        f'<hc:prev value="{prev}" unit="HWPUNIT"/>'
        f'<hc:next value="{nxt}" unit="HWPUNIT"/>'
        '</hh:margin>'
        f'<hh:lineSpacing type="PERCENT" value="{line}" unit="HWPUNIT"/>'
    )
    return (
        f'<hh:paraPr id="{pid}" tabPrIDRef="0" condense="0" fontLineHeight="0" '
        f'snapToGrid="1" suppressLineNumbers="0" checked="0" textDir="LTR">'
        f'<hh:align horizontal="{align}" vertical="BASELINE"/>'
        '<hh:heading type="NONE" idRef="0" level="0"/>'
        '<hh:breakSetting breakLatinWord="KEEP_WORD" breakNonLatinWord="BREAK_WORD" '
        f'widowOrphan="{widow}" keepWithNext="{keep_next}" keepLines="{keep_lines}" '
        f'pageBreakBefore="{page_break}" lineWrap="BREAK"/>'
        '<hh:autoSpacing eAsianEng="0" eAsianNum="0"/>'
        '<hp:switch>'
        '<hp:case hp:required-namespace="http://www.hancom.co.kr/hwpml/2016/HwpUnitChar">'
        + margin + '</hp:case><hp:default>' + margin + '</hp:default>'
        '</hp:switch>'
        f'<hh:border borderFillIDRef="{border}" offsetLeft="{off[0]}" offsetRight="{off[1]}" '
        f'offsetTop="{off[2]}" offsetBottom="{off[3]}" connect="{connect}" ignoreMargin="0"/>'
        '</hh:paraPr>'
    )


def _border_fill(bid: int, *, left="NONE", right="NONE", top="NONE", bottom="NONE",
                 width="0.12 mm", color="#000000", fill: str | None = None,
                 left_w: str | None = None, left_c: str | None = None,
                 bottom_w: str | None = None, bottom_c: str | None = None) -> str:
    def b(name, typ, w=None, c=None):
        return f'<hh:{name} type="{typ}" width="{w or width}" color="{c or color}"/>'
    fill_xml = ''
    if fill:
        fill_xml = ('<hc:fillBrush><hc:winBrush faceColor="%s" hatchColor="#999999" alpha="0"/>'
                    '</hc:fillBrush>' % fill)
    return (
        f'<hh:borderFill id="{bid}" threeD="0" shadow="0" centerLine="NONE" breakCellSeparateLine="0">'
        '<hh:slash type="NONE" Crooked="0" isCounter="0"/>'
        '<hh:backSlash type="NONE" Crooked="0" isCounter="0"/>'
        + b('leftBorder', left, left_w, left_c)
        + b('rightBorder', right)
        + b('topBorder', top)
        + b('bottomBorder', bottom, bottom_w, bottom_c)
        + '<hh:diagonal type="SOLID" width="0.1 mm" color="#000000"/>'
        + fill_xml
        + '</hh:borderFill>'
    )


def _style(sid: int, name: str, eng: str, para: int, char: int) -> str:
    return (f'<hh:style id="{sid}" type="PARA" name="{name}" engName="{eng}" '
            f'paraPrIDRef="{para}" charPrIDRef="{char}" nextStyleIDRef="{sid}" '
            f'langID="1042" lockForm="0"/>')


def build_header() -> str:
    src = BASE_HEADER.read_text(encoding="utf-8")

    # ── 1) 고정폭 폰트(id=2) 추가 ──────────────────────────────────────────
    def add_font(m: re.Match) -> str:
        block = m.group(0)
        lang = m.group(1)
        face = "Consolas" if lang == "LATIN" else "굴림체"
        newfont = (
            f'<hh:font id="2" face="{face}" type="TTF" isEmbedded="0">'
            '<hh:typeInfo familyType="FCAT_GOTHIC" weight="6" proportion="4" contrast="0" '
            'strokeVariation="1" armStyle="1" letterform="1" midline="1" xHeight="1"/>'
            '</hh:font>'
        )
        block = block.replace(f'lang="{lang}" fontCnt="2"', f'lang="{lang}" fontCnt="3"')
        return block.replace('</hh:fontface>', newfont + '</hh:fontface>')

    src = re.sub(r'<hh:fontface lang="([A-Z]+)" fontCnt="2">.*?</hh:fontface>',
                 add_font, src, flags=re.S)

    # ── 2) borderFill 추가 ────────────────────────────────────────────────
    bfs = [
        _border_fill(B_TBL_OUT, left="SOLID", right="SOLID", top="SOLID", bottom="SOLID",
                     width="0.2 mm", color="#8A9BA8"),
        _border_fill(B_TBL_HEAD, left="SOLID", right="SOLID", top="SOLID", bottom="SOLID",
                     width="0.12 mm", color="#8A9BA8", fill="#E8EEF5"),
        _border_fill(B_TBL_CELL, left="SOLID", right="SOLID", top="SOLID", bottom="SOLID",
                     width="0.12 mm", color="#B8C4CE", fill="#FFFFFF"),
        _border_fill(B_BOX, left="SOLID", left_w="0.5 mm", left_c=ACCENT, fill="#F2F7FB"),
        _border_fill(B_CODE, left="SOLID", right="SOLID", top="SOLID", bottom="SOLID",
                     width="0.12 mm", color="#C9CDD2", fill="#F5F6F7"),
        _border_fill(B_CHAPTER_RULE, bottom="SOLID", bottom_w="0.4 mm", bottom_c=ACCENT),
        _border_fill(B_HR, bottom="SOLID", bottom_w="0.12 mm", bottom_c="#BBBBBB"),
        _border_fill(B_RUNHEAD, bottom="SOLID", bottom_w="0.12 mm", bottom_c="#CCCCCC"),
    ]
    src = re.sub(r'<hh:borderFills itemCnt="2">',
                 '<hh:borderFills itemCnt="%d">' % (2 + len(bfs)), src)
    src = src.replace('</hh:borderFills>', ''.join(bfs) + '</hh:borderFills>')

    # ── 3) charPr 추가 ────────────────────────────────────────────────────
    cps = [
        _char_pr(C_COVER_TITLE, 2600, F_GOTHIC, bold=True, color=INK, spacing=-3),
        _char_pr(C_COVER_SUB, 1250, F_GOTHIC, color=ACCENT),
        _char_pr(C_COVER_AUTHOR, 1100, F_GOTHIC, color="#333333"),
        _char_pr(C_PART_LABEL, 1150, F_GOTHIC, bold=True, color=ACCENT, spacing=60),
        _char_pr(C_PART_TITLE, 2000, F_GOTHIC, bold=True, color=INK, spacing=-2),
        _char_pr(C_CHAPTER, 1550, F_GOTHIC, bold=True, color=INK, spacing=-2),
        _char_pr(C_SECTION, 1200, F_GOTHIC, bold=True, color=ACCENT_DARK),
        _char_pr(C_BODY, 1050, F_SERIF, color="#111111"),
        _char_pr(C_BODY_B, 1050, F_SERIF, bold=True, color="#111111"),
        _char_pr(C_BOX, 1000, F_SERIF, color="#1C2B36"),
        _char_pr(C_BOX_LABEL, 1000, F_GOTHIC, bold=True, color=ACCENT_DARK),
        _char_pr(C_TBL_HEAD, 950, F_GOTHIC, bold=True, color=INK),
        _char_pr(C_TBL, 950, F_SERIF, color="#111111"),
        _char_pr(C_CODE, 900, F_MONO, color="#20303C"),
        _char_pr(C_ICODE, 950, F_MONO, color="#8A3A2E"),
        _char_pr(C_TOC_CH, 1000, F_SERIF, color="#222222"),
        _char_pr(C_TOC_PART, 1150, F_GOTHIC, bold=True, color=INK),
        _char_pr(C_FOOTER, 850, F_GOTHIC, color="#8A8A8A"),
        _char_pr(C_LEAD, 1100, F_GOTHIC, bold=True, color=INK),
        _char_pr(C_CAPTION, 900, F_SERIF, color="#666666"),
        _char_pr(C_BOX_B, 1000, F_SERIF, bold=True, color="#1C2B36"),
        _char_pr(C_TBL_B, 950, F_SERIF, bold=True, color="#111111"),
        _char_pr(C_COVER_TAG, 1000, F_GOTHIC, color="#6B6B6B"),
        _char_pr(C_TOC_TITLE, 2000, F_GOTHIC, bold=True, color=INK),
        _char_pr(C_RUNHEAD, 850, F_GOTHIC, color="#8A8A8A", spacing=30),
        _char_pr(C_HALFTITLE, 1600, F_GOTHIC, color="#555555", spacing=80),
    ]
    src = re.sub(r'<hh:charProperties itemCnt="7">',
                 '<hh:charProperties itemCnt="%d">' % (7 + len(cps)), src)
    src = src.replace('</hh:charProperties>', ''.join(cps) + '</hh:charProperties>')

    # ── 4) paraPr 추가 ────────────────────────────────────────────────────
    pps = [
        _para_pr(P_BODY, "JUSTIFY", 175, nxt=280, widow=1),
        _para_pr(P_COVER_TITLE, "CENTER", 150, nxt=500),
        _para_pr(P_COVER_SUB, "CENTER", 160, nxt=300),
        _para_pr(P_PART_LABEL, "CENTER", 150, prev=6000, nxt=400, page_break=1, keep_next=1),
        _para_pr(P_PART_TITLE, "CENTER", 150, nxt=1600, keep_next=1),
        _para_pr(P_CHAPTER, "LEFT", 150, nxt=800, page_break=1, keep_next=1,
                 border=B_CHAPTER_RULE, off=(0, 0, 0, 220)),
        _para_pr(P_SECTION, "LEFT", 150, prev=800, nxt=260, keep_next=1),
        _para_pr(P_BOX, "JUSTIFY", 165, left=800, right=300, prev=320, nxt=320,
                 border=B_BOX, off=(360, 300, 240, 240), widow=1),
        _para_pr(P_LIST, "JUSTIFY", 170, left=800, intent=-600, nxt=160, widow=1),
        _para_pr(P_TBL_HEAD, "CENTER", 145),
        _para_pr(P_TBL, "LEFT", 145),
        _para_pr(P_CODE, "LEFT", 140, left=300, right=200,
                 border=B_CODE, off=(280, 280, 180, 180), connect=1),
        _para_pr(P_HR, "CENTER", 150, prev=500, nxt=500, left=8000, right=8000,
                 border=B_HR, off=(0, 0, 0, 0)),
        _para_pr(P_TOC_PART, "LEFT", 160, prev=520, nxt=120, keep_next=1),
        _para_pr(P_TOC_CH, "LEFT", 160, left=700, intent=-100, nxt=60),
        _para_pr(P_CAPTION, "CENTER", 150, prev=120, nxt=340),
        _para_pr(P_LEAD, "LEFT", 160, prev=620, nxt=240, keep_next=1),
        _para_pr(P_CHAPTER_NB, "LEFT", 150, prev=400, nxt=800, keep_next=1,
                 border=B_CHAPTER_RULE, off=(0, 0, 0, 220)),
        _para_pr(P_COVER_SPACE, "CENTER", 160),
        _para_pr(P_FOOTER, "CENTER", 130),
        _para_pr(P_TOC_TITLE, "LEFT", 150, nxt=900, page_break=1, keep_next=1,
                 border=B_CHAPTER_RULE, off=(0, 0, 0, 220)),
        _para_pr(P_TBL_NUM, "CENTER", 145),
        _para_pr(P_HEAD_ODD, "RIGHT", 130, border=B_RUNHEAD, off=(0, 0, 0, 150)),
        _para_pr(P_HEAD_EVEN, "LEFT", 130, border=B_RUNHEAD, off=(0, 0, 0, 150)),
        _para_pr(P_FOOT_ODD, "RIGHT", 130),
        _para_pr(P_FOOT_EVEN, "LEFT", 130),
        _para_pr(P_TBLCAP, "LEFT", 140, prev=320, nxt=100, keep_next=1),
    ]
    src = re.sub(r'<hh:paraProperties itemCnt="20">',
                 '<hh:paraProperties itemCnt="%d">' % (20 + len(pps)), src)
    src = src.replace('</hh:paraProperties>', ''.join(pps) + '</hh:paraProperties>')

    # ── 5) 스타일 추가 (한글 "차례 만들기 → 스타일" 연동용) ──────────────
    sts = [
        _style(23, "파트 제목", "Book Part", P_PART_TITLE, C_PART_TITLE),
        _style(24, "장 제목", "Book Chapter", P_CHAPTER, C_CHAPTER),
        _style(25, "절 제목", "Book Section", P_SECTION, C_SECTION),
        _style(26, "책 본문", "Book Body", P_BODY, C_BODY),
        _style(27, "인용 박스", "Book Callout", P_BOX, C_BOX),
    ]
    src = re.sub(r'<hh:styles itemCnt="23">',
                 '<hh:styles itemCnt="%d">' % (23 + len(sts)), src)
    src = src.replace('</hh:styles>', ''.join(sts) + '</hh:styles>')

    return src


if __name__ == "__main__":
    import sys
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/book_header.xml")
    out.write_text(build_header(), encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size:,} bytes)")
