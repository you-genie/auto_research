"""
참고문헌 XLSX 생성 스크립트

같은 폴더의 *-blog.md 에서 '참고문헌' 절을 파싱해 XLSX를 만든다.
- 참고문헌 항목 형식:
  <span id="refN"></span>**[N]** 제목 — 저자/출처, 발행일 · [URL](URL) — 한 줄 요약
- '관련 섹션'은 본문에서 [N]이 인용된 '## k.' 절 번호를 자동으로 모아 채운다.

사용법:
    pip install openpyxl
    python create_references.py
"""
import re
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = Path(__file__).resolve().parent
REF_LINE = re.compile(
    r'<span id="ref(?P<n>\d+)"></span>\*\*\[\d+\]\*\*\s*(?P<body>.+?)\s*·\s*\[(?P<url>[^\]]+)\]\([^)]+\)\s*(?:—\s*(?P<summary>.+))?$'
)
SECTION = re.compile(r"^## (\d+)\.")
CITE = re.compile(r"\(#ref(\d+)\)")
DATE = re.compile(r"(\d{4}(?:-\d{2}){0,2})")


def find_blog() -> Path:
    blogs = sorted(HERE.glob("*-blog.md"))
    if not blogs:
        raise FileNotFoundError("같은 폴더에 *-blog.md 파일이 없습니다.")
    return blogs[0]


def parse(blog: Path):
    """참고문헌 항목과, 항목별로 인용된 절 번호를 추출한다."""
    refs, cited_in = {}, {}
    current_sec = None
    for line in blog.read_text(encoding="utf-8").splitlines():
        m = SECTION.match(line)
        if m:
            current_sec = m.group(1)
        m = REF_LINE.match(line.strip())
        if m:
            body = m.group("body")
            # '제목 — 저자/출처, 날짜' 를 분리 (첫 번째 ' — ' 기준)
            title, _, source = body.partition(" — ")
            dates = DATE.findall(source)
            refs[int(m.group("n"))] = {
                "제목": title.strip(),
                "저자/출처": source.strip(),
                "URL": m.group("url").strip(),
                "발행일": dates[-1] if dates else "",
                "요약": (m.group("summary") or "").strip(),
            }
            continue
        if current_sec:
            for n in CITE.findall(line):
                cited_in.setdefault(int(n), set()).add(int(current_sec))
    return refs, cited_in


def create_references_xlsx() -> Path:
    blog = find_blog()
    refs, cited_in = parse(blog)
    if not refs:
        raise ValueError(f"{blog.name}에서 참고문헌 항목을 찾지 못했습니다.")

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "참고문헌"

    header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    fills = [
        PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid"),
        PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid"),
    ]
    header_font = Font(name="Malgun Gothic", bold=True, color="FFFFFF", size=11)
    body_font = Font(name="Malgun Gothic", size=10)
    url_font = Font(name="Malgun Gothic", size=10, color="0563C1", underline="single")
    bold_font = Font(name="Malgun Gothic", bold=True, size=10)
    thin = Side(style="thin", color="BFBFBF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    headers = ["번호", "제목", "저자/출처", "URL", "발행일", "요약 (한국어)", "관련 섹션"]
    widths = [6, 55, 38, 45, 12, 65, 14]
    for col, (h, w) in enumerate(zip(headers, widths), 1):
        cell = ws.cell(row=1, column=col, value=h)
        cell.fill, cell.font, cell.alignment, cell.border = header_fill, header_font, center, border
        ws.column_dimensions[get_column_letter(col)].width = w

    for row, n in enumerate(sorted(refs), 2):
        r = refs[n]
        sections = ", ".join(str(s) for s in sorted(cited_in.get(n, [])))
        values = [n, r["제목"], r["저자/출처"], r["URL"], r["발행일"], r["요약"], sections]
        for col, value in enumerate(values, 1):
            cell = ws.cell(row=row, column=col, value=value)
            cell.fill, cell.border = fills[row % 2], border
            if col == 1:
                cell.font, cell.alignment = bold_font, center
            elif col == 4:
                cell.font, cell.alignment, cell.hyperlink = url_font, left, value
            else:
                cell.font, cell.alignment = body_font, left
        ws.row_dimensions[row].height = 70

    ws.row_dimensions[1].height = 25
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"

    out = HERE / blog.name.replace("-blog.md", "-references.xlsx")
    wb.save(out)
    print(f"[완료] 참고문헌 파일 생성: {out.name} (총 {len(refs)}개)")
    uncited = [n for n in refs if n not in cited_in]
    if uncited:
        print(f"[경고] 본문에서 인용되지 않은 항목: {uncited}")
    return out


if __name__ == "__main__":
    create_references_xlsx()
