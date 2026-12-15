"""
Rust 서베이 — 발표자료(.pptx) 생성 스크립트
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
s = slide("", "본 발표는 Rust를 '언어 자체'(소유권·빌림·수명·타입·async·cargo)와 '그것으로 만든 것들'(커널·브라우저·CLI·웹·파이썬 백엔드·기업 사례) 두 축으로 정리합니다.", dark=True)
txt(s, 0.9, 2.2, 11.5, 1.6, "Rust 완전 해부\n언어와 생태계 서베이", 46, True, WHITE)
txt(s, 0.9, 4.3, 11, 0.6, "소유권·빌림·수명부터 커널·파이썬 백엔드·웹까지", 20, False, RGBColor(0xC9, 0xD8, 0xEA))
txt(s, 0.9, 5.6, 11, 0.5, "2026-12-15 · most admired 1위 9년 · 커널 7.0에서 실험 종료", 16, False, ORANGE)

# 2 아젠다
s = slide("아젠다", "배경, 소유권 모델, 타입·안전성, async·생태계 도구, Rust로 만든 것들, 기업 사례 순으로 진행합니다.")
for i, (n, t) in enumerate([("1", "왜 지금 Rust인가"), ("2", "소유권·빌림·수명"), ("3", "타입·안전성"),
                            ("4", "async·cargo·에디션"), ("5", "Rust로 만든 것들"), ("6", "기업 사례·한계")]):
    box(s, 0.8 + (i % 3) * 4.1, 1.9 + (i // 3) * 2.2, 3.8, 1.7, [f"{n}", t], LIGHT, BLUE, 30, True)

# 3 섹션
section("01", "왜 지금 Rust인가", "가장 사랑받지만 가장 덜 쓰이는 언어의 역설", "만족도 1위와 사용량 틈새라는 두 얼굴, 그리고 저수준 영역에서의 돌파를 설명합니다.")

# 4 역설
s = slide("'가장 사랑받지만 가장 덜 쓰이는' 언어", "Stack Overflow 2025 설문 기준입니다. 만족도는 최고지만 전체 사용량은 여전히 상위권이 아닙니다.")
box(s, 0.8, 1.9, 5.8, 3.4, ["most admired 1위", "Rust 72%", "Gleam 70% · Elixir 66% · Zig 64%", "Cargo = 선망 인프라 도구 71%"], PALE_GR, GREEN, 26, True, INK)
box(s, 6.9, 1.9, 5.8, 3.4, ["실제 사용량", "Python · JS · SQL에 밀림", "여전히 '틈새' 언어", "→ 저수준에서 틈새를 메우는 중"], PALE_OR, ORANGE, 26, True, INK)
txt(s, 0.8, 5.6, 12, 0.6, "써 본 사람 만족도 최고 ↔ 전체 점유율은 틈새", 20, True, NAVY, PP_ALIGN.CENTER)

# 5 교환 깨기
s = slide("안전성 vs 성능 — 오래된 교환을 깨다", "C/C++는 빠르지만 위험하고, GC 언어는 안전하지만 런타임 비용을 냅니다. Rust는 컴파일 타임 검사로 둘을 모두 잡습니다.")
box(s, 0.6, 2.1, 3.9, 2.8, ["C / C++", "빠름 · 수동 관리", "메모리 버그 위험"], PALE_RD, RED, 22, True, INK)
box(s, 4.7, 2.1, 3.9, 2.8, ["Java / Go / Python", "안전 · GC", "런타임 오버헤드"], PALE_OR, ORANGE, 22, True, INK)
box(s, 8.8, 2.1, 3.9, 2.8, ["Rust", "컴파일 타임 소유권 검사", "GC 없이 안전 + 빠름"], PALE_GR, GREEN, 22, True, INK)
txt(s, 0.6, 5.3, 12, 0.6, "검사 비용을 런타임이 아니라 '개발자의 컴파일 타임'으로 앞당김", 18, True, NAVY, PP_ALIGN.CENTER)

# 6 섹션
section("02", "소유권·빌림·수명", "GC 없는 메모리 안전의 세 축", "Rust 이해의 핵심인 세 규칙을 차례로 설명합니다.")

# 7 소유권
s = slide("① 소유권(Ownership)", "비 Copy 타입은 대입·전달 시 소유권이 이동하고 원본은 무효화됩니다. 이것이 double free를 원천 차단합니다.")
for i, t in enumerate(["모든 값은\n소유자 하나", "한 시점에\n소유자 하나", "스코프 종료 시\n자동 drop"]):
    box(s, 0.8 + i * 4.1, 1.9, 3.8, 1.6, t.split("\n"), LIGHT, BLUE, 22, True)
box(s, 0.8, 3.9, 11.9, 1.0, "let s2 = s1;  →  소유권 s1 → s2 이동,  이후 s1 사용 불가 (컴파일 에러)", WHITE, ORANGE, 18, True, INK)
txt(s, 0.8, 5.3, 12, 0.8, "free()를 직접 부르지 않아도 되고, 두 번 해제될 수도 없다", 18, True, GREEN, PP_ALIGN.CENTER)

# 8 빌림
s = slide("② 빌림(Borrowing)", "읽기 참조는 여럿, 쓰기 참조는 하나 그리고 배타적입니다. 이 규칙이 데이터 레이스를 컴파일 타임에 막습니다.")
box(s, 0.8, 2.0, 5.8, 2.8, ["공유 참조  &T", "여러 개 동시 가능", "읽기만"], PALE_GR, GREEN, 24, True, INK)
box(s, 6.9, 2.0, 5.8, 2.8, ["가변 참조  &mut T", "단 하나만", "그동안 다른 참조 금지"], PALE_OR, ORANGE, 24, True, INK)
txt(s, 0.8, 5.1, 12, 0.8, "&T 와 &mut T 는 동시에 공존 불가 → 데이터 레이스 '문법적으로' 불가능", 18, True, RED, PP_ALIGN.CENTER)

# 9 수명
s = slide("③ 수명(Lifetime)", "참조는 가리키는 값보다 오래 살 수 없습니다. 대부분 자동 추론되며, 모호할 때만 'a 로 명시합니다.")
box(s, 0.8, 2.0, 11.9, 1.1, "참조의 수명 ⊆ 원본의 수명  →  ✅ 허용", PALE_GR, GREEN, 20, True, INK)
box(s, 0.8, 3.3, 11.9, 1.1, "참조의 수명 ⊄ 원본의 수명  →  ❌ 컴파일 에러 (dangling 차단)", PALE_RD, RED, 20, True, INK)
box(s, 0.8, 4.7, 11.9, 1.0, "fn longest<'a>(x: &'a str, y: &'a str) -> &'a str", WHITE, BLUE, 18, True, INK)
txt(s, 0.8, 6.0, 12, 0.6, "주인 하나(소유권) · 잠시 빌림(빌림) · 주인보다 오래 못 듦(수명)", 18, True, NAVY, PP_ALIGN.CENTER)

# 10 섹션
section("03", "타입 시스템과 안전성", "트레잇 · Option/Result · 4개 안전 층", "널도 예외도 없는 타입 설계와 안전성 보장 구조를 봅니다.")

# 11 트레잇·Option/Result
s = slide("널도 예외도 없다", "값의 부재는 Option, 실패는 Result로 타입에 명시하고 match로 처리를 강제합니다.")
box(s, 0.8, 2.0, 5.8, 1.5, ["트레잇 trait", "정적(제네릭) + 동적(dyn) 디스패치"], LIGHT, BLUE, 22, True)
box(s, 6.9, 2.0, 5.8, 1.5, ["enum + match", "모든 경우 처리 강제"], LIGHT, BLUE, 22, True)
box(s, 0.8, 3.7, 5.8, 1.5, ["Option<T>", "null 대신 Some / None"], PALE_GR, GREEN, 22, True, INK)
box(s, 6.9, 3.7, 5.8, 1.5, ["Result<T, E> + ?", "예외 대신 Ok / Err"], PALE_OR, ORANGE, 22, True, INK)
txt(s, 0.8, 5.5, 12, 0.6, "'한번 컴파일되면 대체로 맞게 동작한다'는 만족감의 근거", 18, True, NAVY, PP_ALIGN.CENTER)

# 12 안전성 4개 층
s = slide("안전성은 어떻게 보장되나 — 4개 층", "소유권·빌림·수명, Send/Sync, 데이터 레이스 금지, 그리고 unsafe 격리로 쌓입니다.")
for i, (a, b) in enumerate([("① 소유권·빌림·수명", "use-after-free · double free 차단"),
                            ("② Send / Sync", "스레드 공유·전송 가능 여부를 타입으로"),
                            ("③ 데이터 레이스 금지", "가변 참조 배타성 = fearless concurrency"),
                            ("④ unsafe 블록", "검사 끄는 좁은 탈출구 · 명시적 격리")]):
    f, l, c = (PALE_RD, RED, INK) if i == 3 else (LIGHT, BLUE, NAVY)
    box(s, 0.8, 1.8 + i * 1.2, 11.9, 1.0, [a + "   —   " + b], f, l, 18, True, c)

# 13 안드로이드 수치
s = slide("현실의 증거: 안드로이드 메모리 안전", "구글이 자사 안드로이드 데이터로 보고한 값입니다. 2025 비중은 패치 창 때문에 거의 최종에 가깝다고 단서를 달았습니다.")
bars = [("메모리 안전 취약점 비중(2025)", 20, "<20% (최초)", GREEN),
        ("Rust 취약점 밀도 (C/C++ 대비)", 100, "≈1000x ↓", BLUE),
        ("중·대형 변경 롤백률 (C++ 대비)", 60, "≈4x ↓", ORANGE),
        ("코드 리뷰 시간 (C++ 대비)", 35, "≈25% ↓", RED)]
for i, (lab, v, t, c) in enumerate(bars):
    y = 1.8 + i * 1.15
    txt(s, 0.6, y, 4.6, 0.8, lab, 15, True, NAVY, anchor=MSO_ANCHOR.MIDDLE)
    b = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.3), Inches(y + 0.1), Inches(6.2 * v / 100), Inches(0.6))
    b.fill.solid(); b.fill.fore_color.rgb = c; b.line.fill.background()
    txt(s, 5.3 + 6.2 * v / 100 + 0.1, y, 1.9, 0.8, t, 16, True, INK, anchor=MSO_ANCHOR.MIDDLE)
txt(s, 0.6, 6.5, 12, 0.5, "막대 길이는 상대 비교용 도식이며 정확한 비율이 아니다", 13, False, GRAY, PP_ALIGN.CENTER)

# 14 섹션
section("04", "async · cargo · 에디션", "런타임 분리 · 통합 도구 · 깨지지 않는 진화", "비동기 모델과 생태계를 움직이는 도구 체계를 봅니다.")

# 15 async
s = slide("async/await — 런타임은 언어 밖에", "Future는 지연 실행이며, 실제 구동은 tokio 등 외부 런타임이 맡습니다. 2024 에디션/1.85에서 async 클로저가 안정화됐습니다.")
for i, t in enumerate(["async fn →\nFuture 생성", "아직 실행 안 함\n(lazy)", ".await / poll\n(런타임)", "값 반환 또는\n스레드 양보"]):
    box(s, 0.8 + i * 3.1, 2.0, 2.7, 1.5, t.split("\n"), LIGHT, BLUE, 16, True)
    if i < 3: arrow(s, 3.55 + i * 3.1, 2.55, 0.45, 0.4)
box(s, 0.8, 4.0, 11.9, 1.0, "런타임 선택: tokio · async-std · smol   (언어는 문법만, 실행기는 생태계)", PALE_OR, ORANGE, 18, True, INK)
txt(s, 0.8, 5.3, 12, 0.6, "대가: Send 경계·Pin·런타임 선택이 얽혀 '또 하나의 언어' 소리", 18, True, RED, PP_ALIGN.CENTER)

# 16 에디션·cargo
s = slide("에디션과 cargo·crates.io", "에디션은 호환성을 깨지 않고 언어를 진화시킵니다. cargo는 빌드·의존성·테스트·문서·배포를 하나로 묶습니다.")
for i, (a, b) in enumerate([("2015", "Rust 1.0"), ("2018", "모듈·async 정비"), ("2021", "클로저 캡처 등"), ("2024", "1.85 · async 클로저")]):
    box(s, 0.6 + i * 3.1, 2.0, 2.9, 1.3, [a, b], LIGHT, BLUE, 18, True)
box(s, 0.6, 3.6, 5.9, 1.6, ["cargo", "new · add · build · test · publish · doc"], PALE_GR, GREEN, 20, True, INK)
box(s, 6.8, 3.6, 5.9, 1.6, ["crates.io", "공개 레지스트리 · 40만+ 크레이트"], PALE_OR, ORANGE, 20, True, INK)
txt(s, 0.6, 5.5, 12, 0.6, "최신 안정 버전 Rust 1.100 (2026-11-12, never 타입 안정화)", 16, False, GRAY, PP_ALIGN.CENTER)

# 17 섹션
section("05", "Rust로 만든 것들", "커널 · 브라우저 · CLI · 웹 · WASM · 파이썬 백엔드", "언어가 실제로 무엇을 떠받치는지 지형도로 봅니다.")

# 18 지형도
s = slide("생태계 지형: 핵심 영역", "각 영역의 대표 항목입니다. 전체는 블로그 8절을 참고하세요.")
cats = [("OS·커널", "Linux · Android · Windows"), ("브라우저", "Firefox / Servo · Stylo"), ("CLI", "ripgrep · fd · eza"),
        ("런타임·데스크톱", "Deno · Tauri"), ("웹 백엔드", "Axum · Actix"), ("WASM·임베디드", "wasm-pack · no_std"),
        ("블록체인", "Solana · Polkadot"), ("파이썬 백엔드", "ruff · uv · polars"), ("클라우드", "Firecracker · Pingora")]
for i, (a, b) in enumerate(cats):
    box(s, 0.8 + (i % 3) * 4.1, 1.7 + (i // 3) * 1.8, 3.8, 1.55, [a, b], LIGHT if i % 2 == 0 else PALE_OR, BLUE if i % 2 == 0 else ORANGE, 19, True)

# 19 OS·커널
s = slide("OS·커널 — 실험을 벗어난 해", "리눅스 커널 7.0(2026-02)에서 Rust가 공식적으로 실험 딱지를 뗐고, 첫 드라이버는 6.8(2024)에 머지됐습니다. 윈도우 수치는 2023년 보도 기준입니다.")
box(s, 0.6, 2.0, 3.9, 3.0, ["리눅스 커널", "7.0에서 '실험' 종료", "영구 채택", "첫 드라이버 6.8(2024)"], PALE_GR, GREEN, 20, True, INK)
box(s, 4.7, 2.0, 3.9, 3.0, ["안드로이드", "메모리 안전 취약점", "20% 미만(2025)", "밀도 1000x ↓"], LIGHT, BLUE, 20, True, INK)
box(s, 8.8, 2.0, 3.9, 3.0, ["윈도우", "DWriteCore 대부분 Rust", "GDI Regions 일부", "커널 SysCall 사례"], PALE_OR, ORANGE, 20, True, INK)

# 20 파이썬 백엔드
s = slide("파이썬의 속을 Rust로 갈아 끼우다", "사용자는 파이썬 API를 그대로 쓰지만 핫패스는 Rust가 돌립니다. 속도 배수는 블로그·논문 기준의 지시값입니다.")
for i, (a, b) in enumerate([("ruff", "린터·포매터\nAstral"), ("uv", "패키지·환경\nAstral"), ("polars", "데이터프레임\n멀티스레드 Rust"), ("pydantic-core", "검증 엔진\nPydantic V2 코어")]):
    box(s, 0.6 + i * 3.1, 2.1, 2.9, 2.0, [a] + b.split("\n"), LIGHT, BLUE, 20, True)
box(s, 0.6, 4.5, 11.9, 1.0, "공통 패턴: 느린 언어의 핫패스를 Rust 코어로 대체 (Astral은 타입 체커 ty 베타도 공개)", PALE_OR, ORANGE, 18, True, INK)

# 21 기업 사례
s = slide("기업 채택 사례", "공통 동기는 성능·메모리 안전·대규모 비용입니다. 일부 수치는 2차 출처라 1차 블로그 교차 확인이 필요합니다.")
for i, (a, b) in enumerate([("Discord", "Go→Rust · 지연 급등 해소\n처리량 ≈10배 주장"),
                            ("Dropbox", "파일 동기화 엔진\n고동시성 난이도 해결"),
                            ("Cloudflare", "NGINX → Pingora\n메모리 버그 class 제거"),
                            ("AWS", "Firecracker(서버리스 VMM)\nLambda·Fargate 구동")]):
    box(s, 0.6 + i * 3.1, 2.1, 2.9, 2.4, [a] + b.split("\n"), LIGHT, BLUE, 19, True)
txt(s, 0.6, 4.9, 12, 0.6, "제도적 뒷받침: Rust Foundation (2021, AWS·Google·MS·Meta·화웨이)", 18, True, GREEN, PP_ALIGN.CENTER)

# 22 결론
s = slide("", "핵심 결론입니다. 질의응답으로 이어집니다.", dark=True)
txt(s, 0.9, 1.0, 11.5, 0.9, "핵심 정리", 36, True, ORANGE)
txt(s, 0.9, 2.2, 11.5, 3.5, ["1. 핵심은 소유권·빌림·수명 — GC 없이 컴파일 타임에 메모리 안전 보장",
                              "2. 대가는 가파른 러닝커브와 긴 컴파일 시간 (만족도 1위 ↔ 사용량 틈새)",
                              "3. 2025~2026: 커널 7.0에서 실험 종료, 안드로이드 취약점 20% 미만",
                              "4. 생태계는 직접 제품(ripgrep·Deno·Tauri)과 '속 갈아끼우기'(ruff·uv·polars) 두 축"], 21, False, WHITE)
txt(s, 0.9, 6.0, 11.5, 0.8, "Q & A", 40, True, WHITE)

out = os.path.join(HERE, "rust-survey-presentation.pptx")
prs.save(out)
print(f"[완료] {out} ({len(prs.slides)} 슬라이드)")
