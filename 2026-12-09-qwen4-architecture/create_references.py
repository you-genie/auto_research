"""
Qwen4-35B-A3B 해부 — 참고문헌 XLSX 생성 스크립트

실행: uv run --with openpyxl python3 create_references.py
"""
import os

import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter


references = [
    # ---- 1차: 모델 및 공식 문서 ----
    {
        "번호": 1,
        "제목": "Qwen4-35B-A3B 모델 카드",
        "저자/출처": "Qwen Team, Alibaba Group (Hugging Face)",
        "URL": "https://huggingface.co/Qwen/Qwen4-35B-A3B",
        "발행일": "2026-12-04 (2026-12-07 MTP 갱신)",
        "요약": "1차 사양 출처. 층 배치 10 × (3 × (Gated DeltaNet → MoE) → 1 × (QSA → MoE)), 파라미터 35B/활성 3B + n-gram 20B + MTP 2B, 전문가 256개 중 8 라우팅 + 1 공유, 인덱서 예산 512블록/2048토큰, 컨텍스트 1,048,576. reasoning_effort 4단계와 '낮은 추론 강도가 총 시간을 줄이지 않을 수 있다'는 경고, tiktoken 참조 토크나이저와 Jinja 호환 템플릿의 토큰 ID 불일치 경고, 벤치마크 차트(이미지)와 그 각주(Artificial Analysis·Mercor 인용, Work360은 내부 벤치마크) 포함. Apache-2.0.",
        "관련 섹션": "1, 2, 4, 7"
    },
    {
        "번호": 2,
        "제목": "Welcome Qwen 4: Cutting-edge intelligence on-device",
        "저자/출처": "Hugging Face 공식 블로그",
        "URL": "https://huggingface.co/blog/qwen4",
        "발행일": "2026-12-04",
        "요약": "구조 해설과 측정 수치의 주 출처. QSA 인덱서가 토큰을 4개씩 묶어 키를 평균하고 쿼리별 최대 512블록(= 최대 2,048토큰)을 고르는 메커니즘, 잔차 스트림 4개와 게이트 혼합, PLE가 토큰당 16행(bigram 8 + trigram 8)을 읽고 짧은 합성곱으로 인접 패턴을 섞는 동작, ViT 16×16 패치·2×2 병합·비디오 2fps 프레임 쌍. 처리량: H200 141GB 단일 요청 vLLM 약 330 tok/s(TTFT 약 90ms)·64동시 약 2,660 tok/s, SGLang 약 260 tok/s(TTFT 약 80ms)·약 2,180 tok/s. llama.cpp MTP로 M5+Q4에서 생성 22% 가속. SageMaker에서 하이브리드 어텐션 미지원으로 LMCache 비활성화. 활성 파라미터를 약 3.8B, 총 약 56B로 표기(모델 카드와 불일치). 벤치마크는 본문에 숫자 없이 이미지로만 제공.",
        "관련 섹션": "1.1, 2, 5, 6"
    },
    {
        "번호": 3,
        "제목": "Qwen4-35B-A3B config.json",
        "저자/출처": "Qwen Team (Hugging Face)",
        "URL": "https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json",
        "발행일": "2026-12",
        "요약": "모델 카드 서술의 기계적 확인용. layer_types 배열이 linear_attention ×3 + full_attention ×1을 10회 반복(총 40층), full_attention_interval 4, hc_count 4 / hc_lowrank 256(게이트 잔차), indexer_budget 2048 / indexer_compress_ratio 4, ple_layer_ids [2] / ngram_size 3 / ngram_vocab_size_base 10,000,000 / heads_per_ngram 8, num_experts 256 / num_experts_per_tok 8, head_dim 256 / partial_rotary_factor 0.25, max_position_embeddings 1,048,576, mamba_ssm_dtype float32. KV 캐시·GDN 상태 추산의 입력값.",
        "관련 섹션": "2"
    },
    # ---- 아키텍처 근거 ----
    {
        "번호": 4,
        "제목": "On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability",
        "저자/출처": "Zihan Qiu 외, Alibaba Group (arXiv:2608.30320)",
        "URL": "https://arxiv.org/abs/2608.30320",
        "발행일": "2026-08-31",
        "요약": "Qwen4 아키텍처의 설계 근거. Qwen3.8-Flash-Next(125B, 활성 6B, 추가 51B n-gram 테이블)가 14개 사전학습 벤치마크에서 397B-A17B 선행 모델을 8개에서 앞서고 나머지는 최대 2.6점 차로 뒤지며, 활성 파라미터 1/3·학습 토큰 1/3·학습 FLOPs 약 1/9을 사용. GDN + 전역 어텐션 하이브리드(4층당 1층)로 학습한 뒤 연속 사전학습 단계에서 전역 어텐션을 QSA로 교체. 잔차를 4갈래로 넓힌 Gated Residual(GR), 호스트 메모리에서 프리페치하는 n-gram 임베딩. 세 축(품질·비용·안정성) 동시 평가, 'n-gram 어휘를 키우면 loss는 단조 감소하나 다운스트림은 포화' 관측, Muon과 결합해 최적 학습률·배치 크기 상승 및 배치 워밍업 불필요. 주의: 본문 Markdown 미제공으로 초록·메타데이터 범위에서만 확인.",
        "관련 섹션": "3"
    },
    {
        "번호": 9,
        "제목": "Gated Delta Networks: Improving Mamba2 with Delta Rule",
        "저자/출처": "arXiv:2412.06464",
        "URL": "https://arxiv.org/abs/2412.06464",
        "발행일": "2024-12-09",
        "요약": "Qwen4의 30개 선형 어텐션 층이 쓰는 Gated DeltaNet의 원 논문. Mamba2의 게이팅에 델타 규칙 갱신을 결합해 고정 크기 상태를 토큰마다 갱신하며, 추가 어텐션 층을 섞은 하이브리드 구성에서 성능이 더 좋아진다고 보고. Qwen4가 GDN 단독이 아니라 하이브리드를 택한 배경.",
        "관련 섹션": "2.1"
    },
    {
        "번호": 10,
        "제목": "A Systematic Analysis of Hybrid Linear Attention",
        "저자/출처": "arXiv:2507.06457",
        "URL": "https://arxiv.org/abs/2507.06457",
        "발행일": "2025-07-08",
        "요약": "하이브리드 선형 어텐션 설계의 체계적 비교. 선택적 게이팅, 계층적 재귀, 통제된 망각이 Transformer의 회상(recall) 능력 유지에 중요하다고 결론. Qwen4가 선형 어텐션만으로 가지 않고 네 층마다 전역 조회 경로를 남긴 이유의 배경 문헌.",
        "관련 섹션": "2.2"
    },
    # ---- 양자화 및 로컬 실행 ----
    {
        "번호": 5,
        "제목": "Qwen4-35B-A3B · GSQ-RCO GGUFs",
        "저자/출처": "IST-DASLab (Institute of Science and Technology Austria)",
        "URL": "https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF",
        "발행일": "2026-12-08",
        "요약": "메모리 회계의 핵심 근거. 텐서별 민감도에 따라 크기 예산 안에서 정밀도를 배분하는 비균일 GGUF 4종: IQ2_S(2.75bpw, GPU 점유 11.88GB, 파일 13.39GB), Q2_K_XL(3.00, 12.96GB), IQ3_XXS(3.25, 14.03GB, IQ3_S와 품질 동급이면서 1.1GB 작음), IQ3_S(3.50, 15.11GB). n-gram 테이블은 전 빌드 공용 별도 파일로 BF16 40.96GB / Q8_0 21.76GB이며 VRAM을 쓰지 않고 SSD에서 읽힘, 토큰 임베딩은 시스템 메모리 상주. 비트폭 측정 대상은 34.53B 가중치이며 그중 라우팅 전문가가 32.2B. GGUF가 전문가별 타입을 표현할 수 없어 층 단위 배정. 관련 논문 GSQ arXiv:2604.18556, RCO arXiv:2605.00649.",
        "관련 섹션": "1, 5.2"
    },
    {
        "번호": 6,
        "제목": "unsloth/Qwen4-35B-A3B-GGUF 모델 카드",
        "저자/출처": "Unsloth",
        "URL": "https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF",
        "발행일": "2026-12-07",
        "요약": "다운로드 1,700만 회를 넘긴 최다 사용 파생. n-gram 임베딩을 'Engram'이라 부르며 SSD 오프로딩을 자동화해 18GB RAM에서 3비트 GGUF 실행이 가능하다고 안내하고, n-gram 테이블을 교체(swap)할 수 있다고 언급(교체의 품질 영향에 대한 공개 측정은 확인되지 않음). 모든 양자화에 MTP 내장. 미러링된 모델 카드 본문에는 벤치마크 자리에 '결과 정리 중' 문구만 있어, 원본 카드가 공개 직후 갱신되었음을 시사.",
        "관련 섹션": "4.2, 5.3"
    },
    {
        "번호": 7,
        "제목": "ggml-org/Qwen4-35B-A3B-GGUF 파일 목록",
        "저자/출처": "ggml-org (llama.cpp)",
        "URL": "https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF",
        "발행일": "2026-12-07",
        "요약": "llama.cpp 공식 day-0 빌드. 샤드 바이트 합산 기준 Q2_K 27.9GB, Q4_K/Q4_K_M 32.9GB, Q8_0 49.0GB, 비전 인코더 mmproj 0.61GB, MTP 드래프터 Q4_0 1.09GB / Q8_0 2.01GB / BF16 3.76GB. 실행은 llama serve -hf ...:Q6_K 형태이며 MTP는 --spec-type draft-mtp --spec-draft-n-max 3으로 활성화.",
        "관련 섹션": "5.1"
    },
    {
        "번호": 8,
        "제목": "strata-engine/Qwen4-35B-A3B-Strata",
        "저자/출처": "Strata (서드파티 런타임)",
        "URL": "https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata",
        "발행일": "2026-12-08",
        "요약": "양자화 품질 손실을 수치로 공개한 드문 사례. 36개 프롬프트 × 160토큰(5,760토큰)에서 원본 BF16과 다음 토큰 일치율: Ultra(28.08GB) 97.6%/KL 0.0134/확실한 단어 변경 0.04%, Balanced(22.64GB) 96.8%/0.0266/0.13%, Compact(11.49GB) 89.3%/0.2131/3.69%. 모든 패키지가 별도 조회 테이블 파일(Q4 11.52GB 또는 Q8_0 21.76GB)을 요구하며 그래픽 메모리는 쓰지 않음. 최소 사양 VRAM 6GB 또는 16GB 맥. 벤더 자체 측정, 표본 36개로 방향성 참고용.",
        "관련 섹션": "5.4"
    },
    # ---- 생태계 ----
    {
        "번호": 11,
        "제목": "Hugging Face Hub 트렌딩·파생·추론 프로바이더 조회",
        "저자/출처": "Hugging Face Hub (MCP 조회, 2026-12-09)",
        "URL": "https://huggingface.co/models?sort=trending",
        "발행일": "2026-12-09",
        "요약": "생태계 현황의 근거. 트렌딩 1위 Qwen/Qwen4-35B-A3B(좋아요 6,943), 파생 GGUF 상위: unsloth 1,704만 다운로드, AtomicChat Uncensored 429만, synthetic0x Heretic 182만, ggml-org 125만, strata-engine 102만, ISTA-DASLab GSQ-RCO 95만. 라이브 추론 프로바이더는 featherless-ai·primeintellect 2곳으로, 같은 시점 DeepSeek-V4.1-Flash의 13곳과 대조. 검열 해제·abliterated 파생이 트렌딩 상위에 다수.",
        "관련 섹션": "6.2, 6.3"
    },
    {
        "번호": 12,
        "제목": "Qwen/Qwen3.8-Flash-Next 모델 카드 및 config.json",
        "저자/출처": "Qwen Team (Hugging Face)",
        "URL": "https://huggingface.co/Qwen/Qwen3.8-Flash-Next",
        "발행일": "2026-11-07",
        "요약": "벤치마크 비교군이자 아키텍처 선행 모델. config.json 기준 48층(동일하게 linear ×3 + full ×1 반복), hidden_size 2560, hc_count 4 / hc_lowrank 320, indexer_budget 2048 / compress_ratio 4로 Qwen4-35B-A3B와 같은 계열. model_type은 qwen4_exp. 좋아요 7,189.",
        "관련 섹션": "3, 4"
    },
    {
        "번호": 13,
        "제목": "thinkingmachines/Inkling-2-Mini",
        "저자/출처": "Thinking Machines (Hugging Face)",
        "URL": "https://huggingface.co/thinkingmachines/Inkling-2-Mini",
        "발행일": "2026-11-30",
        "요약": "모델 카드 벤치마크 차트의 네 번째 비교 대상. 26B급 MoE이며 아키텍처 식별자는 inkling2_loop(루프/재귀 계열), Apache-2.0. HealthBench Professional 45.7로 Qwen3.8-Flash-Next(34.8)를 크게 앞서는 등 과제별 편차가 큼.",
        "관련 섹션": "4"
    },
]


