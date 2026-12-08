"""
Qwen4-35B-A3B 해부 — 발표자료(.pptx) + 슬라이드 아웃라인(.md) 생성 스크립트

실행: uv run --with python-pptx python3 build_pptx.py
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = "Malgun Gothic"

NAVY = RGBColor(0x1F, 0x3A, 0x5F)
BLUE = RGBColor(0x4A, 0x7F, 0xB5)
LIGHT = RGBColor(0xEE, 0xF4, 0xFB)
ORANGE = RGBColor(0xD9, 0x82, 0x2B)
PALE_OR = RGBColor(0xFF, 0xF4, 0xE6)
GREEN = RGBColor(0x6A, 0x9A, 0x4A)
PALE_GR = RGBColor(0xF3, 0xF8, 0xEE)
RED = RGBColor(0xC7, 0x50, 0x50)
PALE_RD = RGBColor(0xFD, 0xEC, 0xEC)
GRAY = RGBColor(0x5A, 0x64, 0x70)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1E, 0x25, 0x2E)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

OUTLINE = []  # (title, visual, points, notes)


# ---------- 도우미 ----------
def txt(slide, x, y, w, h, text, size=16, bold=False, color=INK, align=PP_ALIGN.LEFT,
        anchor=MSO_ANCHOR.TOP, font=FONT):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.05)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = anchor
    lines = text if isinstance(text, list) else [text]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = font
    return tb


def box(slide, x, y, w, h, text="", fill=LIGHT, line=BLUE, size=14, bold=False, color=NAVY,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, align=PP_ALIGN.CENTER, lw=1.25):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    s.shadow.inherit = False
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = 0.12
    tf = s.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = Inches(0.04)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    lines = text if isinstance(text, list) else [text]
    for i, line_t in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line_t
        r.font.size = Pt(size if i == 0 else max(size - 3, 10))
        r.font.bold = bold if i == 0 else False
        r.font.color.rgb = color
        r.font.name = FONT
    return s


def arrow(slide, x1, y1, x2, y2, color=BLUE, w=2.0, dashed=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if dashed:
        d = etree.SubElement(ln, qn("a:prstDash"))
        d.set("val", "dash")
    tail = etree.SubElement(ln, qn("a:tailEnd"))
    tail.set("type", "triangle")
    return c


def base(title, section=None, notes=""):
    s = prs.slides.add_slide(BLANK)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.12))
    bar.fill.solid(); bar.fill.fore_color.rgb = NAVY; bar.line.fill.background()
    txt(s, 0.6, 0.35, 11.5, 0.8, title, size=28, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    if section:
        txt(s, 9.8, 7.02, 3.0, 0.3, section, size=10, color=GRAY, align=PP_ALIGN.RIGHT)
    n = len(prs.slides)
    txt(s, 0.6, 7.02, 1.0, 0.3, str(n), size=10, color=GRAY)
    s.notes_slide.notes_text_frame.text = notes
    return s


def record(title, visual, points, notes):
    OUTLINE.append((title, visual, points, notes))


def divider(num, title, sub, notes):
    s = prs.slides.add_slide(BLANK)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = LIGHT; bg.line.fill.background()
    txt(s, 0.9, 2.2, 3, 1.5, num, size=88, bold=True, color=ORANGE)
    txt(s, 0.9, 3.9, 11, 0.9, title, size=36, bold=True, color=NAVY)
    txt(s, 0.9, 4.8, 11, 0.6, sub, size=18, color=GRAY)
    s.notes_slide.notes_text_frame.text = notes
    record(f"섹션 {num}: {title}", "연한 파란 배경, 큰 번호", [title, sub], notes)


def table(slide, x, y, w, headers, rows, col_w, head_fill=NAVY, size=13, row_h=0.42,
          highlight=None, head_size=13):
    """단순 표. col_w는 비율 리스트."""
    total = sum(col_w)
    xs = []
    cur = x
    for c in col_w:
        xs.append((cur, w * c / total))
        cur += w * c / total
    for i, h in enumerate(headers):
        cx, cw = xs[i]
        box(slide, cx, y, cw, row_h, h, fill=head_fill, line=head_fill, size=head_size,
            bold=True, color=WHITE, shape=MSO_SHAPE.RECTANGLE, lw=0.75)
    for r, row in enumerate(rows):
        yy = y + row_h * (r + 1)
        fill = WHITE if r % 2 else LIGHT
        for i, v in enumerate(row):
            cx, cw = xs[i]
            f, c, b = fill, INK, False
            if highlight and (r, i) in highlight:
                f, c, b = PALE_OR, RGBColor(0x7A, 0x3E, 0x00), True
            box(slide, cx, yy, cw, row_h, str(v), fill=f, line=RGBColor(0xC8, 0xD4, 0xE2),
                size=size, bold=b, color=c, shape=MSO_SHAPE.RECTANGLE, lw=0.5)
    return y + row_h * (len(rows) + 1)


# ---------- 1. 표지 ----------
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
acc = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(3.55), Inches(1.6), Inches(0.08))
acc.fill.solid(); acc.fill.fore_color.rgb = ORANGE; acc.line.fill.background()
txt(s, 0.8, 1.6, 11.5, 1.0, "Qwen4-35B-A3B 해부", size=44, bold=True, color=WHITE)
txt(s, 0.8, 2.6, 11.5, 0.9, "35B라 쓰고 57B라 읽는 모델 — 파라미터를 어디에 둘 것인가",
    size=22, color=RGBColor(0xDC, 0xE8, 0xF5))
txt(s, 0.8, 3.9, 11.5, 0.5, "하이브리드 선형·희소 어텐션 · 게이트 잔차 · SSD로 내려간 n-gram 임베딩",
    size=16, color=RGBColor(0xB8, 0xCC, 0xE4))
txt(s, 0.8, 6.3, 11.5, 0.4, "2026-12-09", size=14, color=RGBColor(0xB8, 0xCC, 0xE4))
notes = ("오늘 다룰 모델은 2026년 12월 4일 공개돼 일주일 만에 허깅페이스 트렌딩 1위에 오른 Qwen4-35B-A3B입니다. "
         "결론부터 말씀드리면, 이 모델이 바꾼 것은 성능이 아니라 파라미터의 배치입니다. "
         "이름의 35B는 실제 크기도, 실제로 필요한 그래픽 메모리도 말해 주지 않습니다. 그 간극을 따라가 보겠습니다.")
s.notes_slide.notes_text_frame.text = notes
record("표지", "네이비 배경, 큰 제목과 부제, 주황 강조선",
       ["Qwen4-35B-A3B 해부", "파라미터를 어디에 둘 것인가"], notes)

# ---------- 2. 아젠다 ----------
notes = ("발표는 세 부분입니다. 먼저 이름이 숨긴 파라미터와 40층 구조를 해부하고, "
         "다음으로 설계 근거와 벤치마크를 정직하게 읽은 뒤, 마지막으로 실제 실행과 선택 기준을 정리하겠습니다.")
s = base("아젠다", None, notes)
items = [("01", "구조 해부", "파라미터 회계 · 40층 · QSA · 게이트 잔차 · n-gram"),
         ("02", "근거와 성능", "테크리포트 3축 평가 · 벤치마크 12개 정직하게 읽기"),
         ("03", "실행과 선택", "메모리 회계의 전복 · 서빙 · 한계 · 선택 기준")]
for i, (n, t, d) in enumerate(items):
    x = 0.9 + i * 4.0
    box(s, x, 2.0, 3.6, 3.4, "", fill=LIGHT, line=BLUE)
    txt(s, x + 0.3, 2.3, 3.0, 0.9, n, size=44, bold=True, color=ORANGE)
    txt(s, x + 0.3, 3.4, 3.0, 0.6, t, size=22, bold=True, color=NAVY)
    txt(s, x + 0.3, 4.15, 3.0, 1.1, d, size=13, color=GRAY)
record("아젠다", "세 개의 번호 카드 (01 02 03)",
       ["01 구조 해부", "02 근거와 성능", "03 실행과 선택"], notes)

divider("01", "구조 해부", "파라미터 회계 · 40층 패턴 · QSA · 게이트 잔차 · n-gram 임베딩",
        "첫 번째 섹션입니다. 이름이 가리지 않은 파라미터가 어디에 있는지부터 보겠습니다.")

# ---------- 4. 파라미터 회계 ----------
notes = ("Qwen4-35B-A3B라는 이름은 총 35B, 토큰당 3B 활성을 뜻합니다. 그런데 모델 카드의 사양을 그대로 읽으면 "
         "여기에 20B짜리 n-gram 임베딩 테이블과 2B짜리 MTP 드래프터가 더 붙습니다. 합치면 약 57B이고, "
         "허브 표기는 56,823.3M, BF16 샤드 바이트를 다 더하면 113.6GB로 정확히 맞습니다. "
         "즉 이름의 35B는 전체의 61퍼센트만 가리킵니다. 그리고 결정적으로, 나머지 중 20B짜리 테이블은 그래픽 메모리에 올라가지 않습니다.")
s = base("이름이 숨기는 것 — 파라미터 회계", "01 구조", notes)
table(s, 0.8, 1.6, 11.7,
      ["구성 요소", "파라미터", "어디에 사는가", "토큰당 활성"],
      [["백본 (MoE 40층)", "35B", "가속기 (VRAM)", "3B"],
       ["n-gram 임베딩 테이블", "20B", "호스트 메모리 / SSD", "16행 조회"],
       ["MTP 드래프터", "2B", "선택적", "투기적 디코딩 시"],
       ["합계", "약 57B", "— Hub 표기 56,823.3M —", "BF16 113.6 GB"]],
      [3.4, 1.6, 3.2, 2.4], highlight={(1, 0), (1, 1), (1, 2), (3, 0), (3, 1)})
box(s, 0.8, 4.5, 11.7, 1.0,
    "이름의 \"35B\"는 전체의 61%만 가리킨다. 나머지 39% 중 20B 테이블은 VRAM에 올라가지 않는다.",
    fill=PALE_OR, line=ORANGE, size=19, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
txt(s, 0.8, 5.75, 11.7, 1.0,
    ["n-gram 테이블 BF16 = 40.96 GB · Q8_0 = 21.76 GB → llama.cpp는 SSD에서 읽는다",
     "양자화 빌드가 비트폭을 재는 대상은 이 둘을 뺀 34.53B 가중치뿐 (라우팅 전문가가 그중 32.2B)"],
    size=14, color=GRAY)
record("이름이 숨기는 것 — 파라미터 회계", "4행 표(구성요소/파라미터/위치/활성)와 하단 주황 강조 띠",
       ["35B + 20B n-gram + 2B MTP = 약 57B", "이름은 전체의 61%만 가리킴", "20B 테이블은 VRAM 밖"], notes)

# ---------- 5. 배치 도식 ----------
notes = ("이 그림이 오늘 발표의 핵심입니다. 왼쪽 VRAM에는 매 토큰 계산에 쓰이는 MoE 백본만 올라갑니다. "
         "2.75비트 빌드 기준 11.88GB입니다. 토큰 임베딩은 시스템 메모리에, 40GB가 넘는 n-gram 테이블은 SSD에 있고 "
         "층 2에서 필요한 16행만 읽어 옵니다. 전통적으로는 모델 크기가 곧 필요한 VRAM이었지만, 여기서는 그 연결이 끊어집니다.")
s = base("배치가 설계다 — VRAM · RAM · SSD", "01 구조", notes)
box(s, 0.8, 1.9, 3.5, 2.6, ["VRAM", "MoE 백본 35B", "토큰당 3B 활성", "2.75bit 빌드: 11.88 GB"],
    fill=PALE_OR, line=ORANGE, size=20, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
box(s, 4.9, 1.9, 3.5, 1.1, ["호스트 RAM", "토큰 임베딩 248,320 × 2,048"], fill=LIGHT, line=BLUE, size=18, bold=True)
box(s, 4.9, 3.4, 3.5, 1.1, ["SSD", "n-gram 테이블 20B"], fill=PALE_GR, line=GREEN, size=18, bold=True)
box(s, 9.0, 1.9, 3.5, 2.6, ["읽기 비용", "BF16 40.96 GB", "Q8_0 21.76 GB", "VRAM 점유 0"],
    fill=PALE_GR, line=GREEN, size=18, bold=True, color=RGBColor(0x2F, 0x4A, 0x1E))
arrow(s, 4.3, 2.45, 4.9, 2.45)
arrow(s, 4.3, 3.95, 4.9, 3.95, color=GREEN)
arrow(s, 8.4, 3.95, 9.0, 3.95, color=GREEN)
box(s, 0.8, 5.0, 11.7, 1.4,
    ["Qwen4가 바꾼 것은 \"같은 크기에서 더 똑똑해졌다\"가 아니다",
     "모델 크기와 VRAM 요구량의 연결을 끊었다 — 활성 경로는 VRAM, 조회 테이블은 스토리지"],
    fill=NAVY, line=NAVY, size=20, bold=True, color=WHITE)
record("배치가 설계다 — VRAM · RAM · SSD", "VRAM(주황) / RAM·SSD(초록) 블록과 화살표, 하단 네이비 결론 띠",
       ["VRAM에는 활성 경로만", "n-gram 테이블은 SSD 조회", "모델 크기 ≠ VRAM"], notes)

# ---------- 6. 40층 패턴 ----------
notes = ("층 배치는 한 줄로 요약됩니다. Gated DeltaNet 세 층 뒤에 Qwen Sparse Attention 한 층, 이 네 층 묶음이 열 번 반복돼 총 40층입니다. "
         "config.json의 layer_types 배열과 full_attention_interval 4가 그대로 이를 확인해 줍니다. "
         "그리고 층 2에 단 한 번 n-gram 임베딩 레이어가 끼어듭니다. 30개 층은 고정 크기 상태를, 10개 층만 전역 조회를 담당합니다.")
s = base("40층의 반복 패턴", "01 구조", notes)
txt(s, 0.8, 1.55, 11.7, 0.5, "10 × ( 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE) )",
    size=19, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
for i in range(3):
    box(s, 1.2 + i * 2.6, 2.3, 2.3, 1.4, ["GDN", "선형 어텐션", "→ MoE"], fill=LIGHT, line=BLUE, size=18, bold=True)
    if i < 2:
        arrow(s, 3.5 + i * 2.6, 3.0, 3.8 + i * 2.6, 3.0)
arrow(s, 9.3, 3.0, 9.6, 3.0, color=ORANGE, w=3)
box(s, 9.6, 2.3, 2.5, 1.4, ["QSA", "희소 어텐션", "→ MoE"], fill=PALE_OR, line=ORANGE, size=18, bold=True,
    color=RGBColor(0x7A, 0x3E, 0x00))
txt(s, 0.8, 3.85, 11.7, 0.4, "이 네 층 묶음 × 10 = 40층", size=15, color=GRAY, align=PP_ALIGN.CENTER)
table(s, 0.8, 4.4, 11.7,
      ["", "층 수", "메모리 성격", "문맥 길이와의 관계"],
      [["Gated DeltaNet", "30", "고정 크기 상태 행렬", "상수 — 약 63 MB / 시퀀스"],
       ["Qwen Sparse Attention", "10", "KV 캐시", "선형 증가 — 20 KB / 토큰"]],
      [3.2, 1.2, 3.3, 4.0], highlight={(0, 3), (1, 3)})
txt(s, 0.8, 6.45, 11.7, 0.4, "※ 63 MB와 20 KB는 config.json 값으로 필자가 직접 계산한 추산치",
    size=12, color=GRAY, align=PP_ALIGN.CENTER)
record("40층의 반복 패턴", "GDN 3개 + QSA 1개 흐름도와 하단 2행 비교표",
       ["(GDN ×3 → QSA ×1) × 10 = 40층", "30개는 고정 상태, 10개는 KV 캐시", "상수 63MB vs 토큰당 20KB"], notes)

# ---------- 7. KV 캐시 ----------
notes = ("하이브리드 배치가 메모리에 주는 효과를 직접 계산해 보겠습니다. "
         "토큰당 KV 바이트는 층수 곱하기 KV헤드 2개 곱하기 헤드차원 256 곱하기 K와 V 2 곱하기 2바이트입니다. "
         "40층 전부가 전역 어텐션이라면 토큰당 80KB, 1M 컨텍스트에서 80GB입니다. "
         "실제로는 QSA 층 10개뿐이라 20KB, 20GB로 4배가 줄어듭니다. "
         "여기에 서빙 단에서 KV 캐시를 NVFP4로, 인덱서 KV를 FP8로 두는 설정이 더해집니다.")
s = base("하이브리드 배치만으로 KV 캐시 4배 절감", "01 구조", notes)
box(s, 0.8, 1.7, 11.7, 0.75,
    "토큰당 KV = 층수 × KV헤드 2 × 헤드차원 256 × (K+V) 2 × 2바이트",
    fill=LIGHT, line=BLUE, size=18, bold=True)
table(s, 0.8, 2.75, 11.7,
      ["가정", "토큰당 KV", "1M 컨텍스트"],
      [["40개 층 전부 전역 어텐션이라면", "80 KB", "80 GB"],
       ["실제 Qwen4 — QSA 10개 층만", "20 KB", "20 GB"],
       ["+ 선형 어텐션 30개 층 상태", "길이 무관", "약 63 MB 상수"]],
      [5.5, 3.1, 3.1], highlight={(1, 1), (1, 2), (2, 2)})
box(s, 0.8, 4.65, 5.6, 1.5, ["서빙 측 추가 절감", "vLLM: --kv-cache-dtype nvfp4", "--attention-config.indexer_kv_dtype fp8"],
    fill=PALE_GR, line=GREEN, size=16, bold=True, color=RGBColor(0x2F, 0x4A, 0x1E))
box(s, 6.9, 4.65, 5.6, 1.5, ["SGLang", "--qsa-indexer-dtype fp8_e4m3", "--mamba-ssm-dtype bfloat16"],
    fill=PALE_GR, line=GREEN, size=16, bold=True, color=RGBColor(0x2F, 0x4A, 0x1E))
txt(s, 0.8, 6.35, 11.7, 0.4, "인덱서 KV와 본 KV 캐시가 서로 다른 정밀도로 관리된다 — QSA 구조의 운영상 귀결",
    size=14, color=GRAY, align=PP_ALIGN.CENTER)
record("하이브리드 배치만으로 KV 캐시 4배 절감", "공식 띠 + 3행 표 + 좌우 서빙 설정 카드",
       ["80 KB → 20 KB / 토큰", "1M에서 80 GB → 20 GB", "인덱서 KV는 별도 정밀도"], notes)

# ---------- 8. QSA 인덱서 ----------
notes = ("그렇다면 전역 조회를 담당하는 열 개 층은 어떻게 동작할까요. 통짜 어텐션이 아닙니다. "
         "인덱서가 토큰을 네 개씩 묶어 키를 평균해 압축 블록을 만듭니다. 100만 토큰이면 25만 블록이 됩니다. "
         "쿼리마다 그중 최대 512개 블록을 고르고, 선택된 블록 안의 개별 토큰, 즉 최대 2,048개에만 어텐션합니다. "
         "config.json의 indexer_budget 2048과 compress_ratio 4가 정확히 이 숫자입니다. "
         "인덱서 자체는 쿼리 헤드 4개, 공유 키 헤드 1개짜리 MQA로 본체보다 훨씬 가볍습니다.")
s = base("Qwen Sparse Attention — 인덱서가 2,048토큰으로 줄인다", "01 구조", notes)
steps = [("문맥", "1,000,000 토큰", LIGHT, BLUE),
         ("인덱서", "4토큰씩 키 평균\n→ 250,000 블록", LIGHT, BLUE),
         ("선택", "쿼리별 top-512 블록", LIGHT, BLUE),
         ("어텐션", "개별 토큰 최대 2,048개", PALE_OR, ORANGE)]
for i, (a, b, f, l) in enumerate(steps):
    x = 0.75 + i * 3.15
    box(s, x, 2.0, 2.75, 1.7, [a] + b.split("\n"), fill=f, line=l, size=18, bold=True,
        color=NAVY if i < 3 else RGBColor(0x7A, 0x3E, 0x00))
    if i < 3:
        arrow(s, x + 2.75, 2.85, x + 3.15, 2.85, color=ORANGE if i == 2 else BLUE)
txt(s, 0.75, 3.9, 11.8, 0.4, "512 블록 × 4 토큰 = 2,048   ←   indexer_budget: 2048 · indexer_compress_ratio: 4",
    size=15, bold=True, color=GRAY, align=PP_ALIGN.CENTER)
table(s, 1.6, 4.5, 10.1,
      ["구성", "설정"],
      [["쿼리 / KV 헤드", "16 / 2 (GQA 8:1), 헤드 차원 256"],
       ["회전 위치 임베딩", "256차원 중 64차원에만 적용 (partial_rotary_factor 0.25)"],
       ["인덱서", "MQA · 쿼리 헤드 4 · 공유 키 헤드 1 · 헤드 차원 128"]],
      [3.0, 7.1])
record("Qwen Sparse Attention — 인덱서가 2,048토큰으로", "4단계 흐름 + 설정 표",
       ["1M → 25만 블록 → top-512 → 2,048토큰", "indexer_budget 2048 / ratio 4", "인덱서는 경량 MQA"], notes)

# ---------- 9. 게이트 잔차 ----------
notes = ("일반 트랜스포머는 잔차 스트림이 하나입니다. Qwen4는 토큰 임베딩의 복사본 네 개로 시작해 네 개의 잔차 스트림을 유지합니다. "
         "블록 앞에서 학습된 게이트가 네 스트림을 하나의 입력으로 섞고, 블록이 만든 하나의 출력을 네 스트림이 각각 학습된 스케일로 더합니다. "
         "config.json에서는 hc_count 4, hc_lowrank 256입니다. 선행 테크리포트는 이를 Gated Residual이라 부르고 "
         "목적을 학습 안정성과 용량 확보에 둡니다.")
s = base("Gated Residual — 잔차 스트림을 넷으로", "01 구조", notes)
for i in range(4):
    box(s, 0.9, 1.75 + i * 0.85, 2.2, 0.68, f"스트림 {i + 1}", fill=LIGHT, line=BLUE, size=16, bold=True)
box(s, 3.7, 2.6, 2.1, 1.5, ["입력 게이트", "4 → 1 혼합"], fill=PALE_GR, line=GREEN, size=16, bold=True,
    color=RGBColor(0x2F, 0x4A, 0x1E))
box(s, 6.3, 2.35, 3.0, 2.0, ["블록", "GDN 또는 QSA", "→ MoE", "라우팅 8 + 공유 1"],
    fill=PALE_OR, line=ORANGE, size=17, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
box(s, 9.8, 2.6, 2.6, 1.5, ["출력 게이트", "스트림별 스케일 α 학습"], fill=PALE_GR, line=GREEN, size=16, bold=True,
    color=RGBColor(0x2F, 0x4A, 0x1E))
for i in range(4):
    arrow(s, 3.1, 2.09 + i * 0.85, 3.7, 3.35, color=BLUE, w=1.25)
arrow(s, 5.8, 3.35, 6.3, 3.35)
arrow(s, 9.3, 3.35, 9.8, 3.35)
arrow(s, 11.1, 4.1, 11.1, 5.4, color=ORANGE, w=2.5)
box(s, 0.9, 5.4, 11.5, 0.75, "출력 하나를 네 스트림이 각각 학습된 스케일 α₁~α₄ 로 더한다  ·  hc_count: 4 · hc_lowrank: 256",
    fill=LIGHT, line=BLUE, size=17, bold=True)
txt(s, 0.9, 6.35, 11.5, 0.4, "테크리포트의 명명: GR(Gated Residual) — 목적은 학습 안정성과 용량 확보",
    size=14, color=GRAY, align=PP_ALIGN.CENTER)
record("Gated Residual — 잔차 스트림을 넷으로", "좌측 4개 스트림 → 입력 게이트 → 블록 → 출력 게이트 → 스트림 환류",
       ["잔차 스트림 4개 유지", "입력은 게이트로 혼합, 출력은 스케일 환류", "hc_count 4 / hc_lowrank 256"], notes)

# ---------- 10. n-gram 임베딩 ----------
notes = ("오늘 발표에서 가장 중요한 부분입니다. Qwen4는 층 2에 단 한 번 n-gram 임베딩 레이어를 둡니다. "
         "기준 어휘는 1,000만이고 bigram과 trigram을 다룹니다. 토큰마다 16개 행을 읽는데 8개는 직전 두 토큰을, "
         "8개는 직전 세 토큰을 인코딩합니다. 층은 이 16개를 하나로 합치고, 잔차 스트림별 기여도를 게이팅하고, "
         "짧은 합성곱으로 인접 패턴을 섞습니다. 왜 중요하냐면, 이건 행렬 곱이 아니라 조회이기 때문입니다. "
         "20B가 늘어도 토큰당 연산은 거의 늘지 않고, 조회이므로 가속기 메모리에 있을 필요도 없습니다. "
         "같은 것을 자료마다 n-gram embedding, PLE, Engram이라고 다르게 부르니 혼동하지 마십시오.")
s = base("n-gram 임베딩 — 가속기 밖에 둔 용량", "01 구조", notes)
box(s, 0.8, 1.7, 5.5, 2.5,
    ["층 2에 단 한 번 (ple_layer_ids: [2])", "", "기준 어휘 10,000,000 · ngram_size 3",
     "토큰당 16행 조회 = bigram 8 + trigram 8", "16행 결합 → 스트림별 게이팅 → 짧은 합성곱"],
    fill=LIGHT, line=BLUE, size=16, bold=True, align=PP_ALIGN.LEFT)
box(s, 6.9, 1.7, 5.6, 2.5,
    ["왜 가속기 밖에 둘 수 있나", "", "행렬 곱이 아니라 조회(lookup)",
     "→ 20B가 늘어도 토큰당 FLOPs는 거의 불변", "→ 호스트 메모리에서 프리페치 / SSD 상주"],
    fill=PALE_GR, line=GREEN, size=16, bold=True, color=RGBColor(0x2F, 0x4A, 0x1E), align=PP_ALIGN.LEFT)
box(s, 0.8, 4.5, 11.7, 0.85,
    "모델 카드: \"추가 연산이나 가속기 메모리 오버헤드 없이 품질을 개선한다\"",
    fill=PALE_OR, line=ORANGE, size=19, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
table(s, 2.4, 5.6, 8.5,
      ["자료", "부르는 이름"],
      [["Qwen 모델 카드", "n-gram embedding"],
       ["Hugging Face 블로그", "PLE (Per-Layer N-gram Embedding)"],
       ["Unsloth 문서", "Engram"]],
      [3.4, 5.1], row_h=0.38, size=14)
record("n-gram 임베딩 — 가속기 밖에 둔 용량", "좌우 2개 카드(사양/이유) + 강조 띠 + 용어 대조표",
       ["층 2에 한 번, 토큰당 16행 조회", "행렬 곱이 아니라 조회라서 오프로딩 가능", "n-gram = PLE = Engram"], notes)

divider("02", "근거와 성능", "테크리포트의 세 축 평가 · 벤치마크 12개 정직하게 읽기",
        "두 번째 섹션입니다. 이 구조가 어디서 왔는지, 그리고 실제로 무엇을 얻고 잃었는지 보겠습니다.")

# ---------- 12. 설계 근거 ----------
notes = ("이 아키텍처는 하늘에서 떨어지지 않았습니다. 2026년 8월 공개된 테크리포트가 같은 구조를 "
         "Qwen3.8-Flash-Next에서 먼저 검증했습니다. 125B에 활성 6B, 거기에 51B짜리 n-gram 테이블이 붙은 모델입니다. "
         "14개 사전학습 벤치마크에서 397B-A17B 선행 모델을 8개에서 앞서고 나머지는 최대 2.6점 차로 뒤지면서, "
         "활성 파라미터 3분의 1, 학습 토큰 3분의 1, 학습 FLOPs는 약 9분의 1을 썼습니다. "
         "다만 본문 PDF는 확인하지 못했고 초록 범위에서만 말씀드리는 점을 밝혀 둡니다.")
s = base("설계 근거 — Qwen3.8-Next 테크리포트", "02 근거", notes)
box(s, 0.8, 1.6, 11.7, 1.1,
    ["Qwen3.8-Flash-Next (125B · 활성 6B · 추가 51B n-gram 테이블)",
     "14개 사전학습 벤치마크에서 397B-A17B 선행 모델 대비 8승 · 나머지도 최대 2.6점 차"],
    fill=LIGHT, line=BLUE, size=18, bold=True)
for i, (a, b) in enumerate([("1/3", "활성 파라미터"), ("1/3", "학습 토큰"), ("≈1/9", "학습 FLOPs")]):
    x = 1.5 + i * 3.6
    box(s, x, 2.95, 3.0, 1.3, "", fill=PALE_OR, line=ORANGE)
    txt(s, x, 3.05, 3.0, 0.7, a, size=36, bold=True, color=ORANGE, align=PP_ALIGN.CENTER)
    txt(s, x, 3.75, 3.0, 0.4, b, size=15, color=GRAY, align=PP_ALIGN.CENTER)
table(s, 0.8, 4.5, 11.7,
      ["평가 축", "묻는 질문"],
      [["품질", "loss와 다운스트림 벤치마크가 함께 좋아지는가"],
       ["비용", "학습 · 프리필 · 디코드 각각에서 얼마나 비싸지는가"],
       ["안정성", "최적 하이퍼파라미터가 어떻게 이동하고, 학습이 깨지지 않는가"]],
      [2.6, 9.1], row_h=0.4, size=14)
txt(s, 0.8, 6.5, 11.7, 0.4, "※ 본문 Markdown 미제공 — 초록·메타데이터 범위에서만 확인 (arXiv:2608.30320)",
    size=12, color=GRAY, align=PP_ALIGN.CENTER)
record("설계 근거 — Qwen3.8-Next 테크리포트", "선행 모델 성과 띠 + 1/3·1/3·1/9 카드 + 3축 평가표",
       ["선행 모델 대비 8승, 최대 2.6점 차", "활성 1/3 · 토큰 1/3 · FLOPs 1/9", "품질·비용·안정성 3축 동시 평가"], notes)

# ---------- 13. loss != downstream ----------
notes = ("리포트의 관측 하나가 특히 값집니다. n-gram 어휘를 키우면 loss는 단조롭게 내려가지만 다운스트림 정확도는 포화한다는 것입니다. "
         "사전학습 loss를 최적화 신호로 삼아 테이블을 계속 키우면 디스크와 읽기 대역폭만 쓰고 실제 능력은 늘지 않습니다. "
         "Qwen4의 기준 어휘가 1,000만에서 멈춘 배경으로도 읽힙니다. "
         "두 번째로, 희소 어텐션은 처음부터 학습하지 않습니다. 전역 어텐션으로 학습한 뒤 연속 사전학습 단계에서 QSA로 갈아 끼웁니다. "
         "세 번째로, 이 아키텍처와 Muon 옵티마이저는 최적 학습률과 배치 크기를 위로 밀어 올립니다. "
         "기존 레시피를 그대로 쓰면 최적점을 벗어난 채 비교하게 된다는 경고입니다.")
s = base("리포트가 남긴 세 가지 경고", "02 근거", notes)
cards = [("loss ≠ 다운스트림",
          "n-gram 어휘를 키우면\nloss는 단조 감소\n다운스트림은 포화",
          "loss만 보고 테이블을 키우면\n디스크와 대역폭만 소모", PALE_RD, RED),
         ("QSA는 나중에 갈아 끼운다",
          "GDN + 전역 어텐션으로 학습\n→ 연속 사전학습에서\n전역 어텐션을 QSA로 교체",
          "희소 어텐션을 처음부터\n학습하지 않는다", LIGHT, BLUE),
         ("하이퍼파라미터 지형이 바뀐다",
          "Muon과 결합 시\n최적 학습률·배치 크기 상승\n배치 워밍업 불필요",
          "기존 레시피 그대로 쓰면\n최적점 밖에서 비교하게 됨", PALE_OR, ORANGE)]
for i, (t, body, foot, f, l) in enumerate(cards):
    x = 0.7 + i * 4.0
    box(s, x, 1.65, 3.7, 0.8, t, fill=l, line=l, size=18, bold=True, color=WHITE)
    box(s, x, 2.45, 3.7, 2.3, body.split("\n"), fill=f, line=l, size=16, bold=True)
    box(s, x, 4.9, 3.7, 1.5, foot.split("\n"), fill=WHITE, line=l, size=14, color=GRAY)
txt(s, 0.7, 6.6, 11.9, 0.4, "모델을 쓰는 입장보다 구조를 이식하려는 입장에 더 값진 세 가지",
    size=14, color=GRAY, align=PP_ALIGN.CENTER)
record("리포트가 남긴 세 가지 경고", "3개 카드(제목 띠 + 본문 + 각주)",
       ["loss 단조 감소, 다운스트림은 포화", "QSA는 연속 사전학습에서 교체", "Muon과 함께 최적 HP가 이동"], notes)

# ---------- 14. 벤치마크 전체 ----------
notes = ("이제 숫자입니다. 모델 카드가 싣는 12개 벤치마크를 그대로 옮겼습니다. "
         "비교군은 같은 아키텍처의 선행 대형 모델 Qwen3.8-Flash-Next, 종전 주력 덴스 모델 Qwen3.8-27B, "
         "그리고 Thinking Machines의 Inkling2 Mini입니다. "
         "주황 음영이 각 행의 최고점인데, 보시다시피 Qwen4가 전부를 쓸어 담지 않습니다. "
         "선행 대형 모델과 정확히 6승 6패입니다.")
s = base("벤치마크 12개 — 전체", "02 성능", notes)
rows = [["DeepSWE v1.1", "61.8", "58.7", "42.2", "48.2"],
        ["Terminal Bench 4.1", "21.2", "24.2", "5.6", "5.6"],
        ["FrontierCode-AA 2.0", "16.1", "27.1", "14.9", "15.1"],
        ["NL2Repo", "51.7", "48.1", "42.3", "41.8"],
        ["Work360", "42.9", "43.7", "37.1", "30.4"],
        ["APEX Agents v1.1", "59.0", "61.0", "47.5", "50.9"],
        ["AA-Briefcase v1.1 (Elo)", "1486", "1567", "1391", "1263"],
        ["AutomationBench-AA", "57.9", "55.9", "48.2", "41.8"],
        ["HealthBench Professional", "47.4", "34.8", "29.8", "45.7"],
        ["GPQA", "86.9", "91.7", "89.2", "86.9"],
        ["Chartography", "27.8", "24.6", "27.8", "22.1"],
        ["VideoIndex", "52.9", "51.4", "51.9", "44.0"]]
best = {0: 1, 1: 2, 2: 2, 3: 1, 4: 2, 5: 2, 6: 2, 7: 1, 8: 1, 9: 2, 10: 1, 11: 1}
hl = {(r, c) for r, c in best.items()}
hl |= {(10, 3)}  # Chartography 동률
table(s, 1.0, 1.55, 11.3,
      ["벤치마크", "Qwen4-35B-A3B", "Qwen3.8-Flash-Next", "Qwen3.8-27B", "Inkling2 Mini"],
      rows, [3.6, 2.1, 2.3, 1.7, 1.8], row_h=0.395, size=13, head_size=12, highlight=hl)
txt(s, 1.0, 6.85, 11.3, 0.4,
    "주황 = 행 최고점 · 수치는 모델 카드에 이미지로만 실린 차트를 판독 · 출처가 섞여 있음(§4.2)",
    size=11, color=GRAY, align=PP_ALIGN.CENTER)
record("벤치마크 12개 — 전체", "12행 비교표, 행 최고점 주황 음영",
       ["Flash-Next와 6승 6패", "Qwen3.8-27B에는 압도적", "단 GPQA는 예외"], notes)

# ---------- 15. 정직하게 읽기 ----------
notes = ("정직하게 읽어 보겠습니다. 마케팅 문구는 체급을 훨씬 뛰어넘는다는 것이고, 숫자는 그보다 미묘합니다. "
         "백본 3.6배, 활성 2배 차이를 생각하면 6승 6패는 좋은 성적이지만, 더 작은데 더 좋다는 요약은 사실이 아닙니다. "
         "가장 큰 승리는 헬스케어에서 12.6점, 가장 큰 패배는 프런티어 코드에서 11점입니다. "
         "그리고 반드시 짚어야 할 것이 GPQA입니다. 86.9로 비교군 네 모델 중 최저이고, 구형 27B 덴스 모델보다도 낮습니다.")
s = base("정직하게 읽기 — 6승 6패", "02 성능", notes)
box(s, 0.8, 1.6, 5.7, 2.1,
    ["이기는 쪽 (6)", "HealthBench Professional  +12.6", "NL2Repo  +3.6   ·   Chartography  +3.2",
     "DeepSWE  +3.1   ·   AutomationBench  +2.0   ·   VideoIndex  +1.5"],
    fill=PALE_GR, line=GREEN, size=16, bold=True, color=RGBColor(0x2F, 0x4A, 0x1E), align=PP_ALIGN.LEFT)
box(s, 6.8, 1.6, 5.7, 2.1,
    ["지는 쪽 (6)", "FrontierCode-AA  −11.0", "GPQA  −4.8   ·   Terminal Bench  −3.0",
     "APEX Agents  −2.0   ·   Work360  −0.8   ·   AA-Briefcase  −81 Elo"],
    fill=PALE_RD, line=RED, size=16, bold=True, color=RGBColor(0x7A, 0x1E, 0x1E), align=PP_ALIGN.LEFT)
txt(s, 0.8, 3.8, 11.7, 0.4, "vs Qwen3.8-Flash-Next — 백본 3.6배 · 활성 2배 차이의 상대",
    size=15, color=GRAY, align=PP_ALIGN.CENTER)
box(s, 0.8, 4.4, 11.7, 1.8,
    ["⚠  GPQA 86.9 — 비교군 네 모델 중 최저, 구형 Qwen3.8-27B(89.2)보다도 낮다",
     "",
     "희소한 사실 회상이 필요한 과제이고, 전역 어텐션을 2,048토큰 예산으로 바꾸고",
     "조밀한 파라미터를 n-gram 조회로 대체한 구조가 가장 불리할 법한 지점 (인과는 추정)"],
    fill=PALE_RD, line=RED, size=18, bold=True, color=RGBColor(0x7A, 0x1E, 0x1E))
txt(s, 0.8, 6.4, 11.7, 0.4, "실무 결론: 지식 집약 QA가 주 용도라면 기본값으로 삼기 전에 자체 측정이 필요하다",
    size=15, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
record("정직하게 읽기 — 6승 6패", "좌우 승/패 카드 + 하단 GPQA 경고 박스",
       ["최대 승리 HealthBench +12.6", "최대 패배 FrontierCode −11.0", "GPQA는 비교군 최저"], notes)

# ---------- 16. 출처 주의 ----------
notes = ("숫자를 쓰기 전에 출처를 확인해야 합니다. 모델 카드 각주에 따르면 12개가 같은 조건에서 나온 동질적 수치가 아닙니다. "
         "네 개는 Artificial Analysis에서, 하나는 Mercor 리더보드에서 인용한 값이고, Work360은 Qwen 자체 내부 벤치마크입니다. "
         "게다가 수치 자체가 모델 카드에 이미지로만 실려 있습니다. 텍스트 표가 없어서 저도 차트를 판독해 옮겼습니다. "
         "Unsloth가 미러링한 카드 사본에는 같은 자리에 결과 정리 중이라고만 적혀 있어서, 카드가 공개 직후 갱신된 것으로 보입니다. "
         "즉 이 수치는 다시 바뀔 수 있습니다.")
s = base("수치를 쓰기 전에 — 출처가 섞여 있다", "02 성능", notes)
table(s, 0.8, 1.6, 11.7,
      ["출처 유형", "해당 벤치마크", "검증 가능성"],
      [["Artificial Analysis 인용", "Terminal Bench · FrontierCode · AA-Briefcase · AutomationBench", "제3자 리더보드"],
       ["Mercor 리더보드 인용", "APEX Agents v1.1", "제3자 리더보드"],
       ["Qwen 내부 벤치마크", "Work360", "외부 검증 불가"],
       ["측정 설정 명시 없음", "DeepSWE · NL2Repo · HealthBench · GPQA · VideoIndex", "조건 불명"],
       ["측정 설정 명시", "Chartography (min_pixels 4096×32×32)", "재현 가능"]],
      [3.0, 6.3, 2.4], row_h=0.44, size=13, highlight={(2, 0), (2, 2)})
box(s, 0.8, 4.4, 11.7, 1.5,
    ["⚠  수치는 모델 카드에 이미지로만 실린 차트를 판독한 값이다",
     "Hugging Face 공식 블로그도 본문에 숫자를 싣지 않는다",
     "Unsloth 미러 카드에는 같은 자리에 \"벤치마크 결과 정리 중\" — 공개 직후 갱신된 흔적"],
    fill=PALE_OR, line=ORANGE, size=17, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
record("수치를 쓰기 전에 — 출처가 섞여 있다", "출처 유형별 5행 표 + 판독 경고 박스",
       ["5개는 제3자 리더보드 인용", "Work360은 내부 벤치마크", "수치는 이미지로만 제공"], notes)

divider("03", "실행과 선택", "메모리 회계의 전복 · 서빙 · 한계 · 선택 기준",
        "마지막 섹션입니다. 이 모델이 트렌딩 1위를 차지한 실질적 이유, 즉 실제로 어떻게 돌아가는지를 보겠습니다.")

# ---------- 18. 메모리 회계 전복 ----------
notes = ("오스트리아 IST의 DASLab이 내놓은 비균일 양자화 빌드가 이 구조의 특성을 가장 선명하게 보여 줍니다. "
         "텐서마다 민감도에 따라 정밀도를 배분하는 경사 기반 탐색을 씁니다. "
         "표에서 꼭 보실 것은 GPU 점유 열입니다. 2.75비트 빌드가 11.88GB입니다. "
         "그런데 모든 빌드는 40.96GB짜리 n-gram 테이블 파일을 추가로 필요로 하고, 그것은 VRAM을 전혀 쓰지 않습니다. "
         "디스크에서는 54GB를 차지하는 57B 모델이 그래픽 메모리는 12GB만 쓰는 겁니다. "
         "이것이 Qwen4의 거래 조건입니다. 저장 공간과 디스크 랜덤 읽기 대역폭으로 VRAM을 사는 거래입니다.")
s = base("메모리 회계의 전복 — GSQ-RCO 비균일 양자화", "03 실행", notes)
table(s, 0.8, 1.55, 11.7,
      ["빌드", "평균 비트폭", "GPU 점유", "임베딩", "파일 크기", "비고"],
      [["IQ2_S", "2.75", "11.88 GB", "1.02 GB", "13.39 GB", "최소"],
       ["Q2_K_XL", "3.00", "12.96 GB", "1.02 GB", "14.46 GB", ""],
       ["IQ3_XXS", "3.25", "14.03 GB", "1.02 GB", "15.54 GB", "IQ3_S와 품질 동급, 1.1 GB 작음"],
       ["IQ3_S", "3.50", "15.11 GB", "1.02 GB", "16.61 GB", ""],
       ["n-gram 테이블 (BF16)", "—", "없음", "—", "40.96 GB", "전 빌드 공용 · SSD 상주"],
       ["n-gram 테이블 (Q8_0)", "—", "없음", "—", "21.76 GB", "디스크 절약용"]],
      [2.5, 1.5, 1.5, 1.3, 1.5, 3.4], row_h=0.42, size=12, head_size=12,
      highlight={(0, 2), (4, 2), (4, 4), (5, 2)})
box(s, 0.8, 4.8, 11.7, 1.3,
    ["디스크 54 GB (13.39 + 40.96)   ·   VRAM 11.88 GB",
     "저장 공간과 디스크 랜덤 읽기 대역폭으로 VRAM을 사는 거래"],
    fill=NAVY, line=NAVY, size=20, bold=True, color=WHITE)
txt(s, 0.8, 6.25, 11.7, 0.6,
    ["\"GPU 점유\"는 -ngl 99로 전부 올렸을 때 llama.cpp가 VRAM에 두는 양 — n-gram 테이블은 포함되지 않는다",
     "라우팅 전문가가 측정 대상 34.53B 중 32.2B를 차지해 양자화 예산을 사실상 독점"],
    size=12, color=GRAY, align=PP_ALIGN.CENTER)
record("메모리 회계의 전복 — GSQ-RCO", "6행 양자화 표 + 네이비 결론 띠",
       ["2.75bit 빌드 GPU 점유 11.88 GB", "n-gram 테이블은 VRAM 0", "디스크로 VRAM을 사는 거래"], notes)

# ---------- 19. 로컬 실행 선택지 ----------
notes = ("실제 선택지를 정리하면 이렇습니다. llama.cpp 공식 빌드는 공개 당일부터 지원했고 샤드 합산 크기는 표와 같습니다. "
         "Unsloth는 같은 메커니즘을 Engram이라 부르면서 SSD 오프로딩을 자동화해 18GB RAM에서 3비트 실행이 된다고 안내하고, "
         "n-gram 테이블을 바꿔 끼울 수 있다고까지 언급합니다. "
         "오른쪽은 Strata가 공개한 품질 손실 수치입니다. 드물게 정직한 공개인데, Compact 빌드는 원본이 90퍼센트 이상 확신하는 토큰조차 "
         "3.69퍼센트를 다르게 씁니다. 작은 빌드를 거의 같다고 생각하면 안 된다는 뜻입니다. "
         "다만 36개 프롬프트짜리 벤더 자체 측정이니 방향성 참고로만 쓰십시오.")
s = base("로컬 실행 — 빌드 선택과 품질 손실", "03 실행", notes)
txt(s, 0.8, 1.5, 5.6, 0.35, "llama.cpp 공식 GGUF (샤드 합산)", size=15, bold=True, color=NAVY)
table(s, 0.8, 1.9, 5.6,
      ["빌드", "총 크기"],
      [["Q2_K", "27.9 GB"], ["Q4_K / Q4_K_M", "32.9 GB"], ["Q8_0", "49.0 GB"],
       ["mmproj (비전)", "0.61 GB"], ["mtp 드래프터", "1.09 ~ 3.76 GB"]],
      [3.2, 2.4], row_h=0.38, size=13)
txt(s, 6.9, 1.5, 5.6, 0.35, "Strata 자체 측정 — 원본 BF16과 다음 토큰 일치율", size=15, bold=True, color=NAVY)
table(s, 6.9, 1.9, 5.6,
      ["패키지", "크기", "일치율", "확실한 단어 변경"],
      [["Ultra", "28.08 GB", "97.6%", "0.04%"],
       ["Balanced", "22.64 GB", "96.8%", "0.13%"],
       ["Compact", "11.49 GB", "89.3%", "3.69%"]],
      [1.6, 1.4, 1.2, 1.9], row_h=0.38, size=12, head_size=11,
      highlight={(2, 2), (2, 3)})
box(s, 0.8, 4.3, 5.6, 1.3, ["Unsloth \"Engram\"", "SSD 오프로딩 자동화 → 18 GB RAM에서 3bit 실행",
                            "n-gram 테이블 교체(swap) 가능"],
    fill=PALE_GR, line=GREEN, size=15, bold=True, color=RGBColor(0x2F, 0x4A, 0x1E))
box(s, 6.9, 4.3, 5.6, 1.3, ["Apple Silicon", "oMLX: QSA·게이트 잔차 전용 Metal 커널, PLE SSD 오프로딩",
                            "llama.cpp MTP: M5 + Q4에서 생성 22% 가속"],
    fill=LIGHT, line=BLUE, size=15, bold=True)
box(s, 0.8, 5.85, 11.7, 0.85,
    "Compact 89.3% — 원본이 90% 이상 확신하는 토큰도 3.69%를 다르게 쓴다. \"거의 같다\"가 아니다.",
    fill=PALE_OR, line=ORANGE, size=17, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
record("로컬 실행 — 빌드 선택과 품질 손실", "좌: GGUF 크기표 / 우: Strata 일치율표, 하단 경고 띠",
       ["Q4_K_M 32.9 GB", "Compact 일치율 89.3%", "Engram SSD 오프로딩으로 18 GB RAM 실행"], notes)

# ---------- 20. 서빙 ----------
notes = ("서버 쪽 수치입니다. H200 141기가 한 장, BF16 체크포인트, MTP 드래프트 토큰 2개 조건에서 "
         "vLLM이 단일 요청 약 330 tok/s에 TTFT 90밀리초, 64 동시 요청에서 총 2,660 tok/s입니다. SGLang은 그보다 조금 낮습니다. "
         "그런데 더 중요한 것은 아래 경고입니다. SageMaker 배포 가이드는 LMCache를 끕니다. 하이브리드 어텐션 층을 지원하지 않기 때문입니다. "
         "KV 캐시를 전제로 만들어진 기존 최적화 계층이 이 구조와 부딪힐 수 있다는 뜻입니다. "
         "벤치마크 숫자가 좋아도 자기 스택의 어느 조각이 떨어져 나가는지를 먼저 확인해야 합니다.")
s = base("서빙 — 처리량과 호환성 비용", "03 실행", notes)
txt(s, 0.8, 1.5, 11.7, 0.35, "NVIDIA H200 141GB 1장 · BF16 · MTP 드래프트 2토큰 · 툴 호출/추론 활성화",
    size=14, color=GRAY, align=PP_ALIGN.CENTER)
table(s, 1.6, 1.95, 10.1,
      ["엔진", "단일 요청", "TTFT", "64 동시 요청 총 출력"],
      [["vLLM", "약 330 tok/s", "약 90 ms", "약 2,660 tok/s"],
       ["SGLang", "약 260 tok/s", "약 80 ms", "약 2,180 tok/s"]],
      [2.0, 2.6, 2.0, 3.5], row_h=0.44, size=15)
box(s, 0.8, 3.65, 11.7, 1.5,
    ["⚠  새 아키텍처의 비용", "",
     "SageMaker 가이드는 LMCache를 비활성화한다 — 하이브리드 어텐션 층을 지원하지 않기 때문",
     "KV 캐시를 전제한 프리픽스 캐싱 · 캐시 오프로딩 · 일부 배치 전략과 충돌할 수 있다"],
    fill=PALE_RD, line=RED, size=17, bold=True, color=RGBColor(0x7A, 0x1E, 0x1E))
box(s, 0.8, 5.35, 5.6, 1.1, ["전용 파서 필요", "--tool-call-parser qwen4", "--reasoning-parser qwen4"],
    fill=LIGHT, line=BLUE, size=16, bold=True)
box(s, 6.9, 5.35, 5.6, 1.1, ["접근성은 아직 좁다", "라이브 추론 프로바이더 2곳",
                             "(비교: DeepSeek-V4.1-Flash 13곳)"],
    fill=PALE_OR, line=ORANGE, size=16, bold=True, color=RGBColor(0x7A, 0x3E, 0x00))
record("서빙 — 처리량과 호환성 비용", "처리량 표 + LMCache 경고 + 파서/프로바이더 카드",
       ["vLLM 330 tok/s · 64동시 2,660 tok/s", "LMCache 미지원", "프로바이더 2곳뿐"], notes)

# ---------- 21. 한계 ----------
notes = ("한계를 한 장에 모았습니다. 성능 쪽에서는 GPQA 퇴보와 프런티어 코드 격차, 그리고 벤치마크 출처 혼재입니다. "
         "운영 쪽에서는 스토리지 요구, 최적화 계층 충돌, 토크나이저 이중화, 프로바이더 희소입니다. "
         "마지막으로 자료 자체의 불일치가 있습니다. 활성 파라미터가 3B인지 3.8B인지 자료마다 다르고, "
         "12월 7일에 MTP 모듈이 교체돼 그 이전 GGUF는 재다운로드를 검토해야 합니다.")
s = base("한계와 주의점", "03 실행", notes)
groups = [("성능", RED, PALE_RD,
           ["GPQA 86.9 — 비교군 최저", "FrontierCode 16.1 vs 27.1", "벤치마크 출처 혼재 · 이미지로만 제공"]),
          ("운영", ORANGE, PALE_OR,
           ["n-gram 테이블 21.8~41.0 GB 추가", "LMCache 등 최적화 계층 충돌", "느린 저장장치에서는 손해"]),
          ("자료", BLUE, LIGHT,
           ["활성 3B(카드) vs 3.8B(블로그)", "Jinja 템플릿은 토큰 ID 불일치", "2026-12-07 MTP 모듈 교체"])]
for i, (t, l, f, items2) in enumerate(groups):
    x = 0.7 + i * 4.0
    box(s, x, 1.6, 3.7, 0.75, t, fill=l, line=l, size=20, bold=True, color=WHITE)
    box(s, x, 2.35, 3.7, 3.0, "", fill=f, line=l)
    for j, it in enumerate(items2):
        txt(s, x + 0.25, 2.6 + j * 0.95, 3.2, 0.85, "· " + it, size=14, color=INK)
box(s, 0.7, 5.65, 11.9, 1.0,
    "설계 근거(테크리포트)는 Qwen3.8-Flash-Next 대상이며, 초록 범위에서만 확인했다 — Qwen4로의 전이는 제조사 서술 외 근거 없음",
    fill=LIGHT, line=BLUE, size=16, bold=True)
record("한계와 주의점", "성능/운영/자료 3개 그룹 카드 + 하단 소싱 주의 띠",
       ["GPQA 퇴보와 출처 혼재", "스토리지·최적화 계층 비용", "자료 간 수치 불일치"], notes)

# ---------- 22. 선택 가이드 ----------
notes = ("선택 기준으로 정리하겠습니다. VRAM이 6에서 12기가면 GSQ-RCO 저비트 빌드나 Strata Compact에 Q8 테이블을 쓰고, "
         "24에서 32기가면 Q4_K_M이나 Balanced 이상에 BF16 테이블을 권합니다. "
         "H100이나 H200급이면 처리량이 중요한지 지식 QA 정확도가 중요한지를 먼저 묻습니다. 후자라면 GPQA를 확인하고 다른 모델과 비교해야 합니다. "
         "GPU가 없거나 API로 쓸 거라면 아직 이릅니다. 프로바이더가 둘뿐입니다.")
s = base("무엇을 고를 것인가", "03 선택", notes)
box(s, 0.8, 1.6, 2.6, 0.9, "VRAM 예산은?", fill=NAVY, line=NAVY, size=18, bold=True, color=WHITE)
paths = [("6 ~ 12 GB", "GSQ-RCO IQ2_S / IQ3_XXS 또는 Strata Compact\n+ n-gram Q8_0 (21.8 GB)", PALE_GR, GREEN),
         ("24 ~ 32 GB", "Q4_K_M GGUF 또는 Strata Balanced · Ultra\n+ n-gram BF16 (41.0 GB)", PALE_GR, GREEN),
         ("H100 / H200급", "vLLM + FP8 체크포인트 · MTP 2토큰 · NVFP4 KV\n단, 지식 QA가 주 용도면 GPQA 먼저 확인", LIGHT, BLUE),
         ("GPU 없음 / API", "Qwen Cloud · featherless-ai · primeintellect\n프로바이더 2곳 — 관리형 의존 설계에는 아직 이름", PALE_OR, ORANGE)]
for i, (cond, act, f, l) in enumerate(paths):
    y = 2.7 + i * 1.08
    box(s, 0.8, y, 2.6, 0.92, cond, fill=f, line=l, size=16, bold=True)
    arrow(s, 3.4, y + 0.46, 3.8, y + 0.46, color=l)
    box(s, 3.8, y, 8.7, 0.92, act.split("\n"), fill=WHITE, line=l, size=15, bold=True, align=PP_ALIGN.LEFT)
record("무엇을 고를 것인가", "VRAM 예산 분기 4줄 (조건 → 권장 구성)",
       ["6~12 GB: 저비트 + Q8 테이블", "24~32 GB: Q4_K_M + BF16 테이블", "API는 아직 이름"], notes)

# ---------- 23. 결론 ----------
notes = ("정리하겠습니다. 첫째, Qwen4가 바꾼 것은 성능이 아니라 파라미터의 배치입니다. 활성 경로는 VRAM에, 조회 테이블은 스토리지에 둡니다. "
         "둘째, 그 대가가 있습니다. 선행 대형 모델과 6승 6패이고 GPQA는 비교군 최저입니다. 좋아진 것과 나빠진 것을 함께 봐야 합니다. "
         "셋째, 모델을 쓰는 입장보다 구조를 이식하려는 입장에 더 값진 것은 테크리포트의 세 축 평가와 loss가 다운스트림과 따로 움직인다는 관측입니다. "
         "질문 받겠습니다.")
s = base("결론", None, notes)
takeaways = [("1", "바뀐 것은 성능이 아니라 배치", "활성 경로는 VRAM, 조회 테이블은 SSD — 모델 크기와 VRAM의 연결을 끊었다"),
             ("2", "대가가 있다", "선행 대형 모델과 6승 6패 · GPQA 86.9는 비교군 최저 · 벤치마크 출처 혼재"),
             ("3", "이식하려는 쪽에 더 값지다", "세 축 동시 평가 · loss는 내려가도 다운스트림은 포화 · HP 지형이 함께 이동")]
for i, (n, a, b) in enumerate(takeaways):
    y = 1.6 + i * 1.5
    box(s, 0.8, y, 11.7, 1.25, "", fill=LIGHT, line=BLUE)
    txt(s, 1.0, y + 0.15, 0.9, 0.9, n, size=36, bold=True, color=ORANGE)
    txt(s, 2.0, y + 0.12, 10, 0.5, a, size=20, bold=True, color=NAVY)
    txt(s, 2.0, y + 0.65, 10, 0.5, b, size=14, color=GRAY)
box(s, 4.4, 6.2, 4.5, 0.7, "Q & A", fill=NAVY, line=NAVY, size=22, bold=True, color=WHITE)
record("결론 / Q&A", "3개 요약 카드와 하단 Q&A 버튼",
       ["바뀐 것은 배치", "대가가 있다", "이식하려는 쪽에 더 값지다"], notes)

pptx_path = os.path.join(HERE, "qwen4-architecture-presentation.pptx")
prs.save(pptx_path)
print("saved", pptx_path, "slides:", len(prs.slides))

# ---------- 아웃라인 마크다운 ----------
lines = ["> 📊 **발표자료(PPTX)**: [qwen4-architecture-presentation.pptx](./qwen4-architecture-presentation.pptx)",
         "",
         "# Qwen4-35B-A3B 해부 — 발표 슬라이드 아웃라인",
         "",
         "본 문서는 [블로그](./qwen4-architecture-blog.md)의 발표용 슬라이드 구성안이다. "
         "슬라이드 본문은 최소한의 문구와 도식 중심이며, 상세는 스피커 노트에 둔다.",
         ""]
for i, (t, v, pts, nt) in enumerate(OUTLINE, 1):
    lines += [f"## Slide {i}: {t}", "", f"**Visual**: {v}", "", "**Key Points**:"]
    lines += [f"- {p}" for p in pts]
    lines += ["", f"**Speaker Notes**: {nt}", ""]
md_path = os.path.join(HERE, "qwen4-architecture-presentation.md")
open(md_path, "w", encoding="utf-8").write("\n".join(lines))
print("saved", md_path)
