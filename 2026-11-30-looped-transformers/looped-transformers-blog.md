---
layout: default
title: "루프 트랜스포머 완전 정복: 무엇을 돌리고, 몇 번 돌리고, 게이트·KV 캐시는 어떻게 하며, 안에서는 실제로 무슨 일이 일어나나 (2018~2026)"
date: 2026-11-30
categories: [research, llm]
tags: [looped-transformer, recurrent-depth, universal-transformer, huginn, ouro, mixture-of-recursions, parcae, loopie, kv-cache, adaptive-computation, interpretability, latent-reasoning]
---

# 루프 트랜스포머 완전 정복

<div class="doc-hero" markdown="1">
**이 글이 답하려는 질문** — 루프(looped / recurrent-depth) 트랜스포머는 **같은 레이어 블록을 여러 번 다시 통과시켜** 파라미터를 늘리지 않고 깊이를 늘린다. 2025년 Huginn·Ouro 이후 2026년에만 수십 편이 쏟아졌다. 이 글은 그 갈래를 질문별로 정리한다 — **① 무엇을 루프하나 ② 몇 번 돌리고 언제 멈추나 ③ 게이트·주입을 둬도 되나 ④ KV 캐시는 어떻게 하나 ⑤ 효과적으로 학습·추론하는 법 ⑥ 반복하면 일반 트랜스포머와 무엇이 다른가 ⑦ 반복할 때 내부 표현은 실제로 어떻게 바뀌나.**

**3줄 요약**
1. **설계**: 지금의 주류는 **prelude(입력부) – 공유 코어 루프 – coda(출력부)** 샌드위치 + **매 반복 입력 재주입(re-read)** 이다. 통제 실험에서 이 Huginn식 설계가 전체 스택을 도는 Ouro식보다 10개 벤치마크 모두에서 앞섰고, 주입은 **대각 감쇠·스펙트럼 노름 제약·직교 투영** 같은 "게이트성" 장치로 안정화한다. 반복 횟수는 학습 때 **무작위 샘플링(또는 학습된 깊이 사전분포)**, 추론 때 고정 또는 **토큰별 라우터·종료 규칙**으로 정한다.
2. **비용**: 가중치는 공유돼도 **KV 캐시는 반복마다 따로** 쌓인다(Huginn은 토큰당 약 2.8MB). 대응은 마지막(또는 첫) 반복 KV 공유, 게이트가 있는 공유 캐시, 압축, 아키텍처 변경(인코더 루프) 등이고, **상태가 고정점에 가까울수록 공유가 공짜에 가깝다**. 다만 Ouro처럼 고정점에 안 닿는 모델은 공유하면 무너진다.
3. **내부**: 루프 모델의 은닉 상태는 대부분 **1~2번째 반복에서 결정**되고 이후는 거의 같다(Ouro 반복 2 이후 CKA 0.89~0.99). 각 레이어가 **자기 고정점**으로 수렴하며 블록이 **피드포워드 모델의 추론 단계를 반복마다 재현**한다. 예외는 Huginn으로, 16회 중 8~11회째에야 90%가 결정되는 **점진적 사고**를 보인다. "반복 1회 = 추론 1단계"는 성립하지 않는다.
</div>