def create_references_xlsx():
    """참고문헌 XLSX 파일을 생성합니다."""
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "참고문헌"

    HEADER_FILL = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
    ROW_FILL_1 = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
    ROW_FILL_2 = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")

    HEADER_FONT = Font(name="Malgun Gothic", bold=True, color="FFFFFF", size=11)
    BODY_FONT = Font(name="Malgun Gothic", size=10)
    URL_FONT = Font(name="Malgun Gothic", size=10, color="0563C1", underline="single")
    BOLD_FONT = Font(name="Malgun Gothic", bold=True, size=10)

    THIN_BORDER = Border(
        left=Side(style="thin", color="BFBFBF"),
        right=Side(style="thin", color="BFBFBF"),
        top=Side(style="thin", color="BFBFBF"),
        bottom=Side(style="thin", color="BFBFBF"),
    )

    CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
    LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)

    headers = ["번호", "제목", "저자/출처", "URL", "발행일", "요약 (한국어)", "관련 섹션"]
    col_widths = [6, 55, 32, 48, 22, 80, 18]

    for col_idx, (header, width) in enumerate(zip(headers, col_widths), 1):
        cell = ws.cell(row=1, column=col_idx, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = CENTER
        cell.border = THIN_BORDER
        ws.column_dimensions[get_column_letter(col_idx)].width = width

    ordered = sorted(references, key=lambda r: r["번호"])

    for row_idx, ref in enumerate(ordered, 2):
        row_fill = ROW_FILL_1 if row_idx % 2 == 0 else ROW_FILL_2
        values = [
            ref["번호"],
            ref["제목"],
            ref["저자/출처"],
            ref["URL"],
            ref["발행일"],
            ref["요약"],
            ref["관련 섹션"],
        ]

        for col_idx, value in enumerate(values, 1):
            cell = ws.cell(row=row_idx, column=col_idx, value=value)
            cell.fill = row_fill
            cell.border = THIN_BORDER

            if col_idx == 1:
                cell.font = BOLD_FONT
                cell.alignment = CENTER
            elif col_idx == 4:
                cell.font = URL_FONT
                cell.alignment = LEFT
                cell.hyperlink = value
            else:
                cell.font = BODY_FONT
                cell.alignment = LEFT

        ws.row_dimensions[row_idx].height = 110

    ws.row_dimensions[1].height = 25
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}1"

    # ---- 두 번째 시트: 벤치마크 원자료 ----
    ws2 = wb.create_sheet("벤치마크")
    bench_headers = ["벤치마크", "분야", "Qwen4-35B-A3B", "Qwen3.8-Flash-Next", "Qwen3.8-27B", "Inkling2 Mini", "수치 출처"]
    bench_rows = [
        ("DeepSWE v1.1", "소프트웨어 엔지니어링", 61.8, 58.7, 42.2, 48.2, "모델 카드 차트"),
        ("Terminal Bench 4.1", "터미널 에이전트", 21.2, 24.2, 5.6, 5.6, "Artificial Analysis 인용"),
        ("FrontierCode-AA 2.0", "소프트웨어 엔지니어링", 16.1, 27.1, 14.9, 15.1, "Artificial Analysis 인용"),
        ("NL2Repo", "리포지터리 개발", 51.7, 48.1, 42.3, 41.8, "모델 카드 차트"),
        ("Work360", "전문 직무", 42.9, 43.7, 37.1, 30.4, "Qwen 내부 벤치마크"),
        ("APEX Agents v1.1", "전문 에이전트 과제", 59.0, 61.0, 47.5, 50.9, "Mercor 리더보드 인용"),
        ("AA-Briefcase v1.1 (Elo)", "전문 직무", 1486, 1567, 1391, 1263, "Artificial Analysis 인용"),
        ("AutomationBench-AA", "작업 자동화", 57.9, 55.9, 48.2, 41.8, "Artificial Analysis 인용"),
        ("HealthBench Professional", "헬스케어 추론", 47.4, 34.8, 29.8, 45.7, "모델 카드 차트"),
        ("GPQA", "대학원급 추론", 86.9, 91.7, 89.2, 86.9, "모델 카드 차트"),
        ("Chartography", "차트 이해", 27.8, 24.6, 27.8, 22.1, "모델 카드 차트 (min_pixels 4096×32×32)"),
        ("VideoIndex", "비디오 이해", 52.9, 51.4, 51.9, 44.0, "모델 카드 차트"),
    ]
    bench_widths = [28, 22, 18, 22, 16, 16, 38]

    for col_idx, (header, width) in enumerate(zip(bench_headers, bench_widths), 1):
        cell = ws2.cell(row=1, column=col_idx, value=header)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = CENTER
        cell.border = THIN_BORDER
        ws2.column_dimensions[get_column_letter(col_idx)].width = width

    WIN_FILL = PatternFill(start_color="FFF4E6", end_color="FFF4E6", fill_type="solid")

    for row_idx, row in enumerate(bench_rows, 2):
        scores = row[2:6]
        best = max(scores)
        for col_idx, value in enumerate(row, 1):
            cell = ws2.cell(row=row_idx, column=col_idx, value=value)
            cell.border = THIN_BORDER
            if 3 <= col_idx <= 6:
                cell.alignment = CENTER
                if value == best:
                    cell.fill = WIN_FILL
                    cell.font = BOLD_FONT
                else:
                    cell.font = BODY_FONT
            else:
                cell.alignment = LEFT
                cell.font = BODY_FONT
        ws2.row_dimensions[row_idx].height = 20

    note_row = len(bench_rows) + 3
    ws2.cell(row=note_row, column=1,
             value="주: 수치는 모델 카드에 이미지로만 실린 차트를 판독한 값이다. 주황 음영은 해당 행의 최고점. "
                   "열두 개가 동일 조건에서 측정된 동질적 수치가 아니며, 출처 열을 함께 볼 것.").font = BODY_FONT
    ws2.freeze_panes = "A2"

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "qwen4-architecture-references.xlsx")
    wb.save(output_path)
    print(f"[완료] 참고문헌 파일 생성: {output_path}")
    print(f"[정보] 참고문헌 {len(references)}개, 벤치마크 {len(bench_rows)}행 포함")
    return output_path


if __name__ == "__main__":
    create_references_xlsx()
