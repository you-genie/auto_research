"""
모바일 에이전트 지형도 — 참고문헌 XLSX 생성 스크립트
블로그 9절의 참고문헌 목록을 읽어 요약·발행일·관련 섹션을 붙여 저장한다.
실행: python3 create_references.py
"""
import os
import re

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))

# 번호: (발행일, 요약, 관련 섹션)
META = {
    1: ("미상", "Playwright 공식 문서. Android 지원은 실험적이며 Chrome for Android와 WebView에 한정됨.", "4.2"),
    2: ("2026", "Playwright 스타일 모바일 자동화 프레임워크. Apache-2.0, 스타 약 535, 릴리스 탭 비어 있음. 로케이터, auto-wait, 에이전트용 CLI와 MCP 서버, write-tests 스킬.", "4.2, 5"),
    3: ("2026", "접근성 트리 기반 MCP 서버. Apache-2.0, 스타 약 11.2k. 시뮬레이터·에뮬레이터·실기기 지원과 다수 에이전트 클라이언트 연동.", "1.2, 4.2, 5"),
    4: ("2026", "YAML 플로우 기반 UI 테스트 프레임워크. Apache-2.0, 스타 약 16.7k. CLI 내장 MCP, Studio(비오픈소스), Cloud(유료).", "4.2"),
    5: ("2026", "WebDriver 기반 레거시 표준. Apache-2.0, 스타 약 22.3k. UiAutomator2·XCUITest 드라이버.", "4.2, 7"),
    6: ("2026", "자연어 Android/iOS 에이전트. Apache-2.0(README), 스타 약 3.5k, 다수 LLM 지원, iOS 실기기 미지원, AndroidWorld 100% 자체 주장.", "1.2, 4.3"),
    7: ("2026", "ADB 기반 모바일 GUI 에이전트. MIT. 2025-09-10 AndroidWorld 75% 자체 주장, NeurIPS 2025 채택.", "4.3"),
    8: ("2025-07", "MobileUse 논문(계층적 reflection 기반 GUI 에이전트). 저장소 README에서 인용된 arXiv ID이며 본 조사에서 초록을 직접 열람하지는 않음.", "4.3"),
    9: ("2026", "Android·iOS 에이전트 프레임워크. MIT, 스타 약 10.2k, Python 3.11~3.13, Portal 앱(접근성 서비스), 자체 벤치마크 배지 91.4%.", "4.3, 5.2"),
    10: ("2025-12", "Zhipu(Z.ai)의 오픈 폰 에이전트 모델·프레임워크. Apache-2.0, 스타 약 26.7k. ADB/HDC 루프, 50+ 중국 앱 지원, 민감 작업 확인 기능.", "4.3, 8"),
    11: ("2025-12-09", "Zhipu AutoGLM 오픈소스 보도. 모델·프레임워크·데모·Android 어댑터 공개, 50+ 중국 앱, 로컬·클라우드 배포.", "4.4"),
    12: ("2025", "Z.ai 폰 에이전트 오픈소스화 관련 SCMP 기사. 검색 결과 노출분만 확인.", "4.4"),
    13: ("2024-10-23", "Honor MagicOS 9.0 발표. YOYO를 행동 실행형 LAM으로 소개, 중국 한정.", "4.4"),
    14: ("미상", "vivo PhoneGPT 소개. BlueLM 기반 모바일 지능형 에이전트.", "4.4"),
    15: ("2026-09", "vivo OriginOS 7과 에이전트의 40개 기종 적용 보도.", "4.4"),
    16: ("2024-10-22", "Anthropic computer use 공개 베타 발표. 느리고 오류가 많다고 스스로 평가.", "4.5"),
    17: ("2026", "Claude in Chrome 사이드 패널이 Cowork로 확장. 브라우저 작업 수행, 모바일 미지원.", "4.5"),
    18: ("2026-07", "Claude Cowork 모바일·웹 베타. 폰은 데스크톱 작업의 감독·지시용.", "4.5"),
    19: ("2025-01", "OpenAI Operator 소개 및 ChatGPT agent 통합 안내.", "4.5"),
    20: ("2025-07", "ChatGPT agent 소개. Operator 기능이 통합되고 독립 사이트는 수 주 내 종료 예고.", "4.5"),
    21: ("2026-05", "Project Mariner 종료 보도(2026-05-04). 기술은 Gemini Agent 등으로 이관.", "4.5"),
    22: ("2026-05", "Project Mariner 종료와 Google 브라우저 제어 AI 계획 지속 보도.", "4.5"),
    23: ("2026-09-24", "Gemini의 전화 대행(Call for Me) 테스트 보도. 미국 Pixel 사용자 우선.", "4.1"),
    24: ("2026-09", "Pixel 11 Call for Me 상세. 미국 번호 한정, 실시간 트랜스크립트, 일일 제한.", "4.1"),
    25: ("2026-09", "Google 고객센터의 Call for Me 안내. 적격 조건(18세 이상, 미국, 유료 구독).", "4.1"),
    26: ("2026", "Pickle 개인 AI 앱의 agent-to-agent 채팅 보도. 가격 정보 상충.", "4.1"),
    27: ("2026-11", "Pickle 리뷰(벤더 블로그). 월 $20~$200 요금제 서술.", "4.1"),
    28: ("미상", "Callio 디렉터리 설명. 미국 업체 대상 AI 전화, 요약·트랜스크립트 회신.", "4.1"),
    29: ("미상", "Pally 디렉터리 설명. 문자·전화로 요청하고 예약·견적·대기를 대신 처리.", "4.1"),
    30: ("2026-09", "Instinct 컨시어지(전화) 기능 보도.", "4.1"),
    31: ("미상", "Assindo 앱 스토어 설명. AI 리셉셔니스트와 컨시어지.", "4.1"),
    32: ("미상", "ClawCall 도구 소개. 에이전트에 미국 전화 발신 능력 부여. 가격·커버리지 출처 간 상충.", "4.1"),
    33: ("미상", "전화 대행 어시스턴트 비교(Carly 블로그, 벤더). Carly·Arlo 설명 포함.", "4.1"),
    34: ("2026-12", "QA.tech AI Mobile Testing Product Hunt 페이지.", "4.6"),
    35: ("2025-07-28", "Drizz 시드 270만 달러, 비전 기반 모바일 테스트.", "4.6"),
    36: ("2026-07", "MobileBoost GPT Driver와 KaneAI 비교 페이지(경쟁사 작성). 마케팅 수치 포함.", "4.6"),
    37: ("미상", "Testsigma 모바일 에이전트 소개. 유지보수 90% 절감은 벤더 주장.", "4.6"),
    38: ("2026", "웹 브라우저 에이전트. MIT, 스타 약 123k, 원시 CDP 기반, 클라우드 시간당 $0.06.", "4.7"),
    39: ("2026", "Browserbase의 Stagehand. MIT, 스타 약 26.3k, act/observe/extract.", "4.7"),
    40: ("2026", "비전 우선 웹 자동화. AGPL-3.0, 스타 약 23.6k, Playwright 확장, 워크플로.", "4.7"),
    41: ("2026", "Mobile-Agent v1~v3, GUI-Owl, Mobile-Agent-E 저장소. MIT, 스타 약 9.4k.", "4.8"),
    42: ("2024-06", "Mobile-Agent-v2 논문. 계획·결정·반영 3 에이전트, 30% 이상 태스크 완료 향상 주장.", "4.8"),
    43: ("2023-12", "AppAgent 저장소. MIT, 스타 약 6.9k, 자율 탐색·시연 기반 문서 생성, AppAgentX 안내.", "4.8"),
    44: ("2024-05-23", "AndroidWorld: 116 프로그래밍 태스크, 20개 앱, 최초 최고 베이스라인 30.6%.", "6"),
    45: ("2025-12-22", "MobileWorld: 201 태스크, 다중 앱 62.2%, 최고 프레임워크 51.7%, 최고 end-to-end 20.9%.", "6"),
    46: ("2025-12-14", "MobiBench: 오프라인 모듈형 벤치마크, 사람 평가 일치율 94.72%.", "6"),
    47: ("2026-05-26", "AndroidDaily: 350 태스크, 94개 실제 앱, 최고 모델 62.0%.", "6"),
    48: ("2026-01-28", "MobileBench-OL: 중국어 온라인 1,080 태스크, 80개 앱.", "6"),
    49: ("2025-01-02", "A3 Android Agent Arena: 100 태스크, 20개 온라인 앱, essential-state 평가.", "6"),
}

md = open(os.path.join(HERE, "mobile-agents-blog.md"), encoding="utf-8").read()
sec = md.split("## 9. 참고문헌")[1].split("## 10.")[0]
items = re.findall(r"\*\*\[(\d+)\]\*\* (.+?) · \[(https?://[^\]]+)\]", sec)
assert len(items) == len(META), (len(items), len(META))

HEADER_FILL = PatternFill("solid", fgColor="1F4E79")
FILL_A = PatternFill("solid", fgColor="D6E4F0")
FILL_B = PatternFill("solid", fgColor="FFFFFF")
thin = Side(style="thin", color="B7B7B7")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
HEADERS = ["번호", "제목", "저자/출처", "URL", "발행일", "요약 (한국어)", "관련 섹션"]
WIDTHS = [6, 55, 30, 50, 12, 70, 12]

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
        title, src = title_src, "벤더"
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
out = os.path.join(HERE, "mobile-agents-references.xlsx")
wb.save(out)
print(f"[완료] {out} ({len(items)}개)")
