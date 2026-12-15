"""
Rust 서베이 — 참고문헌 XLSX 생성 스크립트
블로그 11절의 참고문헌 목록을 읽어 요약·발행일·관련 섹션을 붙여 저장한다.
실행: uv run --with openpyxl python3 create_references.py
"""
import os
import re

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))

# 번호: (발행일, 요약, 관련 섹션)
META = {
    1: ("2025", "Stack Overflow 2025 개발자 설문 기술 페이지. Rust most admired 72%로 1위, Cargo 선망 인프라 도구 71%.", "1.1"),
    2: ("미상", "Rust 공식 책 소유권 장. 소유권 세 규칙(소유자 하나, 동시 하나, 스코프 종료 시 drop) 정의.", "2.1"),
    3: ("미상", "Rust 공식 책 참조·빌림 장. 공유 참조 다수 또는 가변 참조 하나, 둘 공존 불가 규칙.", "2.2"),
    4: ("2025-02-20", "Rust 1.85.0 릴리스 공지. 2024 에디션 안정화와 async 클로저(async || {}) 안정화.", "5, 6.1"),
    5: ("2026-11-12", "Rust 1.100 릴리스 보도(Phoronix). never 타입(!) 10년 만에 최종 안정화. 2차 출처.", "6.1"),
    6: ("상시", "crates.io 공개 패키지 레지스트리. 크레이트 수는 출처별 상충(2026-12 덤프 ≈406k).", "6.2"),
    7: ("상시", "Rust for Linux 공식 사이트. 커널 Rust 지원 정책·버전 정책.", "8.2"),
    8: ("2026", "리눅스 커널 7.0에서 'Rust 실험' 공식 종료 보도(Phoronix). 영구 채택. 2차 출처.", "8.2"),
    9: ("상시", "Rust for Linux Wikipedia. 첫 Rust 드라이버가 커널 6.8(2024)에 머지됐다는 서술.", "8.2"),
    10: ("2025-11-13", "구글 안드로이드 보안 블로그. 메모리 안전 취약점 2025년 처음 20% 미만, Rust 취약점 밀도 C/C++ 대비 1000배 감소, 롤백 4배↓, 리뷰 25%↓.", "4.2, 8.2"),
    11: ("상시", "Microsoft Tech Community: Windows 드라이버의 Rust 지원 방향.", "8.2"),
    12: ("2023", "The Register: 마이크로소프트가 Windows 커널 일부를 Rust로 재작성. DWriteCore/GDI 수치의 원 보도. 2차 출처.", "8.2"),
    13: ("상시", "Astral 소개 페이지. Rust로 작성된 초고속 린터 Ruff와 패키지 매니저 uv.", "8.6"),
    14: ("2026", "Thoughtworks Technology Radar의 uv 항목. pip·pip-tools·pipx·poetry·pyenv 대체. 2차 출처.", "8.6"),
    15: ("상시", "Polars 공식 사이트. 멀티스레드 쿼리 엔진이 Rust로 작성된 데이터프레임 라이브러리.", "8.6"),
    16: ("상시", "pydantic-core GitHub 저장소. Pydantic V2 검증 로직을 Rust 라이브러리로 분리.", "8.6"),
    17: ("상시", "Deno GitHub 저장소. Rust 코어 기반 JS/TS 런타임. 2026 스냅샷 스타 약 106k.", "8.4"),
    18: ("상시", "Tauri GitHub 저장소. Electron 대안 데스크톱 셸, 웹UI + Rust 백엔드. 2026 스냅샷 스타 약 107k.", "8.4"),
    19: ("상시", "ripgrep GitHub 저장소. Rust로 작성한 초고속 grep 대체. 2026 스냅샷 스타 약 61.5k.", "8.3"),
    20: ("상시", "fd GitHub 저장소. Rust로 작성한 find 대체. 2026 스냅샷 스타 약 42.2k.", "8.3"),
    21: ("상시", "Servo GitHub 저장소. 병렬 브라우저 엔진. CSS 엔진 Stylo가 Firefox에 통합.", "8.3"),
    22: ("상시", "Solana 공식 문서. 온체인 프로그램(스마트 컨트랙트)을 Rust로 작성.", "8.5"),
    23: ("상시", "Discord 공식 블로그: Go에서 Rust로 전환한 이유. 지연 급등 해소, 처리량 10배 주장(일부 수치는 2차).", "9"),
    24: ("상시", "Serokell: 프로덕션에서 Rust를 쓰는 기업 9곳(Dropbox 포함). 2차 출처.", "9"),
    25: ("상시", "Cloudflare 공식 블로그: NGINX 기반 프록시를 Rust 프록시 Pingora로 교체한 과정.", "9"),
    26: ("상시", "AWS 오픈소스 블로그: AWS가 Rust를 사랑하는 이유. Firecracker 등 성능·신뢰성 명시.", "9"),
    27: ("상시", "Rust Foundation 공식 사이트. 2021 출범, AWS·구글·MS·메타·화웨이 등 창립 멤버.", "9"),
    28: ("2025", "SD Times: Rust가 Stack Overflow 설문에서 왕좌 차지 보도. 2차 출처.", "1.1"),
    29: ("상시", "Rust Edition Guide의 2024 에디션 페이지. 1.85.0에서 안정화, 네 번째 에디션.", "6.1"),
}

md = open(os.path.join(HERE, "rust-survey-blog.md"), encoding="utf-8").read()
sec = md.split("## 11. 참고문헌")[1].split("## 12.")[0]
items = re.findall(r"\*\*\[(\d+)\]\*\* (.+?) · \[(https?://[^\]]+)\]", sec)
assert len(items) == len(META), (len(items), len(META))

HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
FILL_A = PatternFill("solid", fgColor="D6E4F0")
FILL_B = PatternFill("solid", fgColor="FFFFFF")
thin = Side(style="thin", color="B7B7B7")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEADERS = ["번호", "제목", "저자/출처", "URL", "발행일", "요약 (한국어)", "관련 섹션"]
WIDTHS = [6, 55, 32, 50, 12, 70, 12]

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "references"
for c, (h, w) in enumerate(zip(HEADERS, WIDTHS), 1):
    cell = ws.cell(row=1, column=c, value=h)
    cell.fill = HEADER_FILL
    cell.font = Font(name="Malgun Gothic", bold=True, color="FFFFFF")
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = BORDER
    ws.column_dimensions[get_column_letter(c)].width = w

for r, (num, title_src, url) in enumerate(items, 2):
    n = int(num)
    date, summary, section = META[n]
    # "제목 — 출처 (비고)" 형태를 제목/출처로 분리
    if " — " in title_src:
        title, src = title_src.rsplit(" — ", 1)
    else:
        title, src = title_src, "공식"
    vals = [n, title, src, url, date, summary, section]
    fill = FILL_A if r % 2 == 0 else FILL_B
    for c, v in enumerate(vals, 1):
        cell = ws.cell(row=r, column=c, value=v)
        cell.fill = fill
        cell.border = BORDER
        cell.alignment = Alignment(vertical="top", wrap_text=True,
                                   horizontal="center" if c in (1, 5, 7) else "left")
        cell.font = Font(name="Malgun Gothic", size=10)
        if c == 4:
            cell.hyperlink = url
            cell.font = Font(name="Malgun Gothic", size=10, color="0563C1", underline="single")
    ws.row_dimensions[r].height = 62

ws.row_dimensions[1].height = 25
ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:{get_column_letter(len(HEADERS))}1"
out = os.path.join(HERE, "rust-survey-references.xlsx")
wb.save(out)
print(f"[완료] {out} ({len(items)}개)")
