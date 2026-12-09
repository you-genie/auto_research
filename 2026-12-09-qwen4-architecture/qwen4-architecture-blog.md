---
layout: default
title: "Qwen4-35B-A3B 해부: 35B라 쓰고 57B라 읽는 모델 — 하이브리드 선형·희소 어텐션과 SSD로 내려간 n-gram 임베딩 (2026)"
date: 2026-12-09
categories: [research, llm]
tags: [qwen4, qwen, moe, gated-deltanet, linear-attention, sparse-attention, n-gram-embedding, engram, gated-residual, mtp, speculative-decoding, gguf, quantization, local-llm, long-context]
---

# Qwen4-35B-A3B 해부

> 📊 **발표자료**: [qwen4-architecture-presentation.pptx](./qwen4-architecture-presentation.pptx)

<div class="doc-hero" markdown="1">
**이 글이 답하려는 질문** — 2026년 12월 4일 공개된 Qwen4-35B-A3B는 닷새 만에 Hugging Face 트렌딩 1위를 차지했고, 파생 GGUF 하나가 다운로드 1,700만 회를 넘겼다. 그런데 이름의 "35B-A3B"는 이 모델의 실제 크기도, 실제로 필요한 메모리도 말해 주지 않는다. 이 모델은 구조적으로 무엇이 다르고, 그 구조가 **메모리 회계를 어떻게 뒤집었으며**, 벤치마크에서 실제로 무엇을 얻고 무엇을 잃었는가.

