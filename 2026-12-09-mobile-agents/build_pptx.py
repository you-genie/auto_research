"""
모바일 에이전트 지형도 — 발표자료(.pptx) 생성 스크립트
실행: uv run --with python-pptx python3 build_pptx.py
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "Malgun Gothic"
NAVY = RGBColor(0x1F, 0x3A, 0x5F); BLUE = RGBColor(0x4A, 0x7F, 0xB5); LIGHT = RGBColor(0xEE, 0xF4, 0xFB)
ORANGE = RGBColor(0xD9, 0x82, 0x2B); PALE_OR = RGBColor(0xFF, 0xF4, 0xE6)
GREEN = RGBColor(0x6A, 0x9A, 0x4A); PALE_GR = RGBColor(0xF3, 0xF8, 0xEE)
RED = RGBColor(0xC7, 0x50, 0x50); PALE_RD = RGBColor(0xFD, 0xEC, 0xEC)
GRAY = RGBColor(0x5A, 0x64, 0x70); WHITE = RGBColor(0xFF, 0xFF, 0xFF); INK = RGBColor(0x1E, 0x25, 0x2E)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def txt(s, x, y, w, h, text, size=16, bold=False, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for i, line in enumerate(text if isinstance(text, list) else [text]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = FONT
    return tb


def box(s, x, y, w, h, text="", fill=LIGHT, line=BLUE, size=14, bold=False, color=NAVY, align=PP_ALIGN.CENTER):
    sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.shadow.inherit = False
    sh.adjustments[0] = 0.1
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.color.rgb = line; sh.line.width = Pt(1.25)
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, line_ in enumerate(text if isinstance(text, list) else [text]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = line_
        r.font.size = Pt(size if i == 0 else max(size - 3, 10)); r.font.bold = bold if i == 0 else False
        r.font.color.rgb = color; r.font.name = FONT
    return sh


def arrow(s, x, y, w=0.4, h=0.35):
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(h))
    a.fill.solid(); a.fill.fore_color.rgb = BLUE; a.line.fill.background()


def slide(title, notes, dark=False):
    s = prs.slides.add_slide(BLANK)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = NAVY if dark else WHITE
    if title:
        txt(s, 0.6, 0.35, 12.1, 0.9, title, 30, True, WHITE if dark else NAVY)
        if not dark:
            bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.2), Inches(1.2), Inches(0.06))
            bar.fill.solid(); bar.fill.fore_color.rgb = ORANGE; bar.line.fill.background()
    s.notes_slide.notes_text_frame.text = notes
    return s


def section(num, title, sub, notes):
    s = slide("", notes, dark=True)
    txt(s, 0.9, 2.3, 3, 1.5, num, 80, True, ORANGE)
    txt(s, 0.9, 3.9, 11, 1, title, 40, True, WHITE)
    txt(s, 0.9, 4.9, 11, 0.8, sub, 20, False, RGBColor(0xC9, 0xD8, 0xEA))


# 1 표지
s = slide("", "본 발표는 모바일(폰)을 조작하는 AI 에이전트 서비스의 전체 지형을 소비자 앱, 오픈소스, OEM, 빅랩, QA, 학술·벤치마크 순으로 정리합니다.", dark=True)
txt(s, 0.9, 2.2, 11.5, 1.6, "모바일 폰을 조작하는\nAI 에이전트 지형도", 46, True, WHITE)
txt(s, 0.9, 4.3, 11, 0.6, "Playwright for Mobile부터 OEM 폰 에이전트, 전화 대행 앱, 벤치마크까지", 20, False, RGBColor(0xC9, 0xD8, 0xEA))
txt(s, 0.9, 5.6, 11, 0.5, "2026-12-09 · 서비스·프로젝트 37개 + 벤치마크 6개", 16, False, ORANGE)

# 2 아젠다
s = slide("아젠다", "발표는 배경, 분류, 카테고리별 대표 서비스, Playwright류 심층, 벤치마크, 선택 기준 순서로 진행됩니다.")
for i, (n, t) in enumerate([("1", "왜 지금 모바일인가"), ("2", "세 가지 의미와 지형도"), ("3", "카테고리별 서비스"),
                            ("4", "Playwright류 심층"), ("5", "벤치마크 성숙도"), ("6", "선택 기준·검증 노트")]):
    box(s, 0.8 + (i % 3) * 4.1, 1.9 + (i // 3) * 2.2, 3.8, 1.7, [f"{n}", t], LIGHT, BLUE, 30, True)

# 3 섹션
section("01", "왜 지금 모바일인가", "웹의 Playwright → 에이전트 계층이 모바일로 확장", "웹에서 검증된 구조가 모바일로 번지는 배경을 설명합니다.")

# 4 타임라인
s = slide("이정표: 2023 → 2026", "학술 연구에서 시작해 빅랩과 제조사의 제품화를 거쳐 2026년에 개발자 도구와 소비자 앱이 동시에 등장했습니다. 일부 날짜는 보도 기준입니다.")
ev = [("2023-12", "AppAgent"), ("2024-06", "Mobile-Agent-v2"), ("2024-10", "computer use\nHonor YOYO"), ("2025-07", "Operator →\nChatGPT agent"),
      ("2025-12", "AutoGLM 오픈소스\nMobileWorld"), ("2026-05", "Mariner 종료"), ("2026-09", "Gemini\nCall for Me")]
for i, (d, t) in enumerate(ev):
    x = 0.5 + i * 1.78
    box(s, x, 2.0, 1.6, 0.7, d, NAVY, NAVY, 14, True, WHITE)
    box(s, x, 3.0, 1.6, 1.4, t.split("\n"), LIGHT, BLUE, 13, True)
txt(s, 0.6, 5.2, 12, 0.8, "학술 → 빅랩·OEM → 개발자 도구·소비자 앱", 22, True, ORANGE, PP_ALIGN.CENTER)

# 5 Android vs iOS
s = slide("Android는 열려 있고 iOS는 닫혀 있다", "확인된 저장소들의 지원 범위 기준입니다. iOS 서드파티 화면 조작 에이전트가 발견되지 않았다는 관찰이며 Apple 정책을 직접 검증한 결론은 아닙니다.")
box(s, 0.8, 1.9, 5.8, 3.6, ["Android", "ADB · 접근성 서비스", "에뮬레이터 + 실기기", "대부분의 오픈소스 에이전트"], PALE_GR, GREEN, 26, True, INK)
box(s, 6.9, 1.9, 5.8, 3.6, ["iOS", "시뮬레이터 중심", "실기기는 USB·개발자 경로", "mobile-use·Maestro 실기기 미지원"], PALE_RD, RED, 26, True, INK)

# 6 섹션
section("02", "세 가지 의미와 지형도", "전화 대행 · 화면 조작 · 테스트 자동화", "동일한 표현 아래 성격이 다른 세 종류의 제품이 섞여 있음을 구분합니다.")

# 7 세 가지 의미
s = slide('"폰을 조작한다"의 세 가지 의미', "전화 대행은 음성 통화 채널을 에이전트에 열어 주는 것이고, GUI 에이전트와 테스트 자동화는 화면 관찰 기술을 공유합니다.")
for i, (h, d, f, l) in enumerate([("A. 전화 대행", ["Pickle · Pally · Callio", "Gemini Call for Me", "화면은 조작하지 않음"], PALE_OR, ORANGE),
                                  ("B. 화면 UI 조작", ["mobile-use · droidrun", "AutoGLM · YOYO", "= GUI agent"], LIGHT, BLUE),
                                  ("C. 테스트 자동화", ["Appium · Maestro", "Mobilewright", "QA.tech · Drizz"], PALE_GR, GREEN)]):
    box(s, 0.8 + i * 4.1, 1.9, 3.8, 0.9, h, f, l, 22, True)
    box(s, 0.8 + i * 4.1, 3.0, 3.8, 2.6, d, WHITE, l, 18, False, INK)

# 8 9 카테고리
s = slide("전체 지형: 9개 카테고리", "각 카테고리의 대표 항목입니다. 전체 목록은 블로그 3절의 표에 있습니다.")
cats = [("1 전화 대행", "Pickle · Pally · Callio"), ("2 Playwright류", "Mobilewright · mobile-mcp"), ("3 OSS 에이전트", "mobile-use · droidrun"),
        ("4 OEM", "AutoGLM · YOYO · vivo"), ("5 빅랩", "computer use · Operator"), ("6 QA 에이전트", "QA.tech · Drizz"),
        ("7 웹 비교군", "browser-use · Stagehand"), ("8 학술", "Mobile-Agent · AppAgent"), ("9 벤치마크", "AndroidWorld · MobileWorld")]
for i, (a, b) in enumerate(cats):
    box(s, 0.8 + (i % 3) * 4.1, 1.7 + (i // 3) * 1.8, 3.8, 1.55, [a, b], LIGHT if i % 2 == 0 else PALE_OR, BLUE if i % 2 == 0 else ORANGE, 20, True)

# 9 섹션
section("03", "카테고리별 서비스", "소비자 · 오픈소스 · OEM · 빅랩 · QA", "카테고리별 대표 서비스를 비교합니다.")

# 10 전화 대행 흐름
s = slide("전화 대행 앱: 요청 → 통화 → 요약", "공통 패턴은 문자나 앱으로 요청하고 에이전트가 업체에 전화해 메뉴와 대기를 처리한 뒤 요약과 트랜스크립트를 회신하는 것입니다. 가격은 출처 간 상충이 있어 공식 페이지 확인이 필요합니다.")
for i, t in enumerate(["사용자 요청\n(문자·앱)", "AI가 업체에\n전화", "ARS·대기\n처리", "요약 +\n트랜스크립트"]):
    box(s, 0.8 + i * 3.1, 1.8, 2.5, 1.3, t.split("\n"), LIGHT, BLUE, 16, True)
    if i < 3: arrow(s, 3.35 + i * 3.1, 2.25, 0.5, 0.4)
names = ["Pickle", "Pally", "Callio", "Instinct", "Assindo", "ClawCall", "Carly", "Arlo", "Gemini Call for Me"]
for i, n in enumerate(names):
    box(s, 0.8 + (i % 5) * 2.45, 3.8 + (i // 5) * 1.3, 2.25, 1.0, n, PALE_OR, ORANGE, 16, True)
txt(s, 0.8, 6.5, 12, 0.5, "Gemini Call for Me: 2026-09-24 베타 · Pixel 11 · 미국 한정", 14, False, GRAY)

# 11 Playwright류
s = slide("Playwright류 프레임워크 4종", "스타 수는 2026-12-09 기준이며 자주 변동됩니다. Mobilewright는 릴리스 탭이 비어 있는 초기 프로젝트입니다.")
fw = [("Mobilewright", "Playwright식 API", "스타 ~535", "Apache-2.0"), ("mobile-mcp", "접근성 트리 MCP", "스타 ~11.2k", "Apache-2.0"),
      ("Maestro", "YAML + 공식 MCP", "스타 ~16.7k", "Apache-2.0"), ("Appium", "WebDriver 표준", "스타 ~22.3k", "Apache-2.0")]
for i, f in enumerate(fw):
    box(s, 0.6 + i * 3.1, 1.9, 2.9, 3.6, list(f), LIGHT, BLUE, 22, True)
txt(s, 0.6, 5.9, 12, 0.6, "Playwright 자체: 모바일은 Chrome·WebView 실험적 지원뿐", 18, True, RED, PP_ALIGN.CENTER)

# 12 mobile-next 스택
s = slide("mobile-next 스택: 같은 관찰 위의 두 층", "Mobilewright의 MCP 서버는 Mobile MCP를 기반으로 하며, 에이전트가 탐색한 흐름을 결정적 테스트 코드로 굳히는 경로를 제공합니다.")
box(s, 0.8, 1.7, 5.8, 0.9, "개발자: screen.getByRole().tap()", WHITE, BLUE, 16)
box(s, 6.9, 1.7, 5.8, 0.9, "코딩 에이전트: Claude Code · Codex · Cursor", WHITE, BLUE, 16)
box(s, 0.8, 3.0, 5.8, 1.1, ["Mobilewright", "로케이터 · auto-wait · CLI"], LIGHT, BLUE, 20, True)
box(s, 6.9, 3.0, 5.8, 1.1, ["MCP 서버", "접근성 스냅샷 + 요소 ref"], LIGHT, BLUE, 20, True)
box(s, 0.8, 4.5, 11.9, 1.0, ["mobile-mcp 도구 층", "list elements · tap · swipe · type · launch · screenshot"], NAVY, NAVY, 20, True, WHITE)
box(s, 0.8, 5.9, 5.8, 0.9, "iOS 시뮬레이터 / 실기기", PALE_RD, RED, 16)
box(s, 6.9, 5.9, 5.8, 0.9, "Android 에뮬레이터 / 실기기", PALE_GR, GREEN, 16)

# 13 관찰 방식
s = slide("화면을 어떻게 읽는가", "관찰 방식이 에이전트의 성격을 가릅니다. 실무에서는 트리를 우선하고 부족할 때 스크린샷으로 넘어가는 하이브리드가 흔합니다.")
for i, (h, d, f, l) in enumerate([("접근성 트리", ["mobile-mcp · Maestro", "토큰 효율 · 결정적", "약점: 요소 누락"], LIGHT, BLUE),
                                  ("스크린샷 + VLM", ["Open-AutoGLM · AppAgent", "어떤 앱이든 동작", "약점: 비용 · 좌표 오류"], PALE_OR, ORANGE),
                                  ("하이브리드", ["droidrun", "트리 + 스크린샷 + 추론", "약점: 구현 복잡도"], PALE_GR, GREEN)]):
    box(s, 0.8 + i * 4.1, 1.9, 3.8, 0.9, h, f, l, 22, True)
    box(s, 0.8 + i * 4.1, 3.0, 3.8, 2.8, d, WHITE, l, 18, False, INK)

# 14 OSS 에이전트
s = slide("오픈소스 LLM 폰 에이전트", "성능 수치는 모두 프로젝트의 자체 보고입니다. minitap의 라이선스는 현재 README 기준 Apache-2.0입니다.")
for i, (a, b, c) in enumerate([("minitap mobile-use", "Apache-2.0 · ~3.5k★", "AndroidWorld 100% 주장"),
                               ("MadeAgents MobileUse", "MIT · NeurIPS 2025", "AndroidWorld 75% 주장"),
                               ("droidrun / mobilerun", "MIT · ~10.2k★", "Portal 앱 · 멀티 LLM"),
                               ("Open-AutoGLM", "Apache-2.0 · ~26.7k★", "9B VLM · ADB 루프")]):
    box(s, 0.6 + i * 3.1, 1.9, 2.9, 3.4, [a, b, c], LIGHT, BLUE, 19, True)
txt(s, 0.6, 5.7, 12, 0.6, "app-use: PyPI 페이지 로드 실패로 검증하지 못함", 16, False, GRAY, PP_ALIGN.CENTER)

# 15 OEM + 빅랩
s = slide("OEM과 빅랩", "빅랩 에이전트는 웹과 데스크톱에서 먼저 제품화되었고, 폰 화면 조작은 OS 내장 기능과 제조사 쪽이 앞서 있습니다.")
for i, (a, b) in enumerate([("Zhipu AutoGLM", "50+ 중국 앱\n2025-12 오픈소스"), ("Honor YOYO", "MagicOS 9.0\n2024-10-23"), ("vivo Jovi", "OriginOS 7\nHarness 계층")]):
    box(s, 0.8 + i * 4.1, 1.7, 3.8, 1.8, [a] + b.split("\n"), PALE_OR, ORANGE, 20, True)
for i, (a, b) in enumerate([("computer use", "2024-10-22 베타"), ("Claude Cowork", "모바일은 원격 조종"), ("Operator", "→ ChatGPT agent"), ("Project Mariner", "2026-05-04 종료")]):
    box(s, 0.6 + i * 3.1, 4.1, 2.9, 1.7, [a, b], LIGHT, BLUE, 18, True)

# 16 QA + 웹
s = slide("QA 에이전트와 웹 비교군", "QA 항목의 수치는 대부분 벤더 마케팅 주장입니다. browser-use는 현재 README에서 원시 CDP 기반으로 설명되며 Playwright 위라는 통념과 다릅니다.")
for i, n in enumerate(["QA.tech", "MobileBoost", "Drizz", "Testsigma", "KaneAI"]):
    box(s, 0.5 + i * 2.5, 1.8, 2.3, 1.2, n, PALE_GR, GREEN, 18, True)
for i, (a, b) in enumerate([("browser-use", "MIT · ~123k★ · CDP"), ("Stagehand", "MIT · act/observe/extract"), ("Skyvern", "AGPL-3.0 · 비전 우선"), ("Browserbase", "클라우드 브라우저")]):
    box(s, 0.6 + i * 3.1, 3.7, 2.9, 1.8, [a, b], LIGHT, BLUE, 18, True)

# 17 학술 계보
s = slide("학술 원류", "Mobile-Agent v2의 30% 향상은 논문 초록의 자체 비교 주장입니다. AppAgent 후속작은 AppAgentX입니다.")
for i, (a, b) in enumerate([("AppAgent", "2023-12 · 탐색·시연"), ("Mobile-Agent v1", "2024-01 · 비전"), ("v2", "3 에이전트 · +30% 주장"), ("v3 / GUI-Owl", "2025-08-20")]):
    box(s, 0.6 + i * 3.1, 2.3, 2.7, 1.8, [a, b], LIGHT, BLUE, 20, True)
    if i < 3: arrow(s, 3.35 + i * 3.1, 2.95, 0.4, 0.35)
txt(s, 0.6, 5.0, 12, 0.6, "GUI-Owl-1.5 (2026-02-14): Qwen3-VL 기반 2B~235B", 18, False, GRAY, PP_ALIGN.CENTER)

# 18 섹션
section("04", "벤치마크로 보는 성숙도", "포화된 AndroidWorld, 어려운 새 벤치마크", "자체 주장 점수를 벤치마크 난이도와 함께 읽어야 합니다.")

# 19 벤치마크 막대
s = slide("점수는 벤치마크에 따라 달라진다", "AndroidWorld 90% 이상은 MobileWorld 논문의 서술이며, MobileWorld와 AndroidDaily의 수치는 각 논문의 최고 보고값입니다.")
bars = [("AndroidWorld (최근 에이전트)", 90, ">90%", GREEN), ("AndroidDaily (최고 모델)", 62.0, "62.0%", BLUE),
        ("MobileWorld (최고 프레임워크)", 51.7, "51.7%", ORANGE), ("MobileWorld (최고 end-to-end)", 20.9, "20.9%", RED)]
for i, (lab, v, t, c) in enumerate(bars):
    y = 1.8 + i * 1.15
    txt(s, 0.6, y, 4.2, 0.8, lab, 16, True, NAVY, anchor=MSO_ANCHOR.MIDDLE)
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(4.9), Inches(y + 0.1), Inches(7.5 * v / 100), Inches(0.6))
    b.fill.solid(); b.fill.fore_color.rgb = c; b.line.fill.background()
    txt(s, 4.9 + 7.5 * v / 100 + 0.1, y, 1.4, 0.8, t, 18, True, INK, anchor=MSO_ANCHOR.MIDDLE)
txt(s, 0.6, 6.5, 12, 0.5, "실제 앱 · 다중 앱 · 장기 과제에서 성공률이 절반 안팎으로 하락", 18, True, RED, PP_ALIGN.CENTER)

# 20 선택 기준
s = slide("무엇을 고를 것인가", "사용자 유형별 출발점입니다. iOS 실기기 완전 자율 에이전트는 현재 선택지가 제한적입니다.")
for i, (h, d, f, l) in enumerate([("소비자", ["전화 필요 → Pickle · Pally", "Pixel 11 → Call for Me"], PALE_OR, ORANGE),
                                  ("개발자", ["재현성 → Mobilewright · Maestro", "에이전트 연동 → mobile-mcp", "자율 → mobile-use · droidrun"], LIGHT, BLUE),
                                  ("QA·연구", ["QA.tech · Drizz · MobileBoost", "Mobile-Agent · AppAgent", "MobileWorld · AndroidDaily"], PALE_GR, GREEN)]):
    box(s, 0.8 + i * 4.1, 1.9, 3.8, 0.9, h, f, l, 22, True)
    box(s, 0.8 + i * 4.1, 3.0, 3.8, 2.8, d, WHITE, l, 16, False, INK)

# 21 검증 노트
s = slide("검증 노트: 수정·보류한 주장", "사전 조사 메모 중 공식 소스로 수정하거나 확인하지 못한 항목입니다.")
rows = [("browser-use", "Playwright 위 → 원시 CDP 기반(현재 README)"), ("Honor YOYO", "10-24 → 2024-10-23"),
        ("Operator 종료", "8-31은 2차 출처, 공식은 '수 주 내'"), ("AutoGLM 최초 발표", "2024-10-25 확인 실패"),
        ("가격 (Pickle · Assindo)", "출처 간 상충, 미확인"), ("app-use · QA.tech 날짜", "확인 실패")]
for i, (a, b) in enumerate(rows):
    box(s, 0.8, 1.6 + i * 0.85, 3.8, 0.7, a, PALE_RD, RED, 16, True)
    box(s, 4.8, 1.6 + i * 0.85, 7.7, 0.7, b, WHITE, GRAY, 15, False, INK)

# 22 결론
s = slide("", "핵심 결론입니다. 질의응답으로 이어집니다.", dark=True)
txt(s, 0.9, 1.0, 11.5, 0.9, "핵심 정리", 36, True, ORANGE)
txt(s, 0.9, 2.2, 11.5, 3.5, ["1. 모바일판 Playwright는 Mobilewright, 생태계 기준점은 Appium·Maestro",
                              "2. 폰 에이전트는 Android 중심, OEM은 중국 앱 생태계 중심",
                              "3. 자체 주장 점수는 벤치마크 난이도와 함께 읽을 것",
                              "4. '전화 대행'과 '화면 조작'은 서로 다른 제품군"], 22, False, WHITE)
txt(s, 0.9, 6.0, 11.5, 0.8, "Q & A", 40, True, WHITE)

out = os.path.join(HERE, "mobile-agents-presentation.pptx")
prs.save(out)
print(f"[완료] {out} ({len(prs.slides)} 슬라이드)")