<div class="toc" markdown="1">
<span class="toc-title">목차</span>
1. [정의와 계보 — Universal Transformer에서 Loopie까지](#sec1)
2. [무엇을 루프할까 — 레이어·블록·스택, 샌드위치, layer-loop](#sec2)
3. [상태 갱신·입력 주입·게이트 — 무엇을 섞어 넣나](#sec3)
4. [반복 횟수 — 학습 때와 추론 때, 언제 멈출까](#sec4)
5. [학습을 안정적으로 — 역전파 절단·심층 감독·분산 폭발](#sec5)
6. [KV 캐시 — 왜 커지고, 어떻게 줄이나](#sec6)
7. [루프를 빠르게 돌리는 법 — 희소 갱신·자기 추측 디코딩·대조 디코딩](#sec7)
8. [반복하면 무엇이 다른가 — 언제 이득이고 언제 손해인가](#sec8)
9. [반복 시 내부 표현은 실제로 어떻게 바뀌나](#sec9)
10. [설계 체크리스트](#sec10)
11. [참고문헌](#sec11)
12. [학습 퀴즈](#sec12)
</div>

---

## 1. 정의와 계보 — Universal Transformer에서 Loopie까지 {#sec1}

> "Looped Transformers repeatedly apply shared layers or blocks to evolving hidden representations, enabling deeper computation without a proportional increase in model size and, in some architectures, flexible inference depths." — Looped Transformers: When Does Recurrence Pay Off? [\[1\]](#ref1){:.cite}

L개의 물리 블록을 R번 반복하면 **유효 깊이는 L·R**인데 파라미터는 L개분이다. 같은 모델을 그대로 두고 **추론 때 R만 바꿔 계산량을 조절**할 수도 있다. [\[17\]](#ref17){:.cite} 대신 계산량(FLOPs)과 지연은 R배가 된다 — 이 거래가 언제 남는 장사인지가 이 분야의 핵심 질문이다.

| 연도 | 모델 | 루프 단위 | 핵심 기여 |
|---|---|---|---|
| 2018 | **Universal Transformer** | 단일 레이어 | 레이어 하나를 반복 + ACT(적응적 정지) [\[27\]](#ref27){:.cite} |
| 2020 | ALBERT | 레이어 전체 공유 | 어텐션/FFN/둘 다 공유 전략 비교 [\[1\]](#ref1){:.cite} |
| 2024 | Relaxed Recursive Transformers | 공유 블록 + **깊이별 LoRA** | 사전학습 모델을 재귀 모델로 변환, 깊이별 저랭크 보정 [\[7\]](#ref7){:.cite} |
| 2025 | Saunshi et al. (Google) | 12층 블록 ×2 등 | "루프는 추론(reasoning)에 강하고 퍼플렉서티엔 약하다"는 체계적 분석 [\[8\]](#ref8){:.cite} |
| 2025 | **Huginn** (Geiping et al.) | 2층 prelude + **4층 코어** + 2층 coda | 매 반복 입력 재주입, 무작위 반복 수로 학습, 3.5B [\[4\]](#ref4){:.cite} |
| 2025 | **Mixture-of-Recursions** (KAIST·Google) | 공유 스택 | **토큰별 라우터**가 재귀 깊이 결정 [\[6\]](#ref6){:.cite} |
| 2025 | **Ouro / LoopLM** | **전체 스택**(24·48층) ×4 | 학습된 **종료 게이트**, 모든 반복에 심층 감독 [\[5\]](#ref5){:.cite} |
| 2025 | Parallel Loop Transformer | — | 반복 간 병렬화 + 첫 반복 KV 공유 [\[11\]](#ref11){:.cite} |
| 2026 | **Parcae** | 샌드위치 | 동역학계로 재해석, **주입 파라미터 스펙트럼 노름 제약**으로 안정화, 스케일링 법칙 [\[9\]](#ref9){:.cite} |
| 2026 | LoopFormer | — | **예산 조건부** 탄력적 깊이(shortcut consistency) [\[10\]](#ref10){:.cite} |
| 2026 | **Loopie** (20B-A2B, 6B-A0.6B MoE) | **layer-loop** | "N배 계산이면 파라미터 N배가 낫다"는 통념을 동일 계산 비교에서 뒤집었다고 주장 [\[12\]](#ref12){:.cite} |

2026년 11월 Georgia Tech 등의 서베이 **"When Does Recurrence Pay Off?"** 가 이 흐름을 **아키텍처·학습·추론** 세 축으로 정리했다. [\[1\]](#ref1){:.cite} 이 글의 뼈대도 이를 따르되, 질문별로 2026년 개별 논문들의 실험을 붙인다. (토큰 없는 추론 전반은 이 블로그의 [Latent Reasoning 정리](../2026-05-08-latent-reasoning/latent-reasoning-blog)도 참고.)

---

## 2. 무엇을 루프할까 — 레이어·블록·스택, 샌드위치, layer-loop {#sec2}

### 2.1 반복 단위

서베이는 반복 단위를 **단일 레이어**(Universal Transformer, ALBERT, MobileLLM-LS, RingFormer)와 **다층 블록**(Huginn, MoR, Ouro, Parcae)으로 나눈다. [\[1\]](#ref1){:.cite} 같은 레이어를 같은 횟수 쓰더라도 **순서**가 다르면(A,B,A,B vs A,A,B,B) 다른 변환이 된다. 저수준 코어를 여러 번 돌리는 동안 고수준 코어를 한 번 돌리는 **계층적 루프**(HRM 계열)도 있다. [\[1\]](#ref1){:.cite}

### 2.2 전체 스택 vs 샌드위치 — 통제 실험의 결론

CMU·USC·IFM의 **"Towards Looped Models Done Right, Part I"** 은 Ouro와 Huginn이 동시에 다른 세 가지 설계 축을 **하나씩 떼어** 비교했다(730M 파라미터, 336B 토큰, 같은 논리 깊이 112층). [\[2\]](#ref2){:.cite}

| 설계 축 | Ouro식 | Huginn식 |
|---|---|---|
| 반복 범위(envelope) | prelude·coda 없음, **28블록 전체 스택** ×4 | **8층 prelude + 12블록 코어 ×8 + 8층 coda** |
| 초기 상태 | z₀ = 토큰 임베딩 | z₀ = **무작위**(ξ) |
| 입력 쓰기 | 없음(상태만 이어감) | **z ← α⊙z + δ⊙(W_in·e)** (prelude 출력 e를 매번 주입) |

```mermaid
flowchart LR
  subgraph A["(a) 전체 스택 루프 (Ouro)"]
    direction LR
    a0["임베딩"] --> a1["28블록"] -->|"×4"| a1 --> a2["출력"]
  end
  subgraph B["(b) 샌드위치 + 입력 주입 (Huginn)"]
    direction LR
    b0["임베딩"] --> bp["prelude"] --> be(("e"))
    be --> bw["주입 W: α⊙z + δ⊙W_in·e"] --> bc["코어"] -->|"×8, 매번 e 재주입"| bw
    bc --> bd["coda"] --> b2["출력"]
  end
```

> "The prelude–recurrent block–coda sandwich architecture consistently improves performance on context extraction and reasoning-intensive tasks. Input injection primarily enhances knowledge retrieval and context utilization, whereas random initialization and separate H/L recurrent states provide mixed or negative returns." — Towards Looped Models Done Right, Part I [\[2\]](#ref2){:.cite}

- 730M 규모에서 **완전한 Huginn 설계가 Ouro를 10개 벤치마크 모두에서 앞섰다.**
- 이 우위는 **MoE로도 전이**됐다(8B 전체/0.8B 활성, 펼치면 32B/3.2B, 500B 토큰). 전문가 라우팅도 더 균형적이었다.
- 같은 학습·추론 FLOPs에서 Huginn식 MoE는 112층 피드포워드 MoE보다 **상주(resident) 파라미터를 75% 적게** 쓰면서 DROP·GSM8K에서 앞서고 MATH500에서 동률. [\[2\]](#ref2){:.cite}

Oxford·Mila의 기계론적 분석도 같은 방향이다 — **prelude와 coda는 임베딩·출력 처리를 맡아** 코어가 "생각"에 집중하게 한다. [\[26\]](#ref26){:.cite}

### 2.3 Layer-loop vs model-loop (Loopie)

**Loopie**는 다른 축을 제안한다. 기존(Ouro·Huginn)은 스택(또는 코어) 전체를 한 바퀴 돈 뒤 다시 도는 **model-loop**다. Loopie는 **각 Attention/MoE 레이어를 그 자리에서 N번 반복한 뒤 다음 레이어로 넘기는 layer-loop**를 쓰고, MoE 백본에서 성능과 학습 효율이 더 좋았다고 보고한다. [\[12\]](#ref12){:.cite}

> "given an N-fold pre-training compute, increasing the parameter count by a factor of N usually outperforms looping N times. Loopie addresses this challenge." — Loopie Abstract [\[12\]](#ref12){:.cite}

### 2.4 이미 학습된 모델을 루프로 바꿀 때 — 어느 층을 돌리나

사전학습 LLM을 루프로 개조하는 것은 처음부터 학습하는 것보다 훨씬 싸지만, 지금까지는 SFT 대비 이득이 미미했다. NUS의 **LoopRes**는 백본을 **prelude 1/4 – 코어 1/2 – coda 1/4**로 나누고 **중간 절반만 루프**한다. 핵심은 코어의 각 레이어가 **이전 반복들의 출력에 직접 어텐션**(Attention Residuals)하게 하되, ① 반복 출력들이 서로 구별되도록 **학습 가능한 반복 인식 키(loop-aware key)** 를 주고, ② 최근 **W개 반복의 창(window)** 으로 제한해 각 반복이 직전 반복 위에 점진적으로 쌓이게 한 것이다. [\[14\]](#ref14){:.cite}

| 2× 계산, Qwen3-1.7B-Base, 7개 수학·코드 평균 | 평균 | SFT 대비 |
|---|---|---|
| SFT(루프 없음) | 43.2 | — |
| Ouro식 개조 | 42.9 | −0.8% |
| Hyperloop(시그모이드 게이트 하이퍼커넥션) | 48.8 | +12.9% |
| Huginn식 개조 | 49.0 | +13.5% |
| **LoopRes** | **55.8** | **+29.1%** |

이득은 6개 모델·3개 계열, 최대 30B까지 유지됐고, 1.7B→8B에서 SFT보다 계산 증가에 따라 **더 가파르게** 좋아졌다. [\[14\]](#ref14){:.cite} 여기서도 **Ouro식(전체 스택, 재주입 없음) 개조는 오히려 SFT보다 나빴다**는 점이 눈에 띈다.

---

## 3. 상태 갱신·입력 주입·게이트 — 무엇을 섞어 넣나 {#sec3}

"루프에 게이트를 둬도 되나?"라는 질문의 답은 **"두는 것이 사실상 표준이며, 어디에 두느냐가 다를 뿐"** 이다. 게이트가 쓰이는 곳은 크게 다섯 군데다.

### 3.1 carry vs re-read — 입력을 어디에 들고 다니나

Samsung AI Center의 해석 연구는 8개 루프 모델을 **carry 루프**(프롬프트가 루프 상태 안에서만 전달: Ouro, LoopUS)와 **re-read 루프**(매 반복 다시 공급: Parcae, Huginn, Rec-OLMo)로 나눴고, 이것이 모델 간 행동 차이의 핵심 축이었다. [\[24\]](#ref24){:.cite} carry 루프에서 상태를 망가뜨리면 곧 **프롬프트를 망가뜨리는 것**이지만, re-read 루프는 **노름의 50배 노이즈**를 넣어도 대체로 멀쩡했다. [\[24\]](#ref24){:.cite}

Part I은 주입의 득실을 정확히 짚는다 — 주입은 **프롬프트의 맥락·명세를 복원**하는 과제에서 가장 크게 돕지만, **정량 추론을 방해할 수도** 있다. 그래도 완전한 샌드위치 + prelude 주입 모델이 원시 토큰을 주입하는 전체 스택 Ouro를 10개 중 8개 벤치마크에서 이겼다. [\[2\]](#ref2){:.cite}

### 3.2 주입 게이트를 안정적으로 — 대각·스펙트럼·직교·회전

| 방법 | 주입·잔차 갱신식의 핵심 | 해결하려는 문제 |
|---|---|---|
| Huginn | z ← **α⊙z + δ⊙W_in·e** (원소별 계수) | 매 반복 입력 접근 [\[2\]](#ref2){:.cite} |
| **Parcae** | 루프를 잔차 스트림 위 **비선형 시변 동역학계**로 보고, 선형 근사에서 **주입 파라미터의 스펙트럼 노름이 크면 불안정**함을 보임 → **음의 대각 파라미터화를 이산화**해 노름을 제약 | 잔차 폭발, 손실 스파이크. 기존 대형 루프 모델 대비 검증 퍼플렉서티 최대 **6.3%↓** [\[9\]](#ref9){:.cite} |
| **직교 주입**(Part II) | 상태 중 **입력 방향 성분을 제거**하고 주입 | 기존 방식은 그 성분이 주입을 **증폭하거나 상쇄**. 100M~1.6B 전 규모에서 퍼플렉서티↓ [\[3\]](#ref3){:.cite} |
| **블록별 등각 주입**(Rotate the Loop) | 잔차를 좌표 정렬된 그룹으로 나눠 **그룹 내부에서 회전** → 그룹마다 고유한 시간 척도 | 한 반복에서 쓴 정보가 **이후 반복에서도 읽히도록**(상태 추적) [\[15\]](#ref15){:.cite} |
| **LOOM** | **잔차 업데이트 스케일링**으로 분산 증가 억제 + 매 반복 입력 임베딩 재주입 | 반복마다 은닉 분산이 커지는 "깊이의 저주" [\[13\]](#ref13){:.cite} |

> "Those extra steps help only if a write made on one recurrent step is still readable on later ones, and that depends on the linear map applied to the residual between recurrent steps." — Rotate the Loop, Abstract [\[15\]](#ref15){:.cite}

<div class="callout callout-key" markdown="1">
**공통 원리**: 반복 사이의 선형 사상(잔차 + 주입)이 **수축적이되 정보를 지우지는 않게** 만드는 것. 고유값이 1보다 크면 폭발하고(Parcae), 입력 방향으로 정렬되면 주입이 상쇄되며(직교 주입), 너무 빨리 감쇠하면 앞 반복의 기록을 못 읽는다(회전). "게이트"는 이 균형을 학습시키는 손잡이다.
</div>

### 3.3 반복 간 연결 게이트 — 이전 반복을 직접 보기

- **Hyperloop**: 병렬 잔차 스트림을 **시그모이드 게이트 하이퍼커넥션**으로 반복마다 합친다. [\[14\]](#ref14){:.cite}
- **LoopRes**: 이전 반복 출력들에 **어텐션**(반복 인식 키 + 창 W). [\[14\]](#ref14){:.cite}
- **LOOM의 Looping Residual**: 이전 반복 출력을 앞으로 실어 나른다. [\[13\]](#ref13){:.cite}

### 3.4 라우팅 게이트 — 토큰별 깊이·반복별 전문가

- **MoR**: 경량 라우터가 토큰마다 재귀 깊이를 정한다(토큰 선택 vs 전문가 선택 라우팅). 어텐션은 그 깊이에서 아직 활성인 토큰끼리만 계산. [\[6\]](#ref6){:.cite}
- **LOOM의 반복별 라우터**: 루프 MoE의 **전문가 선택 붕괴**(매 반복 같은 전문가만 골라 추가 반복이 계산 다양성을 못 더함)를 막으려 반복마다 다른 라우터를 둔다. [\[13\]](#ref13){:.cite}

### 3.5 종료 게이트 — 언제 멈출지

Ouro는 매 반복 "지금 멈출까"를 예측하는 **학습된 종료 게이트**를 갖는다. [\[5\]](#ref5){:.cite} 그런데 해석 연구에 따르면 Ouro의 종료 게이트는 **늦게 발동**하고, 사후 신뢰도·KL 판독이 학습된 게이트와 비슷하거나 더 낫다는 보고도 있다. [\[24\]](#ref24){:.cite} 그리고 서베이가 지적하듯 공개된 Ouro 구현은 임계값으로 **어느 로짓을 반환할지만 고르고 나머지 반복은 그대로 실행**한다 — **게이트가 계산을 줄여 주지 않는다**. [\[1\]](#ref1){:.cite}

### 3.6 캐시 게이트

**Parallel Loop Transformer**는 첫 반복 KV를 모든 반복이 공유하고 **게이트가 있는 슬라이딩 윈도 어텐션(G-SWA)** 으로 전역·국소 정보를 섞는다. [\[11\]](#ref11){:.cite} **MELT**는 최근 토큰 창에 대해 반복별 KV와 함께 **학습된 게이트로 갱신되는 공유 캐시**를 둔다. [\[1\]](#ref1){:.cite} (→ §6)

---

## 4. 반복 횟수 — 학습 때와 추론 때, 언제 멈출까 {#sec4}

### 4.1 학습 때 반복 수

| 방식 | 예 | 특징 |
|---|---|---|
| 고정 | Ouro(4회) | 단순. 하지만 **고정 깊이 학습은 KV 공유를 깨뜨린다**(Part II) [\[3\]](#ref3){:.cite} |
| 무작위 샘플링 | Huginn(평균 32의 무거운 꼬리 분포) | 다양한 깊이에 노출 → 추론 시 깊이 조절 가능. 하지만 목표 깊이에서의 감독이 **희석**된다 [\[3\]](#ref3){:.cite} [\[24\]](#ref24){:.cite} |
| **학습된 깊이 사전분포** | Part II | 예측 피드백으로 사전분포를 학습 + 엔트로피 항으로 넓게 유지. 1.6B에서 **KV 3배 작게** 쓰고도 고정 깊이 + 전체 캐시와 하류 평균 동률 [\[3\]](#ref3){:.cite} |
| 예산 조건부 | LoopFormer | 각 반복을 "현재 시간·스텝 크기"에 조건화, 길이가 다른 궤적을 **shortcut consistency**로 정렬 → 짧은 루프도 쓸 만하고 긴 루프는 더 다듬음 [\[10\]](#ref10){:.cite} |

서베이의 주의: 학습에서 본 깊이보다 **더 깊이** 돌렸을 때 좋아져야 진짜 "깊이 외삽"이다. 학습 중 샘플링 범위 안에서의 향상은 외삽이 아니다. [\[1\]](#ref1){:.cite}

### 4.2 추론 때 — 고정 깊이의 수확 체감

같은 Huginn 체크포인트를 8 / 16 / 32회 돌리면 HellaSwag 정규화 정확도가 **58.54 → 64.67 → 65.21%**, 생성 처리량(RTX 6000 Ada)은 **726 → 380 → 201 토큰/s**. 정확도 목표가 64%라면 16회가 최선이고, 32회는 +0.54%p를 위해 처리량을 거의 반으로 깎는다. [\[1\]](#ref1){:.cite}

### 4.3 적응적 깊이

- **시퀀스 단위**: GUT는 시퀀스 전체에 공통 정지점을 둔다. [\[1\]](#ref1){:.cite}
- **토큰 단위**: MoR의 토큰 선택(미리 깊이 배정) / 전문가 선택(매 단계 상위 k 토큰만 계속). 디코딩 때는 미래 토큰 점수를 모르니 전문가 선택 라우터가 "이 토큰이 선택될지"를 예측한다. [\[1\]](#ref1){:.cite} [\[6\]](#ref6){:.cite}
- **종료 규칙**: Huginn은 **연속 출력 분포의 변화량**(수렴) 기준, Ouro는 PALBERT의 **Q-exit**(누적 종료 확률이 임계값에 닿는 가장 이른 반복). [\[1\]](#ref1){:.cite}

<div class="callout callout-warn" markdown="1">
**정책 정확도 vs 오라클 정확도.** "평가한 깊이 중 하나라도 정답을 낸 비율(오라클)"과 "정지 정책이 고른 깊이의 정확도"를 구분하라. 둘의 차이가 크면 **더 나은 출력 선택**으로 얻을 것이 있고, 오라클 자체가 낮으면 **어느 깊이에도 정답이 없다**. 또 해석 연구에서 **다수결(여러 반복 출력 투표)은 한 번도 도움이 되지 않았고**, carry 루프의 최적 판독 깊이는 **학습 깊이 이하**였다. [\[1\]](#ref1){:.cite} [\[24\]](#ref24){:.cite}
</div>

---

## 5. 학습을 안정적으로 — 역전파 절단·심층 감독·분산 폭발 {#sec5}

### 5.1 어디를 감독하나

| 방식 | 예 | 득실 |
|---|---|---|
| 마지막 반복만 | Huginn | 중간 상태가 자유롭게 진화(점진적 사고). 조기 종료 판독은 약함 |
| **모든 반복에 심층 감독** | Ouro(학습된 종료 확률로 손실 가중 + 분포 정규화) | 어느 깊이에서도 예측 가능. 대신 매 반복이 "완성된 답"을 재구성하는 경향 |
| 손실 가중치 조정 | 2-루프 재귀 Gemma | 첫 출구 계수 0.01→0.05: 첫 출구 42.1→46.0%, 마지막 52.4→52.6%. **0.30**: 첫 출구 48.5%지만 마지막 52.2%로 하락 — **조기 예측 강화와 최종 품질의 트레이드오프** |
| 단계 정답 감독 | RELAY | 연속된 반복 상태가 대응하는 추론 단계를 예측 |
| **보상 기반** | RLTT | 완성 응답 보상으로 모든 반복의 예측을 최적화. Ouro-2.6B-Thinking의 MATH-500이 최종 반복 GRPO 71.6% → **86.0%**(2,048토큰 예산) |

[\[1\]](#ref1){:.cite}

### 5.2 역전파 깊이와 고정점

Huginn은 마지막 반복에만 손실을 걸고 **최근 최대 8회까지만 역전파**한다(절단 BPTT). [\[1\]](#ref1){:.cite} Part II는 이것이 왜 통하는지를 **고정점**으로 설명한다.

> "The closer recurrent states get to fixed points, the less the path to them matters." — Towards Looped Models Done Right, Part II [\[3\]](#ref3){:.cite}

고정점 근처에서는 경로를 건너뛸 수 있다 → ① 마지막 b 스텝만 역전파 ② 디코딩 때 **종단(terminal) KV만 보관** ③ prefill을 증류한 학생 모델이 **최대 1.79× 빠르게** ④ RL에서 저장한 롤아웃 상태로 그래디언트를 계산해 재생 궤적 역전파보다 **2× 빠르게**. [\[3\]](#ref3){:.cite}

### 5.3 가중치 공유의 그래디언트 누적, 분산 폭발

- 공유 파라미터에 모든 반복의 그래디언트가 쌓이고, 한 번의 업데이트가 모든 반복에 영향 → DeepLoop은 이를 고려한 파라미터화로 GPT-2 small(R=7)에서 검증 교차엔트로피 2.7700 → 2.7514. [\[1\]](#ref1){:.cite}
- **LOOM**: 루프 MoE가 2회를 넘기면 이득이 빠르게 줄고 오히려 나빠지는 이유를 **① 반복마다 잔차가 쌓여 은닉 분산이 커지는 "깊이의 저주" ② 전문가 선택 붕괴**로 진단. 잔차 스케일링 + 재주입 + 반복별 라우터 + Looping Residual로 **9~12회까지 안정적으로 확장**. 거의 같은 FLOPs에서 700M은 **5회**가 최적(퍼플렉서티 18.36→16.54, 제로샷 평균 38.84→39.53%), FLOP 매칭 없이 1.7B(60B 토큰)는 **9회**에서 정점(9.62→7.77, 42.4→47.7%). [\[13\]](#ref13){:.cite}

---

## 6. KV 캐시 — 왜 커지고, 어떻게 줄이나 {#sec6}

### 6.1 문제

> "Parameter sharing across depth does not imply memory sharing across depth" — Architectures and KV Replay for Depth-Recurrent LMs [\[17\]](#ref17){:.cite}

각 반복에서 토큰은 **같은 반복의** 이전 토큰 표현에 어텐션하므로, 반복마다 KV 평면(plane)이 따로 생긴다. 가중치를 공유해도 캐시는 R배다. Huginn-0125는 토큰당 **2,788KB**를 저장하는데, 한 평면만 남기면 169KB다. [\[19\]](#ref19){:.cite} 장문맥·대배치 서빙에서는 이것이 배치 크기의 상한을 정한다. [\[18\]](#ref18){:.cite}

### 6.2 전략 지도

| 전략 | 예 | 결과·주의 |
|---|---|---|
| **마지막 반복 KV 재사용**(디코딩) | Ouro(prefill은 반복별 유지) | 고정점 모델엔 거의 공짜. 하지만 Part II: 종단 KV 공유는 Huginn GSM8K엔 거의 영향 없지만 **Ouro는 4회에서 붕괴** [\[3\]](#ref3){:.cite} |
| **첫 반복 KV 공유** | MoR(재귀 KV 공유 변형), **PLT**(+G-SWA) | PLT: 루프 모델 정확도에 거의 추가 지연 없이 [\[11\]](#ref11){:.cite} |
| **게이트 공유 캐시** | MELT, **LSTM식 루프 트랜스포머** | Kirsch: 폭 1024에서 비결속 대조군보다 **파라미터 40.4%↓**, 영속 캐시 세트 **15→4**. 병렬 학습과 재귀 생성의 캐시 불일치를 **일관성 손실**(학습 마지막 10%)로 맞춰 연속 손실 페널티의 **81~89% 제거** [\[16\]](#ref16){:.cite} |
| 압축 후 재구성 | Looped Latent Attention | 압축 표현에서 반복별 KV 복원 [\[1\]](#ref1){:.cite} |
| **학습 때부터 공유 정책 적용** | Cache-compression training (Hochreiter 그룹) | 추론 때 쓸 KV 공유 정책 그대로 학습해 영속 KV 그룹 수를 줄임 [\[17\]](#ref17){:.cite} |
| **아키텍처 변경: 인코더 루프** | Looped CED | 희소 인코더층만 전역 KV를 만들고 **인코더를 루프** + 확률적 깊이 학습으로 고정점 평형 → 모든 반복이 마지막 반복 KV를 무손실 공유. 루프 트랜스포머 이득의 **86~93%** 를 전역 KV **1/6**로. DeepSeek-V4.1-Flash(552B)를 8회 루프해 4×GB200 한 노드에서: 반복별 KV면 128K 요청 하나도 못 올리지만 Looped CED는 토큰당 KV **36.8×↓**, 128K 요청 **38개**, 8K 프롬프트 처리량 **3.6×** [\[18\]](#ref18){:.cite} |

### 6.3 부정적 결과에서 배울 것

- **"최근성은 틀린 축이다"(RIPE)**: 최근 W개 위치만 모든 평면을 보관하고 나머지는 가장 깊은 평면을 공유하는 직관적 수리책은 **잘못된 축**이었다. 공유 비용은 **후반 반복 평면이 얼마나 수렴했는가(ripeness)** 와 **어느 위치가 공유하는가**로 정해지지, 최근성으로 정해지지 않는다. Raven-Llama는 깊은 평면이 bf16 반올림 바닥 안이라 창이 필요 없고, Ouro-1.4B는 GSM8K 24문항에서 전체 캐시·FlashLoop가 23개를 끝낼 때 RIPE는 **최대 2개**. 저자들은 **모델별 ripeness 테스트 없이 도입하지 말라**고 권한다. [\[19\]](#ref19){:.cite}
- **"KV 오차는 어디에 사는가"**: 양자화 시 단위 오차당 **피셔 질량의 94%는 값(V)** 이 갖지만, 실제 측정된 KL은 양자화 오차가 더 큰 **키(K)** 가 지배한다. 셀 단위 할당기는 BF16 바이트의 25~48%로 1스텝 KL을 낮췄다. [\[20\]](#ref20){:.cite}

<div class="callout callout-key" markdown="1">
**KV 공유의 판단 기준은 "고정점 수렴도"다.** Huginn·Raven처럼 후반 반복이 고정점에 수렴하는 모델(대개 re-read + 무작위 깊이 학습)은 마지막 반복 KV 공유가 거의 공짜다. Ouro처럼 고정 깊이·심층 감독으로 학습되어 고정점에 닿지 않는 모델은 공유하면 무너진다. 공유 정책을 쓸 거라면 **학습 때부터 그 정책(또는 확률적 깊이)으로 학습**하라. [\[3\]](#ref3){:.cite} [\[18\]](#ref18){:.cite} [\[19\]](#ref19){:.cite}
</div>

---

## 7. 루프를 빠르게 돌리는 법 — 희소 갱신·자기 추측 디코딩·대조 디코딩 {#sec7}

| 기법 | 핵심 관찰 | 방법 | 결과 |
|---|---|---|---|
| **FlashLoop** (학습 불필요) | 반복이 진행될수록 ① 상태 변화가 **소수 토큰**에 집중 ② 어텐션 출력 차이를 **희소·안정적인 키 열**이 지배 ③ 인접 반복 간 **KV 잔차가 저비트 양자화에 유리** | 토큰 희소 갱신 + 희소 어텐션 + KV 잔차 양자화 | 정확도 무손실, end-to-end **1.64×**, KV 메모리 **최대 6×↓** [\[21\]](#ref21){:.cite} |
| **WaveFront Decoding** (학습 불필요) | 중간 반복 출력은 좋은 **초안**이고, 가중치 공유 덕에 위치·깊이가 다른 상태를 **한 번의 배치 호출**로 처리 가능 | 혼합 깊이 상태를 **대각선 파면**으로 배치: 새 위치는 얕은 깊이로 초안, 앞 위치는 전체 깊이로 검증을 **같은 호출에서 동시에** | Ouro-2.6B **2.42×**, Huginn-3.5B **3.54×**, 반복 간 KV 공유 추가 시 **4.81×** [\[22\]](#ref22){:.cite} |
| **LoopCD** (학습 불필요, Apple) | 이른 반복 = 계산이 적은 "약한 예측", 마지막 = "강한 예측" → 외부 모델 없이 **약–강 쌍** | 최종 예측과 이른 반복 예측을 **대조**(로짓 공간 또는 은닉 공간) | Ouro-2.6B-Thinking AIME24 61.88→**73.33%**, Huginn HumanEval 22.56→**31.71%**. 반복을 **반으로** 줄여도 원래 성능 이상 → 순방향 FLOPs **22.5~48.2%↓** [\[23\]](#ref23){:.cite} |
| **Continuous Depth Batching** | 토큰마다 종료 깊이가 다르면 배치 칸이 놂 | 준비된 토큰으로 빈 칸 채우기 | H100에서 Ouro 1.4B 1.32~1.53×, Huginn 3.5B 1.30~1.37× — 단 **기록된 종료 결정 재생**, 응답 길이 고정이라 정지 정책 자체의 효과는 아님 [\[1\]](#ref1){:.cite} |
| **Cross-Loop Parallelism**(PLT) | 반복 간 순차 의존이 지연의 원인 | 서로 다른 토큰의 서로 다른 반복을 **한 패스에서 동시에** | 비루프 모델 수준 지연 [\[11\]](#ref11){:.cite} |

> "Adaptive inference requires joint evaluation of prediction quality, executed computation, and runtime efficiency, as gains in one do not guarantee gains in others." — When Does Recurrence Pay Off? §5.3 [\[1\]](#ref1){:.cite}

---

## 8. 반복하면 무엇이 다른가 — 언제 이득이고 언제 손해인가 {#sec8}

### 8.1 추론(reasoning)에는 강하고, 언어모델링에는 약하다

Saunshi et al.: 250B 토큰, 같은 24회 레이어 적용에서 **12층×2 루프**는 24층 비결속 모델보다 수학 문장제 평균이 높지만(34.3 vs 29.3) **검증 퍼플렉서티는 나쁘다**(7.90 vs 7.40). [\[1\]](#ref1){:.cite} [\[8\]](#ref8){:.cite} 같은 실행 깊이에서 고유 레이어를 12·8·6·4개로 줄이면 수학 정확도 차이는 +5.0 / −0.9 / +0.5 / **−4.5%p** — **과도한 공유는 깊이의 이점을 갉아먹는다**. [\[1\]](#ref1){:.cite}

Part I의 관찰도 같은 결: 주입은 지식 검색·맥락 활용을 돕고, 샌드위치는 맥락 추출·추론 집약 과제를 돕는다. [\[2\]](#ref2){:.cite} 이론 쪽에서도 Θ(log n) 깊이로 펼친 가중치 공유 트랜스포머가 모든 정규 언어 인식과 그래프 연결성을 풀 수 있다는 결과가 인용된다 — 루프가 겨냥하는 것은 **상태 추적·다단계 추론에 필요한 직렬 깊이**다. [\[15\]](#ref15){:.cite}

### 8.2 무엇과 비교하느냐가 결론을 바꾼다

| 비교 조건 | 대체로 나오는 결론 |
|---|---|
| **같은 파라미터 수** | 루프가 이득(깊이를 공짜로 얻음). MobileLLM-LS: 125M에서 인접 레이어 2회 반복으로 상식 평균 46.3→47.0%, iPhone 13 지연 15.6→16.0ms(60층 비결속은 29.0ms) [\[1\]](#ref1){:.cite} |
| **같은 실행 깊이** | 혼재. 고유 레이어를 너무 줄이면 손해 [\[1\]](#ref1){:.cite} |
| **같은 학습 계산(FLOPs)** | 전통적으로 "파라미터를 늘리는 쪽이 낫다". Loopie·LOOM·Part I(MoE)이 이를 뒤집는 결과를 보고 중 [\[12\]](#ref12){:.cite} [\[13\]](#ref13){:.cite} [\[2\]](#ref2){:.cite} |
| **같은 데이터·저장 공간이 제한될 때** | 가중치 공유의 손실 비용은 **토큰 예산이 작을수록 작다** → 데이터·저장 공간이 제한된 상황에서 루프가 유리할 수 있음 [\[16\]](#ref16){:.cite} |
| **적응적 라우팅 포함** | MoR-2(전문가 선택): 20B 토큰에서 바닐라 대비 NLL 2.7824→2.7749, 추정 FLOPs 16.5→12.3(×10¹⁸). 단 라우팅·캐시 메커니즘이 함께 들어가 공유만의 효과는 아님 [\[1\]](#ref1){:.cite} |

> "The benefits of parameter sharing at fixed parameter count do not necessarily extend to fixed computational depth." — When Does Recurrence Pay Off? §3.2 [\[1\]](#ref1){:.cite}

### 8.3 다른 계산 방식과의 선택

파라미터를 더 쓸 수 있으면 비결속 트랜스포머가 같은 실행 깊이에서 나을 수 있다. 적응 계산이 목적이면 일반 **조기 종료(early exit)** 도 있다(단 최대 깊이는 레이어 수로 제한, 루프만 깊이 외삽 가능). 잠재 토큰 위치를 늘리는 **잠재 추론**(Coconut 등)은 "작업공간"을 늘리는 다른 축이며, 둘을 결합한 LLoCoT 같은 경우는 기여를 분리해 평가해야 한다. [\[1\]](#ref1){:.cite}

---

## 9. 반복 시 내부 표현은 실제로 어떻게 바뀌나 {#sec9}

2026년 하반기 해석 연구 세 편이 꽤 일관된 그림을 준다.

### 9.1 대부분은 1~2번째 반복에서 끝난다

Samsung AI Center는 4개 계열 8개 루프 모델에 기계론적 해석 **렌즈 5종**(궤적·결정 시점·판독·어텐션 헤드·노이즈 주입)을 적용했다. [\[24\]](#ref24){:.cite}

| 렌즈 | 관찰 |
|---|---|
| **궤적**: 은닉 상태가 안정되나? | re-read 루프는 **98~100% 토큰이 안정화**. carry 루프는 큰 Ouro-2.6B나 평활화한 LoopUS만 안정. **어려운 문제라고 동역학이 바뀌지 않는다** |
| **결정 시점**: top-1 토큰은 언제 확정되나? | 대부분 모델에서 답 토큰의 상당수가 **반복 1에서 결정**, 90%가 **반복 2~3**(늦어도 5). LoopUS는 반복 1에 33%, 반복 2에 96%. **Huginn만 점진적**: 반복 1에 33%, **16회 중 8~11회째에 90%** |
| **판독**: 어느 반복이 가장 잘 예측하나? | **다수결은 한 번도 안 도움**. carry 루프의 최적 깊이 ≤ 학습 깊이. re-read 루프는 단조 개선 후 정체 |
| **어텐션 헤드**: 반복마다 역할이 바뀌나? | **헤드는 역할을 유지**. 작은 공통 드리프트뿐 |
| **노이즈 주입** | 등방성 노이즈로 탈옥되는 경우는 드묾(안전 답변의 ≤4%). carry 루프는 노이즈가 크면 요청을 오독하고 거절이 불안정해짐 |

**CKA 수치**: 노이즈 없는 Ouro는 **첫 반복만 다르고**(다른 반복들과의 평균 선형 CKA: 1.4B 0.36, 2.6B 0.61), **반복 2부터는 0.89~0.99로 사실상 구별 불가**. LoopUS는 반복 간 CKA가 최소 0.97. 노이즈를 넣으면 Ouro는 반복 2가 독자적인 단계가 되어 "최종 표현에 도달하려면 반복이 하나 더 필요"해진다. [\[24\]](#ref24){:.cite}

### 9.2 각 레이어가 자기 고정점으로 — 피드포워드 단계의 반복

Oxford·Mila의 기계론적 분석: [\[26\]](#ref26){:.cite}

> "for many of the studied models each layer in the cycle converges to a distinct fixed point; consequently, the recurrent block follows a consistent cyclic trajectory in the latent space." — A Mechanistic Analysis of Looped Reasoning LMs [\[26\]](#ref26){:.cite}

- 고정점에 닿으면 **어텐션 헤드 행동이 안정**되고, 반복마다 같은 행동("추론 단계")이 반복된다.
- 재귀 블록은 **피드포워드 모델의 추론 단계(stages of inference)를 그대로 미러링**하고, 그것을 **반복마다 깊이 방향으로 되풀이**한다. 개조된 Llama에서 어텐션 혼합 점수가 가상 깊이 전체에 걸쳐 **반복마다 같은 패턴**을 그린다.
- 수렴은 모델마다 다르다: Huginn·개조 Llama는 레이어별 고정점에 수렴, Ouro는 반복 간 차이가 작아도 고정점에 닿지 않음(다른 연구 요약). Huginn에서 수렴 깊이는 **토큰마다 다르며 인과 순서도 아니다**.
- 설계 함의: 피드포워드 모델의 통찰(단계별 어텐션 희소화, 표현이 가장 압축되는 **중간 단계 MLP의 저랭크화**)이 루프 모델로 옮겨 갈 수 있고, **안정성 없이는 기능적 행동이 반복마다 표류**한다.

### 9.3 "전역 작업공간"은 루프에서도 생기는가

Intercom Fin AI의 **Jacobian lens** 연구는 피드포워드 트랜스포머 중간 깊이에 있는 "말로 옮길 수 있고 인과적으로 강한 표현 대역(전역 작업공간의 기능적 유사물)"이 루프에서도 생기는지 봤다. Ouro-2.6B(48층×4, 심층 감독), Huginn-0125(4층 코어×16, 잠재 추론용 학습), 기준선 Qwen3.6-27B(64층 비결속). [\[25\]](#ref25){:.cite}

> "Ouro reconstructs workspace content in every loop, and linear transport cannot carry that content across loop boundaries; writes and ablations must therefore span every remaining loop. Huginn carries content forward across all sixteen recurrences, while reads, writes, and ablations act only within a sliding window of roughly two recurrences." — Looped Transformers under the Jacobian Lens [\[25\]](#ref25){:.cite}

- 작업공간은 두 아키텍처 모두 **반복되는 부분**에서 형성된다.
- **Ouro**는 매 반복 작업공간을 **처음부터 재구성**한다 → 개입(쓰기·절제)이 남은 모든 반복에 걸쳐야 효과가 있다. 심층 감독(매 반복 끝에 LM 헤드)의 결과로 해석된다.
- **Huginn**은 내용을 **16회 내내 앞으로 실어 나르지만**, 읽기·쓰기·절제는 약 **2회 반복 창** 안에서만 작동한다.
- 새로 주입한 내용을 말로 꺼낼 수 있는지는 **반복별 명시적 감독**을 따라가고, 기존 내용을 조종할 수 있는지는 그렇지 않았다.

### 9.4 정리 — "반복 1회 = 추론 1단계"가 아니다

<div class="callout callout-warn" markdown="1">
**흔한 오해 세 가지**
1. *반복이 곧 사고 단계다* → 대부분 모델은 1~2회에 결정하고 이후는 **같은 단계의 반복(정제·안정화)** 이다. 점진적 결정은 Huginn 같은 **마지막 반복만 감독 + 재주입 + 무작위 깊이** 조합에서 나타난다. [\[1\]](#ref1){:.cite} [\[24\]](#ref24){:.cite}
2. *더 돌리면 항상 좋아진다* → 수확 체감이 빠르고(HellaSwag 16→32회 +0.54%p), 추가 반복이 **이미 맞은 예측을 덮어쓰기도** 한다(overthinking). [\[1\]](#ref1){:.cite} [\[24\]](#ref24){:.cite}
3. *학습된 종료 게이트가 계산을 아껴 준다* → 늦게 발동하고, 구현에 따라 나머지 반복을 그대로 실행하기도 한다. 사후 KL·신뢰도 판독이 비슷하거나 낫다. [\[1\]](#ref1){:.cite} [\[24\]](#ref24){:.cite}
</div>

**훈련 방식이 내부 동역학을 결정한다**는 것이 9장의 핵심이다.

| 학습 선택 | 내부 동역학 | 결과적 성질 |
|---|---|---|
| 심층 감독 + 고정 깊이 + carry (Ouro) | 매 반복 "완성 답" 재구성, 빠른 결정, 고정점 미도달 | 조기 종료 판독 가능 / **KV 공유 취약**, 작업공간 반복 간 운반 안 됨 |
| 마지막만 감독 + 무작위 깊이 + re-read (Huginn) | 점진적 결정, 레이어별 고정점 수렴, 내용 운반 | **KV 공유 거의 공짜**, 노이즈에 강건 / 조기 판독 약함 |

---

## 10. 설계 체크리스트 {#sec10}

| 질문 | 2026년 시점의 권고 | 근거 |
|---|---|---|
| 무엇을 루프하나 | **prelude–코어–coda 샌드위치**, 코어는 중간 레이어. 사전학습 모델 개조라면 1/4–1/2–1/4 + 이전 반복 직접 참조(LoopRes) | [\[2\]](#ref2){:.cite} [\[14\]](#ref14){:.cite} |
| 입력은 | **매 반복 재주입(re-read)**, 단 주입 사상의 스펙트럼 노름 제약(Parcae) 또는 직교 주입 | [\[9\]](#ref9){:.cite} [\[3\]](#ref3){:.cite} |
| 게이트는 | 주입·잔차 게이트(대각 감쇠·스케일링)는 **권장**. MoE면 반복별 라우터. 종료 게이트는 사후 KL/신뢰도 판독과 비교해 채택 | [\[13\]](#ref13){:.cite} [\[24\]](#ref24){:.cite} |
| 학습 깊이 | 고정 대신 **확률적/학습된 깊이 사전분포** — KV 공유와 깊이 조절을 동시에 얻음 | [\[3\]](#ref3){:.cite} [\[18\]](#ref18){:.cite} |
| 감독 | 조기 종료가 필요하면 중간 감독을 **작은 가중치**로. 최종 품질이 우선이면 마지막만 + 절단 BPTT | [\[1\]](#ref1){:.cite} |
| 몇 번 돌리나 | 고정 깊이 **정확도–처리량 곡선을 먼저 그려** 목표를 만족하는 가장 얕은 깊이 선택. 2회 넘게 돌릴 거면 분산·전문가 붕괴 대책 필수 | [\[1\]](#ref1){:.cite} [\[13\]](#ref13){:.cite} |
| KV 캐시 | **ripeness(고정점 수렴도) 테스트 후** 종단 KV 공유. 서빙 규모가 크면 인코더 루프·공유 캐시 아키텍처 검토 | [\[19\]](#ref19){:.cite} [\[18\]](#ref18){:.cite} |
| 추론 가속 | 학습 불필요한 FlashLoop·WaveFront·LoopCD부터. 측정은 FLOPs가 아니라 **실측 지연·피크 메모리·p95** | [\[21\]](#ref21){:.cite} [\[22\]](#ref22){:.cite} [\[23\]](#ref23){:.cite} [\[1\]](#ref1){:.cite} |
| 평가 | 같은 파라미터 / 같은 실행 깊이 / 같은 학습 FLOPs **세 조건을 분리** 보고, 학습 깊이 밖 외삽은 따로 | [\[1\]](#ref1){:.cite} |

---

## 11. 참고문헌 {#sec11}

> 본문의 `[N]`을 누르면 해당 항목으로 이동한다. 수치는 모두 각 논문 본문·초록(또는 서베이의 표)에서 확인했다. 서베이 경유 수치는 본문에 [1]을 함께 표기했다.

**서베이 · 설계 원칙**

<span id="ref1"></span>**[1]** Looped Transformers: When Does Recurrence Pay Off? — Minh Le, Truong Giang Doan, … (Georgia Institute of Technology 외), arXiv:2611.35712, 2026-11 · [https://arxiv.org/abs/2611.35712](https://arxiv.org/abs/2611.35712) — 아키텍처·학습·추론 3축 통합 분석, 배포 의사결정 프레임워크, 캐시·스케줄링·정지 규칙 정리.

<span id="ref2"></span>**[2]** Towards Looped Models Done Right, Part I: Topology, Input Injection, Recurrent-State Design — Benhao Huang, Chufan Shi, … Eric Xing, Xuezhe Ma (IFM, USC, CMU), arXiv:2610.23036, 2026-10 · [https://arxiv.org/abs/2610.23036](https://arxiv.org/abs/2610.23036) — Ouro→Huginn 통제 변환, 샌드위치·주입 효과, MoE 전이, 상주 파라미터 75%↓.

<span id="ref3"></span>**[3]** Towards Looped Models Done Right, Part II: Rethinking at Fixed Points — Benhao Huang, Chufan Shi, … Xuezhe Ma, arXiv:2610.06833, 2026-10 · [https://arxiv.org/abs/2610.06833](https://arxiv.org/abs/2610.06833) — 고정점이 가능케 하는 절단 역전파·종단 KV 공유·prefill 증류·RL 가속, 학습된 깊이 사전분포, 직교 주입.

**대표 모델**

<span id="ref4"></span>**[4]** Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach (Huginn) — Jonas Geiping, Sean McLeish, Neel Jain, … Tom Goldstein, arXiv:2502.05171, 2025-02 · [https://arxiv.org/abs/2502.05171](https://arxiv.org/abs/2502.05171) — prelude–4층 코어–coda, 매 반복 입력 주입, 무작위 깊이 학습, 3.5B.

<span id="ref5"></span>**[5]** Scaling Latent Reasoning via Looped Language Models (Ouro) — Rui-Jie Zhu, Zixuan Wang, Kai Hua, … Jason Eshraghian, arXiv:2510.25741, 2025-10 · [https://arxiv.org/abs/2510.25741](https://arxiv.org/abs/2510.25741) — 전체 스택 루프, 학습된 종료 게이트, 심층 감독, 1.4B·2.6B.

<span id="ref6"></span>**[6]** Mixture-of-Recursions: Learning Dynamic Recursive Depths for Adaptive Token-Level Computation — Sangmin Bae, Yujin Kim, Reza Bayat, … Se-Young Yun, NeurIPS 2025, arXiv:2507.10524 · [https://arxiv.org/abs/2507.10524](https://arxiv.org/abs/2507.10524) — 토큰별 라우터로 재귀 깊이 배정, 재귀별 KV 캐시.

<span id="ref7"></span>**[7]** Relaxed Recursive Transformers: Effective Parameter Sharing with Layer-wise LoRA — Sangmin Bae et al., arXiv:2410.20672, 2024-10 · [https://arxiv.org/abs/2410.20672](https://arxiv.org/abs/2410.20672) — 사전학습 모델을 공유 블록 + 깊이별 LoRA로 변환.

<span id="ref8"></span>**[8]** Reasoning with Latent Thoughts: On the Power of Looped Transformers — Nikunj Saunshi, Nishanth Dikkala, Zhiyuan Li, … Sashank J. Reddi, arXiv:2502.17416, 2025-02 · [https://arxiv.org/abs/2502.17416](https://arxiv.org/abs/2502.17416) — 루프가 추론엔 유리·퍼플렉서티엔 불리, CoT 시뮬레이션 구성.

<span id="ref9"></span>**[9]** Parcae: Scaling Laws For Stable Looped Language Models — Hayden Prairie, Zachary Novack, Taylor Berg-Kirkpatrick, … Daniel Y. Fu, arXiv:2604.12946, 2026-04 · [https://arxiv.org/abs/2604.12946](https://arxiv.org/abs/2604.12946) — 동역학계 해석, 주입 스펙트럼 노름 제약(음의 대각 이산화), 퍼플렉서티 최대 6.3%↓, 루프 스케일링 법칙.

<span id="ref10"></span>**[10]** LoopFormer: Elastic-Depth Looped Transformers for Latent Reasoning via Shortcut Modulation — arXiv:2602.11451, 2026-02 · [https://arxiv.org/abs/2602.11451](https://arxiv.org/abs/2602.11451) — 시간·스텝 크기 조건부, shortcut consistency로 예산 조건부 추론.

<span id="ref11"></span>**[11]** Parallel Loop Transformer for Efficient Test-Time Computation Scaling — arXiv:2510.24824, 2025-10 · [https://arxiv.org/abs/2510.24824](https://arxiv.org/abs/2510.24824) — Cross-Loop Parallelism, 첫 반복 KV 공유 + Gated Sliding-Window Attention.

<span id="ref12"></span>**[12]** Loop the Loopies! (Loopie) — Zitian Gao, Yilong Chen, … Bryan Dai, arXiv:2607.16051, 2026-07 · [https://arxiv.org/abs/2607.16051](https://arxiv.org/abs/2607.16051) — Loopie-20B-A2B·6B-A0.6B MoE, layer-loop, 동일 계산 대비 바닐라 우위 주장.

<span id="ref13"></span>**[13]** Looping Beyond Twice: A Scalable Recipe for Looped Mixture-of-Experts (LOOM) — Di He, Pengxiang Li, Da Chang, … Shiwei Liu, arXiv:2610.01153, 2026-10 · [https://arxiv.org/abs/2610.01153](https://arxiv.org/abs/2610.01153) — 깊이의 저주·전문가 선택 붕괴 진단, 9~12회 안정 확장.

<span id="ref14"></span>**[14]** Unlocking the Power of Loops in Pretrained LLMs with Loop Residuals (LoopRes) — Xuanlei Zhao, … (National University of Singapore), arXiv:2611.31094, 2026-11 · [https://arxiv.org/abs/2611.31094](https://arxiv.org/abs/2611.31094) — 사전학습 모델 루프 개조, 반복 인식 키 + 잔차 창, 2× 계산에서 SFT 대비 +29.1%.

<span id="ref15"></span>**[15]** Rotate the Loop: Blockwise Conformality for Looped Transformers — Alexey Zemtsov, Albina Klepach, … Alexander Nikulin (dunnolab), arXiv:2610.14030, 2026-10 · [https://arxiv.org/abs/2610.14030](https://arxiv.org/abs/2610.14030) — 반복 간 잔차 사상의 기하학, 블록별 회전 주입으로 상태 추적 개선.

**KV 캐시**

<span id="ref16"></span>**[16]** LSTM-Style Looped Transformers with Shared KV Caches — Andreas Kirsch, arXiv:2610.33360, 2026-10 · [https://arxiv.org/abs/2610.33360](https://arxiv.org/abs/2610.33360) — 공유 KV 캐시 LSTM식 코어, 파라미터 40.4%↓, 캐시 세트 15→4, 일관성 손실로 페널티 81~89% 제거.

<span id="ref17"></span>**[17]** Architectures and KV Replay for Depth-Recurrent Language Models — Lucia Licakova, Niklas Schmidinger, Lukas Hauzenberger, Sebastian Böck, Sepp Hochreiter, arXiv:2611.19446, 2026-11 · [https://arxiv.org/abs/2611.19446](https://arxiv.org/abs/2611.19446) — 루프 하이브리드, Parcae식 잠재 작업공간, 캐시 압축 학습.

<span id="ref18"></span>**[18]** Looping Deeper Without Growing the KV Cache: Recurrent Depth for Causal Encoder-Decoders — Jiaqi Leng, Minshen Zhang, Zhaofeng Sun, … Hao Zhang, arXiv:2611.13378, 2026-11 · [https://arxiv.org/abs/2611.13378](https://arxiv.org/abs/2611.13378) — 인코더 루프, 반복 간 KV 무손실 공유, 552B 모델에서 토큰당 KV 36.8×↓·처리량 3.6×.

<span id="ref19"></span>**[19]** Recency Is the Wrong Axis: A Negative Result on Windowed Deepest-Plane KV Caching in Looped Language Models — Dezhen Lu, Runguo Li, Zixiang Ni, …, arXiv:2610.34436, 2026-10 · [https://arxiv.org/abs/2610.34436](https://arxiv.org/abs/2610.34436) — 최근 창 수리책(RIPE)의 실패, ripeness가 공유 비용을 결정.

<span id="ref20"></span>**[20]** Where KV-Cache Error Lives in Looped Language Models: A Diagnostic Study of Ouro and Huginn — Dezhen Lu, Runguo Li, Zixiang Ni, …, arXiv:2610.41825, 2026-10 · [https://arxiv.org/abs/2610.41825](https://arxiv.org/abs/2610.41825) — 피셔 질량은 V, 실측 KL은 K가 지배, 셀 단위 비트 할당.

**추론 가속**

<span id="ref21"></span>**[21]** FlashLoop: Fast and Memory-Efficient Looped Transformers via Lazy Updates — Wanqi Yang, Shiwei Liu (ELLIS Tübingen, MPI-IS), arXiv:2609.29812, 2026-09 · [https://arxiv.org/abs/2609.29812](https://arxiv.org/abs/2609.29812) — 토큰 희소 갱신·희소 어텐션·KV 잔차 양자화, 1.64×, KV 6×↓.

<span id="ref22"></span>**[22]** WaveFront Decoding: Parallelized Self-Speculative Decoding for Looped Language Models — Hyeongju Ha, Jae-Joon Kim (Seoul National University), arXiv:2609.23033, 2026-09 · [https://arxiv.org/abs/2609.23033](https://arxiv.org/abs/2609.23033) — 대각 파면 배치로 초안·검증 동시 수행, 최대 4.81×.

<span id="ref23"></span>**[23]** Decoding Looped Transformers Better for (Almost) Free (LoopCD) — Weihao Liu, … Ruixiang Zhang (Apple), arXiv:2610.02185, 2026-10 · [https://arxiv.org/abs/2610.02185](https://arxiv.org/abs/2610.02185) — 이른 반복과의 대조 디코딩, AIME24 61.88→73.33%, 반복 절반으로 FLOPs 22.5~48.2%↓.

**내부 표현 · 해석**

<span id="ref24"></span>**[24]** Monitoring Latent Reasoning in Looped Language Models — Paweł Olszowiec, Paulina Tomaszewska, … (Samsung AI Center Warsaw), arXiv:2610.18127, 2026-10 · [https://arxiv.org/abs/2610.18127](https://arxiv.org/abs/2610.18127) — 8개 모델 5개 렌즈, carry vs re-read, 결정 시점, CKA, 노이즈 주입과 안전성.

<span id="ref25"></span>**[25]** Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence? — Wenlong Wang, Fergal Reid (Fin AI Research), arXiv:2609.01924, 2026-09 · [https://arxiv.org/abs/2609.01924](https://arxiv.org/abs/2609.01924) — Ouro는 매 반복 작업공간 재구성, Huginn은 운반하되 약 2회 창에서만 개입 가능.

<span id="ref26"></span>**[26]** A Mechanistic Analysis of Looped Reasoning Language Models — Hugh Blayney, Álvaro Arroyo, Johan Obando-Ceron, Pablo Samuel Castro, … (University of Oxford, Mila), arXiv:2604.11791, 2026-04 · [https://arxiv.org/abs/2604.11791](https://arxiv.org/abs/2604.11791) — 레이어별 고정점·순환 궤적, 피드포워드 추론 단계의 반복 미러링.

**고전**

<span id="ref27"></span>**[27]** Universal Transformers — Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, Jakob Uszkoreit, Łukasz Kaiser, arXiv:1807.03819, 2018-07 · [https://arxiv.org/abs/1807.03819](https://arxiv.org/abs/1807.03819) — 레이어 하나를 반복 적용 + 적응적 계산 시간(ACT), 루프 트랜스포머의 출발점.

---

## 12. 학습 퀴즈 {#sec12}

**Q1.** Ouro식(전체 스택, carry)과 Huginn식(샌드위치, re-read) 설계를 통제 비교한 결과와, 그 차이를 만드는 세 축은?

<details markdown="1"><summary>정답</summary>

세 축은 **반복 범위**(전체 스택 vs prelude–코어–coda), **입력 주입**(없음 vs 매 반복 prelude 출력 주입), **상태 초기화·조직**(임베딩 시작 vs 무작위 시작 등)이다. 730M·336B 토큰에서 완전한 Huginn 설계가 10개 벤치마크 모두에서 Ouro를 앞섰고, MoE(8B-A0.8B)로도 전이됐다. 샌드위치는 맥락 추출·추론에, 주입은 지식 검색·맥락 활용에 주로 기여했고, 무작위 초기화·H/L 분리 상태는 효과가 혼재하거나 부정적이었다.
</details>

**Q2.** 루프에서 KV 캐시가 반복 수만큼 커지는 이유와, "마지막 반복 KV 공유"가 어떤 모델에선 공짜이고 어떤 모델에선 붕괴하는 이유는?

<details markdown="1"><summary>정답</summary>

각 반복에서 토큰은 같은 반복의 이전 토큰 표현에 어텐션하므로 반복마다 KV 평면이 따로 필요하다(가중치 공유 ≠ 메모리 공유). 후반 반복 상태가 **고정점에 수렴**한 모델(Huginn, Raven — 무작위 깊이·re-read 학습)은 반복별 KV가 거의 같아 종단 KV 하나로 대체해도 손실이 거의 없다. 고정 깊이·심층 감독으로 학습된 Ouro는 고정점에 닿지 않아 4회 루프에서 공유 시 GSM8K가 붕괴했다. 그래서 RIPE 논문은 "최근성이 아니라 ripeness(수렴도)를 먼저 측정하라"고 권한다.
</details>

**Q3.** "루프에 게이트를 둬도 되나?"에 대해, 게이트가 쓰이는 대표 위치 세 곳과 각각의 목적을 말하라.

<details markdown="1"><summary>정답</summary>

예: ① **입력 주입·잔차 게이트**(Huginn의 α⊙z + δ⊙W_in·e, Parcae의 음의 대각·스펙트럼 노름 제약, LOOM 잔차 스케일링) — 반복 사이 사상을 안정적으로 만들어 폭발·상쇄를 막음. ② **라우팅 게이트**(MoR 토큰별 깊이, LOOM 반복별 전문가 라우터) — 계산 배분·다양성. ③ **종료 게이트**(Ouro) — 정지 결정(단 늦게 발동하고 구현상 계산을 안 줄이기도 함). 그 밖에 반복 간 연결(Hyperloop 시그모이드 하이퍼커넥션), 캐시 게이트(PLT G-SWA, MELT)도 있다.
</details>

**Q4.** 해석 연구에 따르면 대부분의 루프 모델에서 답 토큰은 언제 결정되며, Huginn은 어떻게 다른가? 이 차이는 무엇에서 오는가?

<details markdown="1"><summary>정답</summary>

대부분(Ouro, Parcae, Rec-OLMo 등)은 상당수가 **반복 1**, 90%가 **반복 2~3**에서 결정되고, Ouro의 반복 2 이후 은닉 상태는 CKA 0.89~0.99로 사실상 같다. Huginn만 점진적으로, 반복 1에 33%, 16회 중 **8~11회째에 90%**가 결정된다. 차이는 학습 방식에서 온다 — Ouro는 매 반복 끝에 LM 헤드를 달고 모두 감독(심층 감독)해 매 반복이 완성 답을 재구성하고, Huginn은 마지막 출력만 감독하고 절단 BPTT·무작위 깊이로 학습해 내용을 앞으로 운반하며 점진적으로 다듬는다.
</details>

**Q5.** "같은 파라미터에서 루프가 이득"이라는 결론이 "같은 실행 깊이"나 "같은 계산"으로 비교 조건을 바꾸면 어떻게 달라지나? 구체적 수치를 하나 들어라.

<details markdown="1"><summary>정답</summary>

같은 파라미터에서는 깊이를 공짜로 얻으니 대체로 이득이다(MobileLLM-LS 46.3→47.0%). 같은 실행 깊이(24회 레이어 적용)에서는 혼재한다 — Saunshi et al.에서 고유 레이어 12개×2는 수학 +5.0%p지만 4개×6은 −4.5%p, 그리고 12×2도 퍼플렉서티는 7.90 vs 7.40으로 나빴다. 같은 학습 계산에서는 전통적으로 "파라미터를 N배 늘리는 게 N번 루프보다 낫다"였으나 Loopie·LOOM·Part I MoE가 이를 뒤집는 결과를 보고하고 있다(예: LOOM 700M이 거의 같은 FLOPs에서 5회 루프로 퍼플렉서티 18.36→16.54).
</details>