**3줄 요약**
1. Qwen4의 핵심은 성능이 아니라 **배치(placement)**다. 40개 층 중 30개는 고정 크기 상태를 쓰는 Gated DeltaNet 선형 어텐션이고 10개만 희소 어텐션(QSA)이며, 여기에 20B짜리 n-gram 임베딩 테이블이 **가속기 바깥(호스트 메모리·SSD)에 상주**한다. 그 결과 전체 57B 파라미터 중 VRAM이 책임지는 부분이 극적으로 줄어, 2.75비트 빌드 기준 **GPU 점유 11.88 GB**로 1M 컨텍스트 모델이 돈다.
2. 벤치마크상 Qwen4-35B-A3B는 **자기보다 3.6배 큰 Qwen3.8-Flash-Next(125B-A6B)와 12개 과제에서 6승 6패**다. 소프트웨어 엔지니어링·자동화·헬스케어·비디오에서 이기고, 터미널 에이전트·프런티어 코드·GPQA에서 진다. 특히 **GPQA 86.9는 비교군 네 모델 중 최저**이며, 이 글은 그 퇴보를 숨기지 않고 다룬다.
3. 설계 근거는 선행 테크리포트([arXiv:2608.30320](https://arxiv.org/abs/2608.30320))에 있다. 핵심 주장은 "loss·다운스트림 정확도·효율·학습 안정성은 하나의 설계 문제"라는 것이며, 실제로 **n-gram 어휘를 키우면 loss는 단조 감소하지만 다운스트림 정확도는 포화**한다는 관측이 보고된다. 벤치마크 수치만 보고 이 구조를 따라 하면 그 함정을 반복한다.
</div>

<div class="toc" markdown="1">
<span class="toc-title">목차</span>
1. [이름이 숨기는 것 — 파라미터 회계](#sec1)
2. [아키텍처 해부 — 40층의 반복 패턴](#sec2)
3. [왜 이렇게 만들었나 — 선행 테크리포트가 말하는 설계 원칙](#sec3)
4. [벤치마크 — 무엇을 얻고 무엇을 잃었나](#sec4)
5. [메모리 회계의 전복 — 로컬 실행](#sec5)
6. [서빙 — 처리량과 생태계 현황](#sec6)
7. [한계와 주의점](#sec7)
8. [무엇을 고를 것인가](#sec8)
9. [참고문헌](#sec9)
10. [학습 퀴즈](#sec10)
</div>

---

## 1. 이름이 숨기는 것 — 파라미터 회계 {#sec1}

`Qwen4-35B-A3B`라는 이름은 "총 35B, 토큰당 3B 활성"을 뜻한다. 하지만 모델 카드의 사양을 그대로 읽으면 숫자가 셋 더 붙는다. [\[1\]](#ref1){:.cite}

| 구성 요소 | 파라미터 | 어디에 사는가 | 토큰당 활성 |
| :--- | ---: | :--- | :--- |
| 백본 (MoE 40층) | 35B | 가속기(VRAM) | 3B |
| n-gram 임베딩 테이블 | 20B | **호스트 메모리 / SSD** | 토큰당 16행 조회 |
| MTP 드래프터 | 2B | 선택적 | 투기적 디코딩 시 |
| **합계** | **약 57B** | | |

Hub가 표시하는 파라미터 수는 56,823.3M, 즉 56.8B다. BF16 체크포인트 33개 샤드의 바이트를 더하면 **113.6 GB**로, 56.8B × 2바이트와 정확히 맞는다(직접 계산). 다시 말해 이름의 "35B"는 **전체의 61%만 가리킨다.**

핵심은 나머지 39%가 어디에 있느냐다. 20B짜리 n-gram 테이블은 BF16으로 **40.96 GB**인데, llama.cpp 구현에서 이 테이블은 VRAM에 올라가지 않고 SSD에서 읽힌다. [\[5\]](#ref5){:.cite} 토큰 임베딩 역시 시스템 메모리에 머문다. 양자화 빌드가 비트폭을 측정하는 대상은 이 둘을 뺀 **34.53B 가중치**뿐이다.

<div class="callout callout-key" markdown="1">
**이 글의 중심 주장.** Qwen4가 바꾼 것은 "같은 크기에서 더 똑똑해졌다"가 아니라 **"모델 크기와 VRAM 요구량의 연결을 끊었다"**이다. 아래의 모든 설계 선택 — 선형 어텐션, 희소 어텐션, 게이트 잔차, 오프-가속기 임베딩 — 은 이 한 문장의 서로 다른 측면이다.
</div>

```mermaid
flowchart LR
  subgraph V["VRAM — 매 토큰 계산"]
    B["MoE 백본 35B<br/>토큰당 3B 활성<br/><i>2.75bit 빌드: 11.88 GB</i>"]
  end
  subgraph R["호스트 RAM"]
    T["토큰 임베딩<br/>248,320 × 2048"]
  end
  subgraph S["SSD — 조회만"]
    N["n-gram 테이블 20B<br/><i>BF16 40.96 GB</i><br/><i>Q8_0 21.76 GB</i>"]
  end
  B <-->|"층 2에서 16행 prefetch"| N
  B <--> T
  classDef v fill:#fff4e6,stroke:#d9822b,stroke-width:1.5px,color:#7a3e00;
  classDef r fill:#eef4fb,stroke:#4a7fb5,stroke-width:1px,color:#1F4E79;
  classDef s fill:#f3f8ee,stroke:#6a9a4a,stroke-width:1px,color:#2f4a1e;
  class B v; class T r; class N s;
```

### 1.1 "3B 활성"도 자료마다 다르다

모델 카드는 활성 파라미터를 3B로 적지만, Hugging Face의 공개 블로그는 **토큰당 약 3.8B 활성**, n-gram 약 20.5B, 총 약 56B로 적는다. [\[2\]](#ref2){:.cite} Hub 리포지터리 목록에는 57B(원본)와 56B(ggml-org GGUF)가 함께 표시된다. 차이는 어떤 구성 요소를 "활성"으로 셀 것인가(공유 전문가, 게이트, n-gram 조회분)에 달린 집계 규칙 문제로 보이며, 어느 쪽도 공식 정정이 나와 있지 않다. 이 글은 수치를 인용할 때 출처를 함께 밝힌다.

---

## 2. 아키텍처 해부 — 40층의 반복 패턴 {#sec2}

모델 카드가 밝히는 층 배치는 한 줄이다. [\[1\]](#ref1){:.cite}

> 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE))

`config.json`의 `layer_types` 배열도 `linear_attention` 3개 뒤에 `full_attention` 1개가 열 번 반복되는 형태이고, `full_attention_interval`은 4다. [\[3\]](#ref3){:.cite} 즉 **40개 층 중 30개는 선형 어텐션, 10개만 희소 어텐션**이다.

```mermaid
flowchart TB
  subgraph BLK["반복 블록 × 10 (총 40층)"]
    direction LR
    L1["GDN<br/>→ MoE"] --> L2["GDN<br/>→ MoE"] --> L3["GDN<br/>→ MoE"] --> L4["<b>QSA</b><br/>→ MoE"]
  end
  E["토큰 임베딩<br/>vocab 248,320<br/>hidden 2,048"] --> P
  P["층 2: n-gram 임베딩(PLE)<br/>bigram·trigram 조회 16행"] --> BLK
  BLK --> O["LM head 248,320"]
  BLK -.-> M["MTP 1층<br/>투기적 디코딩 드래프터"]
  classDef g fill:#eef4fb,stroke:#4a7fb5,color:#1F4E79;
  classDef q fill:#fff4e6,stroke:#d9822b,stroke-width:1.5px,color:#7a3e00;
  classDef p fill:#f3f8ee,stroke:#6a9a4a,color:#2f4a1e;
  class L1,L2,L3 g; class L4 q; class P p;
```

### 2.1 Gated DeltaNet — 고정 크기 메모리 (30개 층)

Gated DeltaNet(GDN)은 2024년 말 제안된 선형 어텐션 계열로, Mamba2의 게이팅에 델타 규칙(delta rule) 갱신을 결합한 구조다. [\[9\]](#ref9){:.cite} 일반 어텐션이 과거 모든 토큰의 키·값을 보관하는 반면, GDN은 **고정 크기 상태 행렬을 토큰마다 갱신**한다. 문맥이 길어져도 상태 크기가 자라지 않는다는 뜻이다.

Qwen4의 설정은 값 헤드 32개, 키·쿼리 헤드 16개, 헤드 차원 128이다. [\[1\]](#ref1){:.cite} 상태 텐서를 `(값 헤드 32 × 키 차원 128 × 값 차원 128)`로 보고 `mamba_ssm_dtype: float32`를 적용하면 층당 약 2.1 MB, 30개 층 전부 합쳐 **시퀀스당 약 63 MB**로 추산된다(직접 계산). 중요한 것은 이 값이 **문맥 길이와 무관하게 상수**라는 점이다.

### 2.2 Qwen Sparse Attention — 전역 조회를 남겨 두는 10개 층

선형 어텐션만으로는 "문맥 어딘가의 특정 토큰을 정확히 집어내는" 회상(recall) 능력이 떨어진다는 것이 하이브리드 선형 어텐션 연구의 일관된 관측이다. [\[10\]](#ref10){:.cite} Qwen4는 네 층마다 한 번 전역 조회 경로를 끼워 넣되, 그것을 통짜 어텐션이 아니라 **인덱서가 달린 희소 어텐션**으로 만든다.

동작은 이렇다. 인덱서가 토큰을 **4개씩 묶어 키를 평균**해 압축 표현을 만들고, 각 쿼리는 이 압축 블록 중 **최대 512개**를 고른다. 그다음 실제 어텐션은 선택된 블록 안의 개별 토큰들, 즉 **최대 2,048개 토큰**을 본다. [\[2\]](#ref2){:.cite} `config.json`의 `indexer_budget: 2048`, `indexer_compress_ratio: 4`가 이 숫자와 정확히 맞물린다. [\[3\]](#ref3){:.cite} 인덱서 자체는 쿼리 헤드 4개·공유 키 헤드 1개의 MQA로, 본체보다 훨씬 가볍다.

```mermaid
flowchart LR
  A["문맥 1,000,000 토큰"] --> B["인덱서<br/>4토큰씩 묶어 키 평균<br/>→ 250,000 블록"]
  B --> C["쿼리별 top-512 블록 선택"]
  C --> D["선택 블록 내 개별 토큰<br/><b>최대 2,048개</b>에만 어텐션"]
  D --> E["출력"]
  classDef n fill:#eef4fb,stroke:#4a7fb5,color:#1F4E79;
  classDef hot fill:#fff4e6,stroke:#d9822b,stroke-width:1.5px,color:#7a3e00;
  class A,B,C,E n; class D hot;
```

쿼리 헤드는 16개, KV 헤드는 2개(GQA 8:1)이고 헤드 차원은 256이지만 회전 위치 임베딩은 그중 64차원에만 적용된다(`partial_rotary_factor: 0.25`). [\[1\]](#ref1){:.cite}[\[3\]](#ref3){:.cite}

**KV 캐시가 줄어드는 양을 직접 계산해 보면** 이렇다. 토큰당 KV 바이트 = `층수 × KV헤드 2 × 헤드차원 256 × (K+V) 2 × 2바이트`.

| 가정 | 토큰당 KV | 1M 컨텍스트 |
| :--- | ---: | ---: |
| 40개 층 전부 전역 어텐션이라면 | 80 KB | 80 GB |
| **실제 Qwen4 (QSA 10개 층만)** | **20 KB** | **20 GB** |

하이브리드 배치 하나만으로 **4배**가 줄고, 여기에 서빙 측에서 KV 캐시를 NVFP4로, 인덱서 KV를 FP8로 두는 설정이 더해진다. [\[2\]](#ref2){:.cite} 선형 어텐션 30개 층은 앞서 본 63 MB 상수만 쓴다.

### 2.3 Gated Residual — 잔차 스트림을 넷으로

일반 트랜스포머는 잔차 스트림이 하나다. Qwen4는 토큰 임베딩의 복사본 **4개**로 시작해 네 개의 잔차 스트림을 유지한다. 어텐션 블록이나 MoE 블록 앞에서 학습된 게이트가 네 스트림을 하나의 입력으로 섞고, 블록이 만들어 낸 **하나의 출력**을 네 스트림이 각각 **학습된 스케일**로 더한다. [\[2\]](#ref2){:.cite} `config.json`에서는 `hc_count: 4`, `hc_lowrank: 256`이며, 모델 카드는 이를 "Gated Residual: 분기 4개, 병목 랭크 256"으로 적는다. [\[1\]](#ref1){:.cite}[\[3\]](#ref3){:.cite}

선행 테크리포트는 이를 **GR(Gated Residual)**이라 부르며 "잔차 스트림을 네 갈래로 넓히고 원소별 게이트로 읽는 설계"라고 기술하고, 목적을 학습 안정성과 용량 확보에 둔다. [\[4\]](#ref4){:.cite}

```mermaid
flowchart TB
  E["토큰 임베딩 (2,048차원)"] --> S1 & S2 & S3 & S4
  S1["스트림 1"] & S2["스트림 2"] & S3["스트림 3"] & S4["스트림 4"] --> G["입력 게이트<br/>4 → 1 혼합"]
  G --> BL["블록<br/>(GDN 또는 QSA) → MoE<br/>라우팅 전문가 8 + 공유 1"]
  BL --> OG["출력 게이트<br/>스트림별 스케일 학습"]
  OG -->|"× α₁"| S1
  OG -->|"× α₂"| S2
  OG -->|"× α₃"| S3
  OG -->|"× α₄"| S4
  classDef s fill:#eef4fb,stroke:#4a7fb5,color:#1F4E79;
  classDef b fill:#fff4e6,stroke:#d9822b,stroke-width:1.5px,color:#7a3e00;
  class S1,S2,S3,S4 s; class BL,G,OG b;
```

### 2.4 n-gram 임베딩 — 가속기 밖에 둔 용량

이 글에서 가장 중요한 부분이다. Qwen4는 **층 2에 한 번만** n-gram 임베딩 레이어를 둔다(`ple_layer_ids: [2]`). 기준 어휘 크기는 **1,000만**이고 `ngram_size`는 3, 즉 bigram과 trigram을 다룬다. [\[1\]](#ref1){:.cite}[\[3\]](#ref3){:.cite}

Hugging Face 블로그의 설명에 따르면 각 토큰은 이 층에서 **16개 행**을 읽는다. 8개는 직전 두 토큰(bigram)을, 8개는 직전 세 토큰(trigram, 현재 토큰과 앞의 두 개)을 인코딩한다. 층은 16개 임베딩을 하나로 합치고, 각 잔차 스트림에 대한 기여도를 게이팅하며, 짧은 합성곱으로 인접 패턴을 섞는다. [\[2\]](#ref2){:.cite}

왜 중요한가. **이 테이블은 조회(lookup)일 뿐 행렬 곱이 아니다.** 20B 파라미터가 늘어나도 토큰당 FLOPs는 거의 늘지 않는다. 그리고 조회이므로 가속기 메모리에 있을 필요가 없다. 테크리포트의 표현을 빌리면 "백본 바깥에서 용량을 추가하되 테이블은 호스트 메모리에서 프리페치한다". [\[4\]](#ref4){:.cite} 모델 카드가 "추가 연산이나 가속기 메모리 오버헤드 없이 품질을 개선한다"고 쓴 근거가 이것이다. [\[1\]](#ref1){:.cite}

<div class="callout callout-key" markdown="1">
**용어 정리.** 같은 것을 자료마다 다르게 부른다. 모델 카드는 **n-gram embedding**, Hugging Face 블로그는 **PLE(Per-Layer N-gram Embedding)**, Unsloth 문서는 **Engram**이라 부른다. [\[1\]](#ref1){:.cite}[\[2\]](#ref2){:.cite}[\[6\]](#ref6){:.cite} 셋 다 `config.json`의 `ple_*`·`ngram_*` 필드를 가리킨다.
</div>

### 2.5 MoE, MTP, 비전 인코더

- **MoE**: 층마다 라우팅 전문가 **256개** 중 8개 활성 + 공유 전문가 1개. 전문가 중간 차원은 512로 작다. 라우팅 전문가가 비트폭 측정 대상 34.53B 중 **32.2B**를 차지해 양자화 예산을 사실상 독점한다. [\[1\]](#ref1){:.cite}[\[5\]](#ref5){:.cite}
- **MTP(Multi-Token Prediction)**: 1개 층짜리 드래프터로 투기적 디코딩에 쓴다. 2026-12-07 업데이트에서 MTP 모듈만 교체되었고 본체 가중치는 그대로라, 출력 품질에는 영향이 없다고 공지됐다. [\[1\]](#ref1){:.cite}
- **비전**: ViT가 이미지를 16×16 패치로 인코딩하고 2×2 패치 묶음을 하나의 시각 토큰으로 병합한다. 비디오는 초당 2프레임으로 샘플링하고 연속 두 프레임을 쌍으로 묶어 쌍 내부에서 전 패치가 상호 어텐션한다. [\[2\]](#ref2){:.cite} 즉 이 모델은 텍스트 전용이 아니라 **네이티브 멀티모달**이고, Hub의 태스크 태그도 `image-text-to-text`다.

### 2.6 토크나이저 — 호환성의 함정

Qwen4는 BPE 어휘를 담은 **tiktoken 기반 참조 구현**을 함께 배포하며, 토크나이저 인스턴스 생성 시 `trust_remote_code=True`가 필요하다. Jinja 챗 템플릿에 의존하는 생태계를 위해 `tokenizer-compat/`에 호환 템플릿을 두지만, 모델 카드는 분명히 경고한다 — **같은 텍스트를 만들어도 토큰 ID는 달라질 수 있다.** 참조 구현이 제어 토큰과 일반 토큰을 ID 수준에서 구분하기 때문이다. [\[1\]](#ref1){:.cite}

평가 재현이나 파인튜닝에서 미묘한 차이가 생기는 지점이므로, 공식 구현을 쓰라는 권고를 가볍게 넘기지 않는 편이 좋다.

### 2.7 추론 강도(reasoning effort) 제어

`reasoning_effort`는 네 단계다 — `xhigh`(품질 최우선), `high`(기본값), `low`(최소 사고), `off`(사고 비활성). 기존 `enable_thinking=False`는 `reasoning_effort="off"`와 같다. 모델이 스스로 "간단하다"고 판단하면 `off`가 아니어도 사고 없이 바로 답할 수 있다. [\[1\]](#ref1){:.cite}

모델 카드는 역직관적인 주의를 덧붙인다. **다중 턴 에이전트 작업에서 추론 강도를 낮추는 것이 총 소요 시간을 줄이지 않을 수 있다.** 턴당 응답은 빨라지지만 분석이 부족해 실패와 재시도가 늘어 총 지연과 토큰 소비가 오히려 커질 수 있기 때문이다. [\[1\]](#ref1){:.cite}

---

## 3. 왜 이렇게 만들었나 — 선행 테크리포트가 말하는 설계 원칙 {#sec3}

Qwen4 아키텍처는 하늘에서 떨어지지 않았다. 2026년 8월 공개된 테크리포트 *On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability*가 같은 구조를 **Qwen3.8-Flash-Next**(125B 파라미터, 토큰당 6B 활성, 추가 51B n-gram 테이블)에서 먼저 검증했다. [\[4\]](#ref4){:.cite} 모델 카드가 Qwen4 공식 인용으로 이 테크리포트를 제시하는 이유다. [\[1\]](#ref1){:.cite}

리포트가 보고하는 결과는 이렇다. 14개 사전학습 벤치마크에서 Qwen3.8-Flash-Next는 **397B-A17B 선행 모델을 8개에서 앞서고 나머지는 최대 2.6점 차로 뒤지면서**, 활성 파라미터 1/3, 학습 토큰 1/3, 학습 FLOPs 약 1/9을 썼다. [\[4\]](#ref4){:.cite}

### 3.1 세 축으로 평가한다

리포트의 방법론적 주장이 구조 자체보다 흥미롭다. 모든 후보 변경을 **세 축**에서 동시에 평가했다는 것이다. [\[4\]](#ref4){:.cite}

| 축 | 묻는 질문 |
| :--- | :--- |
| 품질 | loss와 다운스트림 벤치마크가 함께 좋아지는가 |
| 비용 | 학습·프리필·디코드 각각에서 얼마나 비싸지는가 |
| 안정성 | 최적 하이퍼파라미터가 어떻게 이동하고, 학습이 깨지지 않는가 |

### 3.2 loss와 다운스트림 정확도는 따로 움직인다

리포트가 명시하는 관측 하나가 특히 값지다. **n-gram 어휘를 키우면 loss는 단조롭게 내려가지만 다운스트림 정확도는 포화한다.** [\[4\]](#ref4){:.cite} loss 곡선만 보고 테이블을 더 키우면 디스크와 대역폭만 쓰고 실제 능력은 늘지 않는다는 뜻이다. Qwen4-35B-A3B의 n-gram 기준 어휘가 1,000만에서 멈춘 것은 이 포화점과 무관하지 않을 것이다.

### 3.3 QSA는 나중에 갈아 끼운다

또 하나의 실무적 디테일. 리포트에 따르면 토큰 혼합은 **GDN + 전역(full) 어텐션 하이브리드로 학습**하고, **연속 사전학습(continued pretraining) 단계에서 그 전역 어텐션 층을 QSA로 교체**한다. [\[4\]](#ref4){:.cite} 희소 어텐션을 처음부터 학습하는 대신 전역 어텐션으로 능력을 확보한 뒤 조회 경로만 희소화하는 순서다. `config.json`의 층 타입이 여전히 `full_attention`으로 표기되는 것도 이 계보의 흔적으로 읽힌다.

### 3.4 Muon 옵티마이저와 안정성

리포트는 이 아키텍처와 Muon 옵티마이저가 함께 **최적 학습률과 배치 크기를 위로 밀어 올리고, 배치 크기 워밍업을 불필요하게 만들며, 스트레스 테스트에서 안정성을 크게 개선**했다고 보고한다. [\[4\]](#ref4){:.cite} 아키텍처 변경이 하이퍼파라미터 지형을 바꾼다는 관점은, 새 구조를 자기 학습 파이프라인에 이식하려는 쪽에 직접적인 경고다. 기존 레시피를 그대로 쓰면 최적점에서 벗어난 채 비교하게 된다.

<div class="callout callout-warn" markdown="1">
**소싱 주의.** 테크리포트 본문은 Markdown으로 제공되지 않아 초록과 메타데이터만 확인했다. 3.1~3.4의 서술은 **초록에 명시된 범위**이며, 구체적 절제(ablation) 수치와 그래프는 원문 PDF를 확인해야 한다. 또한 이 리포트는 Qwen3.8-Flash-Next를 대상으로 하므로, Qwen4-35B-A3B에 그대로 전이된다는 보장은 제조사 서술 외에 없다.
</div>

---

## 4. 벤치마크 — 무엇을 얻고 무엇을 잃었나 {#sec4}

모델 카드는 12개 과제에서 네 모델을 비교한 차트를 싣는다. 아래 표는 그 차트에서 읽은 값이다. [\[1\]](#ref1){:.cite} 비교군은 **Qwen3.8-Flash-Next**(125B-A6B, 같은 아키텍처의 선행 대형 모델), **Qwen3.8-27B**(종전 주력 덴스 모델), **Inkling2 Mini**(Thinking Machines의 26B MoE)다.

| 벤치마크 | 분야 | **Qwen4-35B-A3B** | Qwen3.8-Flash-Next | Qwen3.8-27B | Inkling2 Mini |
| :--- | :--- | ---: | ---: | ---: | ---: |
| DeepSWE v1.1 | 소프트웨어 엔지니어링 | **61.8** | 58.7 | 42.2 | 48.2 |
| Terminal Bench 4.1 | 터미널 에이전트 | 21.2 | **24.2** | 5.6 | 5.6 |
| FrontierCode-AA 2.0 | 소프트웨어 엔지니어링 | 16.1 | **27.1** | 14.9 | 15.1 |
| NL2Repo | 리포지터리 개발 | **51.7** | 48.1 | 42.3 | 41.8 |
| Work360 | 전문 직무 | 42.9 | **43.7** | 37.1 | 30.4 |
| APEX Agents v1.1 | 전문 에이전트 과제 | 59.0 | **61.0** | 47.5 | 50.9 |
| AA-Briefcase v1.1 (Elo) | 전문 직무 | 1486 | **1567** | 1391 | 1263 |
| AutomationBench-AA | 작업 자동화 | **57.9** | 55.9 | 48.2 | 41.8 |
| HealthBench Professional | 헬스케어 추론 | **47.4** | 34.8 | 29.8 | 45.7 |
| GPQA | 대학원급 추론 | 86.9 | **91.7** | 89.2 | 86.9 |
| Chartography | 차트 이해 | **27.8** | 24.6 | **27.8** | 22.1 |
| VideoIndex | 비디오 이해 | **52.9** | 51.4 | 51.9 | 44.0 |

### 4.1 정직하게 읽기

마케팅 문구는 "자기 체급을 훨씬 뛰어넘는다"이고 [\[2\]](#ref2){:.cite}, 숫자는 그보다 미묘하다.

**Qwen3.8-Flash-Next(125B-A6B) 대비: 6승 6패.** 백본 파라미터 3.6배, 활성 파라미터 2배 차이를 생각하면 좋은 성적이지만, "더 작은데 더 좋다"는 요약은 사실이 아니다. 이기는 쪽은 DeepSWE(+3.1), NL2Repo(+3.6), AutomationBench(+2.0), HealthBench Professional(**+12.6**), Chartography(+3.2), VideoIndex(+1.5)다. 지는 쪽은 Terminal Bench(−3.0), FrontierCode(**−11.0**), Work360(−0.8), APEX Agents(−2.0), AA-Briefcase(−81 Elo), GPQA(−4.8)다.

**Qwen3.8-27B(덴스) 대비: 압도적이되 예외가 둘.** 터미널 에이전트에서 5.6 → 21.2, DeepSWE에서 42.2 → 61.8처럼 에이전트·코딩 계열은 체급이 다르다. 그러나 **GPQA는 89.2에서 86.9로 내려갔고**, Chartography는 27.8로 동률이다.

<div class="callout callout-warn" markdown="1">
**GPQA 86.9는 비교군 네 모델 중 최저다.** Inkling2 Mini와 동률이고 나머지 둘보다 낮다. 대학원급 과학 지식 추론은 정확히 "희소한 사실 회상"이 필요한 과제이고, 전역 어텐션을 2,048 토큰 예산의 희소 어텐션으로 바꾸고 조밀한 파라미터를 n-gram 조회로 대체한 구조가 가장 불리할 법한 지점이다. 제조사는 이 퇴보를 따로 설명하지 않는다. 인과를 단정할 근거는 없지만, **지식 집약 QA가 주 용도라면 이 모델을 기본값으로 삼기 전에 자체 측정이 필요하다.**
</div>

반대로 **HealthBench Professional에서 34.8 → 47.4(+12.6)**는 비교군 전체에서 가장 큰 폭의 개선이다. 모델 카드가 강조하는 "지식 노동 워크플로를 파고들었다"는 포스트트레이닝 서술과 방향이 일치한다. [\[1\]](#ref1){:.cite}

### 4.2 수치의 출처가 섞여 있다

모델 카드 각주에 따르면 **Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA는 Artificial Analysis에서, APEX Agents v1.1은 Mercor 리더보드에서 인용**한 값이다. **Work360은 Qwen 자체 내부 벤치마크**이며, Chartography 점수는 `min_pixels`를 4096×32×32로 두고 측정했다. [\[1\]](#ref1){:.cite}

즉 열두 개가 같은 조건에서 나온 동질적 수치가 아니다. 제3자 리더보드 인용분(5개)은 상대적으로 검증 가능하고, 내부 벤치마크(Work360)는 그렇지 않으며, 나머지는 측정 설정이 명시되지 않았다.

<div class="callout callout-warn" markdown="1">
**출처 주의 둘.** (1) 위 표의 수치는 모델 카드에 **이미지로만** 실린 차트에서 읽은 것이다. 텍스트 표가 없어 수치를 복사할 수 없었고, Hugging Face 공식 블로그 역시 본문에 숫자를 싣지 않는다. [\[2\]](#ref2){:.cite} (2) Unsloth가 미러링한 모델 카드 사본에는 같은 자리에 "벤치마크 결과를 정리 중이며 추후 갱신 예정"이라고만 적혀 있다. [\[6\]](#ref6){:.cite} 공개 직후 카드가 갱신된 흔적으로 보이며, 수치가 다시 바뀔 수 있다.
</div>

---

## 5. 메모리 회계의 전복 — 로컬 실행 {#sec5}

이 모델이 트렌딩 1위를 차지한 실질적 이유는 벤치마크가 아니라 여기에 있다. 공개 5일 만에 Unsloth GGUF 하나가 다운로드 1,700만 회를 넘겼다.

### 5.1 공식 GGUF 빌드

ggml-org가 배포하는 GGUF의 실제 파일 크기는 다음과 같다(샤드 합산, 직접 계산). [\[7\]](#ref7){:.cite}

| 빌드 | 총 크기 | 비고 |
| :--- | ---: | :--- |
| Q2_K | 27.9 GB | |
| Q4_K / Q4_K_M | 32.9 GB | |
| Q8_0 | 49.0 GB | |
| `mmproj` (비전 인코더) | 0.61 GB | 이미지·비디오 입력 시 추가 |
| `mtp` 드래프터 | 1.09 / 2.01 / 3.76 GB | Q4_0 / Q8_0 / BF16 |

llama.cpp는 공개 당일(day-0)부터 지원했다. 실행은 `llama serve -hf ggml-org/Qwen4-35B-A3B-GGUF:Q6_K` 형태이고, MTP는 `--spec-type draft-mtp --spec-draft-n-max 3`으로 켠다. [\[2\]](#ref2){:.cite} 다만 공식 블로그가 예시로 든 태그(`Q4_K_M`·`Q6_K`·`Q8_0`)와 2026-12-09 시점의 실제 파일 목록(`Q2_K`·`Q4_K`·`Q4_K_M`·`Q8_0`)은 일치하지 않는다. 태그는 받기 전에 리포지터리에서 확인하는 편이 안전하다. [\[7\]](#ref7){:.cite}

### 5.2 비균일 양자화 — GSQ-RCO가 보여 주는 한계선

오스트리아 IST의 DASLab이 내놓은 GSQ-RCO 빌드가 이 구조의 메모리 특성을 가장 선명하게 드러낸다. 모든 텐서에 같은 양자화 타입을 적용하는 균일 양자화 대신, **텐서별 민감도에 따라 총 크기 예산 안에서 정밀도를 배분**하는 경사 기반 탐색을 쓴다. GSQ는 주어진 타입에서 정확한 저비트 스칼라 양자화를 제공하고([arXiv:2604.18556](https://arxiv.org/abs/2604.18556)), RCO는 크기 예산 제약을 로짓 공간의 리만 다양체로 재정식화해 타입을 배정한다([arXiv:2605.00649](https://arxiv.org/abs/2605.00649)). 결과물은 표준 GGUF다. [\[5\]](#ref5){:.cite}

| 빌드 | 평균 비트폭 | **GPU 점유** | 임베딩 | 파일 크기 |
| :--- | ---: | ---: | ---: | ---: |
| IQ2_S | 2.75 | **11.88 GB** | 1.02 GB | 13.39 GB |
| Q2_K_XL | 3.00 | 12.96 GB | 1.02 GB | 14.46 GB |
| IQ3_XXS | 3.25 | 14.03 GB | 1.02 GB | 15.54 GB |
| IQ3_S | 3.50 | 15.11 GB | 1.02 GB | 16.61 GB |
| n-gram 테이블 (BF16) | — | **없음** | — | 40.96 GB |
| n-gram 테이블 (Q8_0) | — | **없음** | — | 21.76 GB |

읽는 법이 중요하다. **"GPU 점유"는 `-ngl 99`로 전부 올렸을 때 llama.cpp가 VRAM에 두는 양**이다. 40.96 GB짜리 n-gram 테이블은 거기 포함되지 않는다 — SSD에서 읽히고, 토큰 임베딩은 시스템 메모리에 머문다. [\[5\]](#ref5){:.cite}

<div class="callout callout-key" markdown="1">
**이것이 메모리 회계의 전복이다.** 디스크에서는 54 GB(13.39 + 40.96)를 차지하는 57B 파라미터 모델이, VRAM에서는 **11.88 GB**만 쓴다. 전통적 회계에서는 "모델 크기 ≈ 필요한 VRAM"이었지만, 여기서는 **활성 경로만 VRAM에, 조회 테이블은 스토리지에** 둔다. 저장 공간과 디스크 대역폭이 VRAM을 대체하는 거래다.
</div>

한 가지 솔직한 관측도 README에 적혀 있다. IQ3_XXS는 **IQ3_S와 품질이 노이즈 범위 안에서 같으면서 1.1 GB 더 작다.** 비균일 배분이 균일 배분의 비효율을 얼마나 걷어내는지 보여 주는 예다. 또한 라우팅 전문가가 34.53B 중 32.2B를 차지하므로 탐색의 자유도는 거의 전부 전문가 텐서에 쓰이며, GGUF가 전문가별 타입을 표현할 수 없어 **층 단위로**(gate·up 묶음과 down 분리) 배정된다. [\[5\]](#ref5){:.cite}

### 5.3 Engram 오프로딩과 "n-gram 교체"

Unsloth는 같은 메커니즘을 **Engram**이라 부르며, SSD 오프로딩을 자동화해 **18 GB RAM에서 3비트 GGUF 실행**이 가능하다고 안내한다. 더 흥미로운 것은 **n-gram 테이블을 바꿔 끼울 수 있다(swap)**는 언급이다. [\[6\]](#ref6){:.cite} 백본과 분리된 조회 테이블이라는 성질이 그대로 운영상의 자유도가 된 셈이다 — 다만 교체가 품질에 어떤 영향을 주는지에 대한 공개된 측정은 확인되지 않았다.

### 5.4 Strata — 품질 손실을 수치로 공개한 사례

서드파티 런타임 Strata는 세 가지 패키지를 배포하면서, **원본 BF16 모델과 다음 토큰이 얼마나 일치하는지**를 직접 측정해 공개했다. 36개 프롬프트 × 160토큰, 총 5,760토큰 기준이다. [\[8\]](#ref8){:.cite}

| 패키지 | 다운로드 | 다음 토큰 일치 | KL 드리프트 | "확실한 단어"를 바꾸는 비율 |
| :--- | ---: | ---: | ---: | ---: |
| Ultra | 28.08 GB | 97.6% | 0.0134 | 0.04% |
| Balanced | 22.64 GB | 96.8% | 0.0266 | 0.13% |
| Compact | 11.49 GB | 89.3% | 0.2131 | 3.69% |

여기서도 조회 테이블은 별도다 — 모든 패키지가 11.52 GB(Q4) 또는 21.76 GB(Q8_0)짜리 테이블 파일을 추가로 요구하며, 그것은 **그래픽 메모리를 쓰지 않는다**. 최소 요구 사양으로 **VRAM 6 GB 그래픽카드 또는 16 GB 맥**을 제시한다. [\[8\]](#ref8){:.cite}

Compact의 89.3%는 눈여겨볼 값이다. 원본이 90% 이상 확신하는 토큰조차 **3.69%는 다르게 쓴다.** 작은 빌드를 "거의 같다"고 생각하면 안 된다는 뜻이다. 다만 이 수치는 벤더 자체 측정이고 36개 프롬프트라는 작은 표본이므로, 방향성 참고로만 쓰는 편이 옳다.

### 5.5 Apple Silicon

MLX 경로는 oMLX와 mlx-lm 둘 다 있다. oMLX는 **QSA와 게이트 잔차를 위한 전용 Metal 커널**을 쓰고, 이미지 입력·MTP·**PLE의 SSD 오프로딩**을 지원한다. [\[2\]](#ref2){:.cite} llama.cpp에서 MTP 투기적 디코딩을 켜면 **Apple Silicon M5 + Q4 양자화 기준 생성 속도가 22% 빨라졌다**고 보고된다(드래프트 토큰 3개). [\[2\]](#ref2){:.cite}

---

## 6. 서빙 — 처리량과 생태계 현황 {#sec6}

### 6.1 측정된 처리량

Hugging Face 블로그가 보고하는 수치는 **NVIDIA H200 141GB 한 장, BF16 체크포인트, MTP 드래프트 토큰 2개, 툴 호출·추론 활성화** 조건이다. [\[2\]](#ref2){:.cite}

| 엔진 | 단일 요청 | TTFT | 64 동시 요청 총 출력 |
| :--- | ---: | ---: | ---: |
| vLLM | 약 330 tok/s | 약 90 ms | 약 2,660 tok/s |
| SGLang | 약 260 tok/s | 약 80 ms | 약 2,180 tok/s |

설정에서 읽히는 것이 더 많다. vLLM은 `--kv-cache-dtype nvfp4`와 `--attention-config.indexer_kv_dtype fp8`을, SGLang은 `--qsa-indexer-dtype fp8_e4m3`과 `--mamba-ssm-dtype bfloat16`을 쓴다. [\[2\]](#ref2){:.cite} **인덱서 KV와 본 KV 캐시가 서로 다른 정밀도로 관리된다**는 점이 QSA 구조의 운영상 귀결이다. 두 엔진 모두 `--tool-call-parser qwen4`, `--reasoning-parser qwen4`라는 전용 파서를 요구한다.

<div class="callout callout-warn" markdown="1">
**새 아키텍처의 비용.** SageMaker 배포 가이드는 **LMCache를 비활성화**한다 — Qwen4-35B-A3B의 하이브리드 어텐션 층을 지원하지 않기 때문이다. [\[2\]](#ref2){:.cite} 하이브리드·희소 어텐션은 KV 캐시를 전제로 만들어진 기존 최적화 계층(프리픽스 캐싱, 캐시 오프로딩, 일부 배치 전략)과 충돌할 수 있다. 벤치마크 숫자가 좋아도 **자기 스택의 어느 조각이 떨어져 나가는지**를 먼저 확인해야 한다.
</div>

### 6.2 접근성 — 아직 좁다

Hub가 표시하는 라이브 추론 프로바이더는 **featherless-ai와 primeintellect 둘뿐**이다. 비교하면 같은 시점 DeepSeek-V4.1-Flash는 13곳(baseten, cohere, deepinfra, fireworks, together, nebius, mistral 등)에서 서빙된다. [\[11\]](#ref11){:.cite} 공식 관리형 API는 Qwen Cloud가 `qwen4-35b-a3b`라는 이름으로 제공한다. [\[1\]](#ref1){:.cite}

즉 **지금 Qwen4-35B-A3B는 "API로 붙이기 쉬운 모델"이 아니라 "직접 돌리기 좋은 모델"이다.** 라이선스가 Apache-2.0이라는 점이 그 선택을 뒷받침한다.

### 6.3 생태계 속도

공개 5일 만에 Hub에 쌓인 파생물의 면면이 이 모델의 실제 사용처를 보여 준다. [\[11\]](#ref11){:.cite}

```mermaid
flowchart TB
  B["Qwen/Qwen4-35B-A3B<br/>BF16 · Apache-2.0"]
  B --> F["Qwen/Qwen4-35B-A3B-FP8<br/>공식 FP8"]
  B --> G1["unsloth GGUF<br/>1,700만 다운로드"]
  B --> G2["ggml-org GGUF<br/>llama.cpp 공식"]
  B --> G3["ISTA-DASLab GSQ-RCO<br/>비균일 2.75~3.5bit"]
  B --> G4["strata-engine Strata<br/>런타임 전용 포맷"]
  B --> G5["lmstudio-community<br/>GGUF · MLX 4bit"]
  B --> U["Uncensored / abliterated<br/>다수 (AtomicChat, orcarouter 등)"]
  classDef b fill:#fff4e6,stroke:#d9822b,stroke-width:1.5px,color:#7a3e00;
  classDef o fill:#eef4fb,stroke:#4a7fb5,color:#1F4E79;
  classDef w fill:#fdecec,stroke:#c75050,color:#7a1e1e;
  class B b; class F,G1,G2,G3,G4,G5 o; class U w;
```

주목할 만한 패턴이 둘이다. 첫째, **양자화 연구실이 공개 직후 들어왔다**(IST DASLab의 GSQ-RCO는 12월 8일에도 갱신됐다). 둘째, **검열 해제·abliterated 파생이 트렌딩 상위에 다수 올라 있다** — 커뮤니티 수요의 상당 부분이 로컬·무제한 사용이라는 신호다.

---

## 7. 한계와 주의점 {#sec7}

| 항목 | 내용 |
| :--- | :--- |
| **GPQA 퇴보** | 86.9로 비교군 최저. 지식 집약 QA가 주 용도라면 자체 측정 필수 (§4.1) |
| **FrontierCode 격차** | 16.1 vs Flash-Next 27.1 — 난도 높은 코드 과제에서 체급 차이가 그대로 드러남 |
| **벤치마크 출처 혼재** | 12개 중 5개는 제3자 리더보드 인용, 1개는 내부 벤치마크, 수치는 이미지로만 제공 (§4.2) |
| **스토리지 요구** | VRAM은 12 GB로 줄지만 디스크는 n-gram 테이블만 21.8~41.0 GB 추가. 랜덤 읽기가 느린 저장장치에서는 손해 |
| **최적화 계층 충돌** | LMCache 미지원 등, KV 캐시를 전제한 기존 최적화와 부딪힘 (§6.1) |
| **토크나이저 이중화** | Jinja 호환 템플릿은 같은 텍스트에 다른 토큰 ID를 낼 수 있음 (§2.6) |
| **프로바이더 희소** | 라이브 추론 프로바이더 2곳. 관리형 API 의존 설계에는 아직 이름 |
| **파라미터 수치 불일치** | 활성 파라미터 3B(모델 카드) vs 3.8B(HF 블로그), 총 57B vs 56B (§1.1) |
| **MTP 모듈 변경 이력** | 2026-12-07에 MTP만 교체됨. 그 이전에 받은 GGUF라면 재다운로드 검토 |
| **테크리포트 미검증** | 설계 근거는 Qwen3.8-Flash-Next 대상 리포트의 초록 범위에서만 확인 (§3) |

---

## 8. 무엇을 고를 것인가 {#sec8}

```mermaid
flowchart TB
  Q1{"VRAM 예산은?"}
  Q1 -->|"6~12 GB"| A1["GSQ-RCO IQ2_S / IQ3_XXS<br/>또는 Strata Compact<br/>+ n-gram Q8_0 (21.8 GB)"]
  Q1 -->|"24~32 GB"| A2["Q4_K_M GGUF 또는<br/>Strata Balanced·Ultra<br/>+ n-gram BF16 (41.0 GB)"]
  Q1 -->|"H100/H200급"| Q2{"무엇이 중요한가"}
  Q2 -->|"처리량"| A3["vLLM + FP8 체크포인트<br/>MTP 2토큰 · NVFP4 KV"]
  Q2 -->|"지식 QA 정확도"| A4["⚠ GPQA 86.9 확인 후<br/>DeepSeek-V4.1-Flash 등과 비교"]
  Q1 -->|"GPU 없음 / API"| A5["Qwen Cloud 또는<br/>featherless-ai · primeintellect"]
  classDef n fill:#eef4fb,stroke:#4a7fb5,color:#1F4E79;
  classDef w fill:#fdecec,stroke:#c75050,color:#7a1e1e;
  classDef g fill:#f3f8ee,stroke:#6a9a4a,color:#2f4a1e;
  class Q1,Q2 n; class A1,A2,A3,A5 g; class A4 w;
```

정리하면 이렇다.

- **로컬에서 에이전트·코딩 워크로드를 돌릴 거라면** 현재 공개 모델 중 가장 유리한 선택지다. DeepSWE 61.8, NL2Repo 51.7은 27B 덴스 모델과 체급이 다르고, VRAM 12 GB로 들어간다.
- **지식 집약 QA가 주 용도라면** 기본값으로 삼지 말 것. GPQA에서 구형 Qwen3.8-27B에 밀린다.
- **관리형 API를 쓸 거라면** 아직 이르다. 프로바이더 두 곳이고, MIT 라이선스에 13개 프로바이더를 가진 DeepSeek-V4.1-Flash 쪽이 운영상 편하다.
- **아키텍처를 이식하려는 연구·엔지니어링 입장이라면** 테크리포트의 세 축 평가와 "loss ≠ 다운스트림" 관측이 모델 자체보다 값지다. 특히 n-gram 테이블 확대의 포화 지점과 Muon 하에서의 하이퍼파라미터 이동은 그대로 재현해 볼 가치가 있다.

<div class="callout callout-key" markdown="1">
**한 문장으로.** Qwen4-35B-A3B는 "더 똑똑한 모델"이라기보다 **"파라미터를 어디에 둘 것인가를 다시 설계한 모델"**이며, 그 설계가 로컬 실행의 경제학을 바꾼 대신 일부 지식 집약 과제에서 대가를 치렀다.
</div>

---

## 9. 참고문헌 {#sec9}

**1차 — 모델 및 공식 문서**

<span id="ref1"></span>**[1]** Qwen4-35B-A3B 모델 카드 (사양·벤치마크 차트·Best Practices·인용) — Qwen Team, Alibaba Group · [https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)

<span id="ref2"></span>**[2]** Welcome Qwen 4: Cutting-edge intelligence on-device — Hugging Face 블로그 (2026-12-04) · [https://huggingface.co/blog/qwen4](https://huggingface.co/blog/qwen4)

<span id="ref3"></span>**[3]** Qwen4-35B-A3B `config.json` (층 타입·인덱서 예산·PLE 필드) · [https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/config.json)

**아키텍처 근거**

<span id="ref4"></span>**[4]** On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability — Qiu et al., arXiv:2608.30320 (2026-08-31) · [https://arxiv.org/abs/2608.30320](https://arxiv.org/abs/2608.30320)

<span id="ref9"></span>**[9]** Gated Delta Networks: Improving Mamba2 with Delta Rule — arXiv:2412.06464 · [https://arxiv.org/abs/2412.06464](https://arxiv.org/abs/2412.06464)

<span id="ref10"></span>**[10]** A Systematic Analysis of Hybrid Linear Attention — arXiv:2507.06457 · [https://arxiv.org/abs/2507.06457](https://arxiv.org/abs/2507.06457)

**양자화 및 로컬 실행**

<span id="ref5"></span>**[5]** Qwen4-35B-A3B · GSQ-RCO GGUFs (비균일 양자화, GPU 점유·n-gram 테이블 크기) — IST-DASLab · [https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) (관련 논문: GSQ [arXiv:2604.18556](https://arxiv.org/abs/2604.18556), RCO [arXiv:2605.00649](https://arxiv.org/abs/2605.00649))

<span id="ref6"></span>**[6]** unsloth/Qwen4-35B-A3B-GGUF 모델 카드 (Engram SSD 오프로딩, 18 GB RAM 실행) — Unsloth · [https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)

<span id="ref7"></span>**[7]** ggml-org/Qwen4-35B-A3B-GGUF 파일 목록 (llama.cpp 공식 빌드) · [https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF)

<span id="ref8"></span>**[8]** strata-engine/Qwen4-35B-A3B-Strata (패키지별 다음 토큰 일치율·KL 드리프트) · [https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata](https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata)

**생태계 비교**

<span id="ref11"></span>**[11]** Hugging Face Hub 트렌딩·파생 모델·추론 프로바이더 조회 결과 (2026-12-09 기준) · [https://huggingface.co/models?sort=trending](https://huggingface.co/models?sort=trending)

> **소싱 노트**: 아키텍처 사양은 모델 카드와 `config.json`을 1차 근거로 삼았고, 둘이 일치하는 항목만 단정했다. 토큰당 KV 바이트(20 KB/80 KB), GDN 상태 크기(63 MB), BF16 체크포인트 총량(113.6 GB), GGUF 합산 크기는 **공개 메타데이터에서 필자가 직접 계산**한 값이며 제조사 발표가 아니다. 벤치마크 표는 모델 카드에 이미지로 실린 차트를 판독한 것으로, 텍스트 원본이 공개되면 재확인이 필요하다. §5.4의 품질 수치와 §6.1의 처리량 수치는 각각 Strata와 Hugging Face의 자체 측정이다. 모든 수치는 2026-12-09 기준이며, 이 모델은 공개 1주 차로 카드와 파생물의 변경이 잦다.

---

## 10. 학습 퀴즈 {#sec10}

**Q1.** `Qwen4-35B-A3B`라는 이름이 가리키지 않는 파라미터는 무엇이며 얼마나 되는가?

<details markdown="1"><summary>정답</summary>

**20B의 n-gram 임베딩 테이블과 2B의 MTP 드래프터로, 전체 약 57B 중 22B(39%)다.**

Hub의 표기는 56,823.3M이고, BF16 샤드 바이트를 합치면 113.6 GB로 56.8B × 2바이트와 일치한다. 핵심은 이 20B 테이블이 **가속기 메모리에 올라가지 않는다**는 점이다 — llama.cpp는 SSD에서 읽고, 토큰 임베딩은 시스템 메모리에 둔다. 그래서 양자화 빌드가 비트폭을 재는 대상은 34.53B뿐이다.
</details>

**Q2.** 40개 층 중 선형 어텐션과 희소 어텐션은 각각 몇 개이며, 그 배치가 KV 캐시에 미치는 영향은?

<details markdown="1"><summary>정답</summary>

**Gated DeltaNet 30개, Qwen Sparse Attention 10개이며, `(GDN ×3 → QSA ×1)`이 열 번 반복된다. KV 캐시는 전부 전역 어텐션일 때 대비 4배 줄어든다.**

토큰당 KV = 층수 × KV헤드 2 × 헤드차원 256 × (K+V) 2 × 2바이트. 10개 층이면 20 KB, 40개 층이면 80 KB다. 1M 컨텍스트에서 20 GB 대 80 GB의 차이이며, 여기에 KV를 NVFP4로, 인덱서 KV를 FP8로 두는 서빙 설정이 더해진다. 나머지 30개 층은 길이와 무관하게 약 63 MB 상수 상태만 쓴다.
</details>

**Q3.** Qwen Sparse Attention의 인덱서가 1M 토큰 문맥에서 실제로 어텐션하는 토큰 수는 몇 개이며, 어떻게 그 수에 도달하는가?

<details markdown="1"><summary>정답</summary>

**최대 2,048개다.** 인덱서가 토큰을 4개씩 묶어 키를 평균해 압축 블록을 만들고(1M → 25만 블록), 쿼리마다 그중 **최대 512개 블록**을 고른 뒤, 선택된 블록 **안의 개별 토큰**에 어텐션한다. 512 × 4 = 2,048이다. `config.json`의 `indexer_budget: 2048`, `indexer_compress_ratio: 4`가 이에 대응한다. 인덱서 자체는 쿼리 헤드 4개·공유 키 헤드 1개의 MQA로 본체보다 훨씬 가볍다.
</details>

**Q4.** n-gram 임베딩 테이블을 키울 때 loss와 다운스트림 정확도는 어떻게 움직이며, 그것이 왜 중요한가?

<details markdown="1"><summary>정답</summary>

**loss는 단조롭게 내려가지만 다운스트림 정확도는 포화한다.** 선행 테크리포트(arXiv:2608.30320)가 명시하는 관측이다.

중요한 이유는 흔한 실수를 정확히 짚기 때문이다. 사전학습 loss를 최적화 신호로 삼아 테이블을 계속 키우면 디스크와 읽기 대역폭만 소모하고 실제 능력은 늘지 않는다. 같은 리포트가 "loss·다운스트림·효율·안정성은 하나의 설계 문제"라고 주장하는 근거 중 하나이며, Qwen4의 기준 어휘가 1,000만에서 멈춘 배경으로도 읽힌다.
</details>

**Q5.** 벤치마크 12개에서 Qwen4-35B-A3B는 Qwen3.8-Flash-Next에 몇 승 몇 패이며, 가장 큰 승리와 가장 큰 패배는?

<details markdown="1"><summary>정답</summary>

**6승 6패.** 가장 큰 승리는 HealthBench Professional의 **47.4 대 34.8(+12.6)**이고, 가장 큰 패배는 FrontierCode-AA 2.0의 **16.1 대 27.1(−11.0)**이다.

Flash-Next는 백본 125B·활성 6B로 Qwen4-35B-A3B의 약 3.6배·2배다. 그 차이를 감안하면 좋은 성적이지만 "더 작은데 더 좋다"는 요약은 성립하지 않는다. 특히 AA-Briefcase Elo는 1486 대 1567로 81점 뒤진다.
</details>

**Q6.** GPQA 결과에서 주목해야 할 점은?

<details markdown="1"><summary>정답</summary>

**86.9로 비교군 네 모델 중 최저이며, 구형 Qwen3.8-27B(89.2)보다도 낮다.**

대학원급 과학 추론은 희소한 사실 회상이 필요한 과제이고, 전역 어텐션을 2,048 토큰 예산의 희소 어텐션으로 바꾸고 조밀한 파라미터를 n-gram 조회로 대체한 구조가 가장 불리할 법한 지점이다. 다만 제조사가 이 퇴보를 설명하지 않았으므로 인과는 추정일 뿐이다. 실무적 결론은 명확하다 — **지식 집약 QA가 주 용도라면 이 모델을 기본값으로 삼기 전에 자체 측정이 필요하다.**
</details>

**Q7.** GSQ-RCO IQ2_S 빌드는 파일이 13.39 GB인데 GPU 점유는 11.88 GB다. 그런데 "전체 모델을 돌리려면" 추가로 무엇이 필요한가?

<details markdown="1"><summary>정답</summary>

**n-gram 테이블 파일이 따로 필요하다 — BF16 40.96 GB 또는 Q8_0 21.76 GB다.** 모든 빌드가 이 파일을 공유하며, VRAM은 전혀 쓰지 않는다(SSD에서 읽힘).

즉 디스크 54 GB, VRAM 11.88 GB라는 비대칭이 생긴다. 이것이 Qwen4의 거래 조건이다 — **저장 공간과 디스크 랜덤 읽기 대역폭으로 VRAM을 산다.** 느린 저장장치에서는 이 거래가 불리해진다.
</details>

**Q8.** 기존 서빙 스택에 Qwen4를 올릴 때 먼저 확인해야 할 호환성 문제는?

<details markdown="1"><summary>정답</summary>

**KV 캐시를 전제로 만들어진 최적화 계층이 하이브리드 어텐션을 지원하지 않을 수 있다.** 공식 SageMaker 가이드는 "하이브리드 어텐션 층을 지원하지 않는다"는 이유로 **LMCache를 비활성화**한다.

더해서 vLLM·SGLang 모두 `--tool-call-parser qwen4`, `--reasoning-parser qwen4` 전용 파서를 요구하고, 인덱서 KV와 본 KV 캐시를 서로 다른 정밀도(FP8 / NVFP4)로 관리하는 플래그가 따로 있다. 벤치마크 처리량(H200 단일 요청 약 330 tok/s)이 좋아도, 프리픽스 캐싱이나 캐시 오프로딩에 의존하는 스택이라면 그 조각이 먼저 떨어져 나간다.
</details>

**Q9.** Jinja 호환 챗 템플릿을 쓸 때의 위험은?

<details markdown="1"><summary>정답</summary>

**같은 포맷의 텍스트를 만들어도 토큰 ID가 달라질 수 있다.** 공식 참조 구현(tiktoken 기반, `trust_remote_code=True` 필요)은 제어 토큰과 일반 토큰을 **ID 수준에서 구분**하는데, `tokenizer-compat/`의 Jinja 템플릿은 하위 호환만을 위한 것이기 때문이다.

평가 재현과 파인튜닝에서 조용한 차이를 만들 수 있는 지점이므로, 모델 카드의 "참조 구현 사용 권장"은 형식적 문구가 아니다.
</details>

**Q10.** 다중 턴 에이전트 작업에서 `reasoning_effort`를 `low`로 낮추면 항상 빨라지는가?

<details markdown="1"><summary>정답</summary>

**아니다.** 모델 카드가 명시적으로 경고하는 지점이다. 턴당 응답은 빨라지지만 분석이 부족해 실패와 재시도가 늘고, 그 결과 **총 지연과 토큰 소비가 오히려 커질 수 있다.**

네 단계는 `xhigh`(품질 최우선) / `high`(기본) / `low`(최소 사고) / `off`(비활성)이며, `enable_thinking=False`는 `off`와 같다. 또한 모델이 스스로 간단하다고 판단하면 `off`가 아니어도 사고 없이 답할 수 있다.
</details>

---

> 📌 수치와 기본값은 2026-12-09 기준이다. Qwen4-35B-A3B는 공개 1주 차 모델로 모델 카드·벤치마크 표기·파생 양자화가 빠르게 바뀌고 있으며, 특히 §4의 벤치마크 수치는 카드가 텍스트 표를 싣는 시점에 재확인할 필요가 있다.
