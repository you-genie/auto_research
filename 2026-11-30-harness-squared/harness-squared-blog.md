---
layout: default
title: "Harness² 해부: 정답 없이 하네스를 고치고, 고치는 법까지 배우는 재귀적 에이전트 하네싱 (Google Cloud AI Research, 2026)"
date: 2026-11-30
categories: [research, agents]
tags: [harness, harness-engineering, recursive-self-improvement, test-time-adaptation, propose-probe-compose, meta-harness, opencode, codex, workbuddy-bench, jobbench, lab]
---

# Harness² 해부: 정답 없이 하네스를 고치고, 고치는 법까지 배운다

<div class="doc-hero" markdown="1">
**이 글이 답하려는 질문** — 에이전트 성능은 모델만이 아니라 **하네스(harness)**, 즉 시스템 프롬프트·가드레일·메모리·스킬·도구 안내·스크립트·서브에이전트·플러그인이 정한다. Google Cloud AI Research의 **Harness²**(arXiv 2610.14224, 2026-10)는 "처음 보는 과제를, 정답·채점기 없이, 그 자리에서" 하네스를 고치고, 그 고친 경험으로 **다음 하네스를 고치는 방법**까지 개선하겠다고 한다. 어떻게 정답 없이 편집을 고르는가, 무엇이 다음 과제로 넘어가는가, 그리고 숫자는 얼마나 믿을 만한가.

**3줄 요약**
1. 핵심은 **두 층의 재귀**다. 과제 수준에서는 **Propose–Probe–Compose**(편집 후보 2개 제안 → 같은 과제에서 실제로 돌려 보기 → 행동 차이를 근거로 합성)로 **현재 과제의 실행 하네스**를 고친다. 하네싱 수준에서는 그 과정을 회고해 채택된 하네스 + `EXPERIENCE.md`(교훈과 근거)를 **개선 하네스의 라이브러리**에 쌓는다. 다음 과제는 고친 하네스를 물려받지 않고, **고치는 쪽**이 똑똑해진 채로 원래 하네스에서 다시 출발한다.
2. 정답이 없으니 "점수가 올랐나"가 아니라 **"편집이 겨냥한 행동을 실제로 바꿨나"**(behavioral contrast)를 증거로 쓴다. 채점 결과·루브릭·점수가 든 디렉터리는 편집기에 넘기지 않도록 가드까지 둔다.
3. 한 번의 단계(k=1)만으로 WorkBuddy-Bench 최대 **+11.5점**, JobBench **+4.5점**, LAB Partial **+11.8%p**, 병렬 재귀 k=5로 추가 **+2.6~6.7**. 다만 편집기는 기본값이 Claude Opus 4.8(실행기는 GLM-5·Gemini 3.5 Flash)이고, 비용은 실행·편집 토큰을 모두 더하면 k에 비례해 늘며, 증거 자체가 실행 변동성과 모델 공통 편향에 민감하다는 점은 저자들도 한계로 적었다.
</div>

<div class="toc" markdown="1">
<span class="toc-title">목차</span>
1. [배경 — 왜 "하네스"를, 왜 "열린 세계"에서](#sec1)
2. [정의 — 실행 하네스 vs 개선 하네스](#sec2)
3. [과제 수준 재귀 — Propose · Probe · Compose](#sec3)
4. [병렬 재귀 vs 순차 재귀, 그리고 최종 선택](#sec4)
5. [하네싱 수준 재귀 — 라이브러리와 EXPERIENCE.md](#sec5)
6. [실험 설정 — 벤치마크·실행기·편집기](#sec6)
7. [결과 — 숫자를 읽는 법](#sec7)
8. [분석 — 예산·비용·어블레이션·전이·같은 모델 편집](#sec8)
9. [계보 — Meta-Harness부터 Harness-Zero까지](#sec9)
10. [한계와 실무 시사점](#sec10)
11. [참고문헌](#sec11)
12. [학습 퀴즈](#sec12)
</div>

---

## 1. 배경 — 왜 "하네스"를, 왜 "열린 세계"에서 {#sec1}

논문 첫 문장이 문제 설정을 그대로 말한다.

> "An LLM agent's effectiveness depends not only on its underlying model, but also on its harness: the prompts, memory, skills, tools, and orchestration through which the model performs tasks." — Harness² §1 [\[1\]](#ref1){:.cite}

같은 모델도 하네스에 따라 성능이 크게 달라진다는 것은 이제 별도 연구 주제다. 상하이 AI Lab의 대규모 평가(4개 범용 하네스 × 4개 모델, 111개 설정, 52,168개 궤적)는 **하네스 순위가 모델과 벤치마크에 따라 뒤바뀐다**고 보고했다. [\[8\]](#ref8){:.cite} 그래서 하네스를 사람이 손으로 계속 고치는 대신, 에이전트가 **스스로** 고치게 하자는 흐름이 생겼다. 이것을 논문은 **재귀적 자기개선(RSI)** 의 대상으로 본다.

> "Recursive self-improvement (RSI) pursues AI that improves AI: a system autonomously makes persistent changes to itself, and these changes further shape how later improvements are generated, evaluated, and retained." — Harness² §1 [\[1\]](#ref1){:.cite}

초기 하네스 RSI(Meta-Harness, AHE 등)는 **오프라인**이다. 고정된 학습 과제·유닛 테스트·검증 점수로 후보 하네스를 탐색한 뒤, 가장 좋은 것을 배포한다. [\[3\]](#ref3){:.cite} [\[4\]](#ref4){:.cite} 문제는 배포 후 만나는 과제가 학습 분포와 다르다는 것이다. 저자들은 이 "열린 세계(open world)"에서 두 가지 난제를 짚는다.

| 난제 | 내용 | Harness²의 대응 |
|---|---|---|
| ① 정답·검증기 부재 | 처음 보는 과제라 ground-truth도, 믿을 만한 verifier도 없다. 기존 방법은 대리 신호·가정한 정답·출력 쌍 비교에 기댄다 | **행동 대비(behavioral contrast)**: 같은 조건에서 돌린 실행끼리의 차이를 근거로 편집을 고른다 |
| ② 과제 간 일반화 실패 | 한 과제에 맞춘 편집은 요구가 바뀌면 깨지고, 지나치게 맞춰진 하네스를 그대로 물려받으면 분포 이동 시 노이즈가 쌓인다 | **개선 과정 자체를 학습 대상**으로: 고친 하네스가 아니라 "어떻게 진단하고 무엇을 시험했고 무엇이 드러났는가"를 넘긴다 |

> "The refinement process itself, however, produces highly reusable experience: how a weakness is diagnosed, which changes are tested, and what their execution reveals." — Harness² §1 [\[1\]](#ref1){:.cite}

중심 질문은 한 줄이다. **"재귀적 자기개선이 현재 하네스와, 미래 하네스를 개선하는 방식을 동시에 개선할 수 있는가?"**

---

## 2. 정의 — 실행 하네스 vs 개선 하네스 {#sec2}

### 2.1 하네스 = 8개의 편집 가능한 파일

모델 가중치 𝓜은 고정이다. 하네스 𝓗 = (c¹, …, c^K)는 K개의 편집 가능한 구성요소이고, 모델과 합쳐 에이전트 𝓐(·; 𝓜, 𝓗)가 된다. Harness²는 AHE(Agentic Harness Engineering)의 **파일 단위 분해**를 가져와 하나를 더해 **K = 8**로 만들었다. [\[1\]](#ref1){:.cite} [\[4\]](#ref4){:.cite} 각 구성요소가 파일이므로 **편집은 곧 diff**다.

| 그룹 | 구성요소 | 파일 | 모델에 닿는 시점 | 역할 |
|---|---|---|---|---|
| 컨텍스트 구성 | C1 시스템 프롬프트 | `systemprompt.md` | 매 호출 | 페르소나, 최상위 절차 |
| | C2 가드레일 | `guardrails.md` | 매 호출 | 과제·도구와 무관하게 지켜야 할 제약 |
| | C3 메모리 | `LongTermMEMORY.md` | 매 호출 | 도메인 내 과제 간 유지되는 사실 |
| | C6 스킬 | `skills/<n>/SKILL.md` + `scripts/*` | skill 도구 호출 시 | 필요할 때만 로드되는 전문 절차 |
| 도구 인터페이스 | C4 도구 안내 | `tool_guidance.md` | 매 호출 | 기존 도구를 언제·어떻게 쓸지 |
| | C7 스크립트 | `scripts/<name>.py` | bash로 실행 | 토큰으로 추론하는 대신 **결정적으로 실행**하는 새 기능 |
| 오케스트레이션 | C5 서브에이전트 | `sub_agents/<n>/AGENT.md` | task 도구 | 자기 컨텍스트 창에서 일하고 결과만 반환 |
| 미들웨어 | C8 플러그인 | `plugin/<name>.ts` | 도구 루프 내부 | 행동을 **지시**하지 않고 **강제**하는 훅 |

> "Hook around tool calls and turn boundaries: it enforces a behavior rather than instructs it." — Harness² Table 5 (Plugin) [\[1\]](#ref1){:.cite}

<div class="callout callout-key" markdown="1">
플러그인(C8)이 추가된 이유가 흥미롭다. 프롬프트는 "이렇게 해라"라고 **부탁**만 할 수 있지만, 플러그인은 도구 호출 전후에 끼어들어 **강제**한다. 사례 연구(부록 E.7)에는 "산출물 없이 도구를 N번 이상 호출하면 결과에 경고를 덧붙이는 플러그인"을 하네스가 스스로 써 넣은 예가 나온다.
</div>

초기 하네스는 OpenCode·Codex의 기본 설정 + 벤치마크 지시문뿐이다. 항상 켜지는 파일은 비어 있고, on-demand 디렉터리에는 **"이런 레버가 있다"는 이름만 적힌 자리표시자**만 있다. 이 자리표시자가 있어야 편집기가 그 구성요소의 존재를 발견할 수 있다. [\[1\]](#ref1){:.cite}

### 2.2 두 개의 하네스

이 논문의 가장 중요한 개념 구분이다.

- **실행 하네스(execution harness)** — 과제를 실제로 수행하는 하네스. "개선되는 대상".
- **개선 하네스(improvement harness)** 𝓡ₜ — 실행 하네스를 고치는 에이전트(편집기)를 이끄는 하네스. "개선하는 메커니즘". 그 핵심이 **하네스 개선 라이브러리**다.

> "Recursive agent harnessing couples two recursive updates: task-level recursion refines the current execution harness using generated harnesses and execution evidence; harnessing-level recursion updates the improvement harness that guides this refinement…" — Harness² §2.1 정의 [\[1\]](#ref1){:.cite}

```mermaid
flowchart LR
  subgraph T["과제 t (정답 없음)"]
    H0["공통 초기 실행 하네스 H0"] --> PPC["Propose · Probe · Compose<br/>(과제 수준 재귀, k로 확장)"]
    PPC --> Hs["채택된 하네스 H*_t<br/>+ 최종 산출물"]
  end
  R["개선 하네스 R_t<br/>(라이브러리: 하네스 + EXPERIENCE.md)"] -. "과제 중에는 고정" .-> PPC
  Hs --> REF["회고(Reflect):<br/>대비 증거로 뒷받침된 교훈만"]
  REF --> R2["R_t+1 = Update(R_t, H*_t, D_t)"]
  R2 -. "다음 과제 t+1은 다시 H0에서 시작,<br/>개선 하네스만 진화" .-> T
```

여기서 주의할 점은 **다음 과제가 이전 과제의 하네스를 물려받지 않는다**는 것이다. 모든 과제는 공통 초기 하네스 𝓗₀에서 출발하고, 바뀌는 것은 **𝓡**(편집기가 참고하는 라이브러리)뿐이다. 모델 가중치, 단계별 지시문, 결정 규칙은 고정이다. [\[1\]](#ref1){:.cite}

---

## 3. 과제 수준 재귀 — Propose · Probe · Compose {#sec3}

한 번의 **대조적 개선 단계(contrastive improvement step)** Φ는 다음과 같이 정의된다.

> (𝓗′, e′, ξ) = Φ(qₜ, 𝓗, 𝓔; 𝓡ₜ) — 후속 하네스 𝓗′, 그 실행 기록 e′, 그리고 참조 실행·후보·탐침·합성 결정을 담은 단계 기록 ξ를 돌려준다. [\[1\]](#ref1){:.cite}

### 3.1 Propose — 두 범위의 후보

먼저 현재 하네스로 **참조 실행** e⁰를 하나 뽑는다. 저자들은 이것이 "정답인가"가 아니라 "하네스가 어떻게 행동하는가"를 보여 줄 뿐이라고 못 박는다. 그 다음 후보를 **두 개** 제안한다.

| 후보 | 겨냥하는 것 | 예 |
|---|---|---|
| **불변(invariant) 후보** | 도메인을 가리지 않고 반복될 에이전트 결함: 계획, 도구 사용, 컨텍스트 관리, 위임 | "모든 입력을 목록화하고, 수치를 출처까지 추적하고, 생성 파일을 다시 열어 검증하라" |
| **도메인 특화 후보** | 현재 도메인·환경의 지식, 절차, 제약 | "일정·장소·인력·예산 파일 대조(reconciliation) 스킬" |

후보는 라이브러리의 기존 구성요소를 재사용·변형할 수 있지만, **과제 특정 사실은 현재 과제의 증거로 다시 확인**해야 한다.

### 3.2 Probe — 같은 과제, 같은 조건에서 돌려 보기

각 후보를 **같은 과제**에서 **같은 모델·환경 설정**으로 실행한다. 참조 실행과 궤적·산출물을 비교하면 **행동 대비**가 나온다. 즉 편집이 겨냥한 결함을 줄였는지, 관련 행동이 그대로인지, 회귀를 만들었는지에 대한 증거다.

> "These contrasts inform subsequent composition rather than verify task correctness, as execution stochasticity and shared model biases limit the reliability of the evidence." — Harness² §2.2.1 [\[1\]](#ref1){:.cite}

이 문장이 Harness²의 인식론적 입장이다. 대비는 **정답 판정**이 아니라 **합성을 위한 근거**다.

### 3.3 Compose — 선택적 합성

편집기는 참조 실행, 두 후보 하네스, 현재 하네스와의 diff, 모든 과제 내 실행 증거를 읽고 후속 하네스 𝓗′를 만든다. 합성은 **선택적**이다 — 뒷받침되는 변경을 병합하거나, 충돌하는 편집을 고치거나, 한 후보만 채택하거나, **현재 하네스를 그대로 둘 수도** 있다.

> "Each decision is tied to a concrete observation rather than a presumed score gain." — Harness² §2.2.1 [\[1\]](#ref1){:.cite}

합성된 하네스를 다시 실행해 e′를 얻고, 결정과 근거를 ξ에 남긴다.

<div class="callout callout-warn" markdown="1">
**정답 유출 차단 장치.** 편집기·선택기 세션은 증거를 프롬프트에 인라인하지 않고 작업 디렉터리의 **파일**로 받는다. 이때 **채점 결과·루브릭·점수가 든 디렉터리는 넘기지 않도록** 가드가 막는다. WorkBuddy-Bench에서는 검증기 출력(`score.json`)을 개선기가 받지 않고, LAB·JobBench에서는 루브릭을 개선기 증거에서 뺀다. 다만 JobBench 데이터(RUBRICS.json 포함)는 공개되어 있어 웹 접근이 되는 실행기가 이를 가져올 수 있다는 점을 저장소 문서가 직접 경고한다. [\[1\]](#ref1){:.cite} [\[2\]](#ref2){:.cite}
</div>

또한 편집 결과가 무효인 트리(트리거 문장 없는 스킬, 컴파일 안 되는 스크립트, 스킬이 호출하는데 동봉되지 않은 헬퍼)면 검증기 메시지와 함께 **한 번 재시도**하고, 또 실패하면 시작 시점 트리를 그대로 물려받는다. [\[1\]](#ref1){:.cite}

---

## 4. 병렬 재귀 vs 순차 재귀, 그리고 최종 선택 {#sec4}

정수 k가 탐색 예산이다.

| 형태 | 원리 | 동작 | k의 의미 |
|---|---|---|---|
| **병렬 재귀** | RSA(Recursive Self-Aggregation)의 집계 원리를, 추론 출력이 아니라 **실행 가능한 하네스와 그 행동 결과**에 적용 | 참조 실행 k개 → 불변 후보 k개 + 도메인 후보 k개를 독립 제안·탐침 → **k개의 독립 합성 세션**이 전체 풀을 받아 각자 후속 하네스 생성 → 실행 | 폭(width). 구현은 **한 번의 집단 업데이트** |
| **순차 재귀** | Self-Refine식 반복 정제를 실행 하네스에 적용 | 𝓗⁽⁰⁾=𝓗₀에서 시작해 대조 단계를 k번 연쇄. 매 단계가 직전 하네스와 **누적 실행 이력**을 받음 | 깊이(depth) |

**최종 선택** — k>1이면 에이전트 선택기가 **익명화된 산출물들**을 과제 요청·원자료와 비교해 하나를 고른다. 어떤 하네스에서 나왔는지는 모르고, 새 내용을 합성하지도 않는다. 채택된 하네스를 𝓗*ₜ로 표기하는데, 별표는 **"검증된 최적"이 아니라 "채택됨"** 이라는 뜻이다. k=1이면 두 형태 모두 기본 대조 단계로 환원되고 선택을 건너뛴다. [\[1\]](#ref1){:.cite}

```mermaid
flowchart TB
  subgraph P["(a) 병렬 재귀, k=3"]
    direction LR
    b["참조 실행 ×3"] --> pool["후보 풀:<br/>불변 ×3 + 도메인 ×3<br/>(각각 실행)"]
    pool --> c1["합성 1"] & c2["합성 2"] & c3["합성 3"]
    c1 & c2 & c3 --> sel["익명 산출물 비교 → 선택"]
  end
  subgraph S["(b) 순차 재귀, k=3"]
    direction LR
    s0["H(0)=H0"] --> s1["Φ → H(1)"] --> s2["Φ → H(2)"] --> s3["Φ → H(3)"] --> sel2["선택"]
  end
```

---

## 5. 하네싱 수준 재귀 — 라이브러리와 EXPERIENCE.md {#sec5}

과제가 끝나 산출물을 반환하고 나면, 파이프라인은 **전체 개선 기록** 𝓓ₜ(참조 실행, 후보와 탐침, 합성 결정, 선택 결과)을 회고한다.

> "Lessons are retained only when supported by execution contrasts; selecting an output alone does not establish transferability." — Harness² §2.3 [\[1\]](#ref1){:.cite}

"어떤 출력이 선택됐다"는 사실만으로는 전이 가능성이 보장되지 않으니, **대비 증거로 뒷받침되는 교훈만** 남긴다. 증거가 부족하면 경험 항목을 아예 추가하지 않는다.

| 라이브러리 요소 | 내용 |
|---|---|
| 항목 하나 | 그 과제에서 **채택된 하네스 트리 전체**(실행 가능한 구성요소는 산문으로 요약하지 않고 그대로) + `EXPERIENCE.md` |
| `EXPERIENCE.md` | 적용 상황, 왜 이 하네스가 선택됐는지, 어떤 반복 약점을 해결했는지, 뒷받침 증거 |
| 인덱스 | 모든 항목 목록. 이후 세션이 필요할 때 관련 항목을 열람 |
| 범위 | 벤치마크 **도메인별** 라이브러리 디렉터리, 벤치마크 스트림마다 **빈 상태에서 시작** |

다음 과제에서 라이브러리는 **Propose**의 재료(구성요소 재사용·변형)가 되고, 누적 경험은 **Probe**와 **Compose**의 판단에도 영향을 준다. 과거 하네스를 **자동 상속하지 않고 선택적으로 재사용**한다는 점이 TTHE(이전 배치의 실행 하네스를 계속 들고 가는 방식) 같은 선행 연구와의 차이다. [\[1\]](#ref1){:.cite} [\[7\]](#ref7){:.cite}

<div class="callout callout-key" markdown="1">
**한 문장 요약**: 실행 하네스는 매번 리셋되고, **"하네스를 어떻게 고치면 되는가"에 대한 지식(라이브러리)** 만 단조롭게 쌓인다. 그래서 과제 분포가 바뀌어도 이전 과제에 과적합된 하네스가 새 과제를 오염시키지 않는다.
</div>

---

## 6. 실험 설정 — 벤치마크·실행기·편집기 {#sec6}

| 항목 | 설정 |
|---|---|
| 벤치마크 | **WorkBuddy-Bench**(Tencent, Code·Web·Office 3도메인 사무형 산출물, 롤아웃마다 새 Docker 컨테이너), **JobBench**(직업별 장기 실행 전문 업무), **LAB**(Harvey Legal Agent Benchmark, 법무 업무·원문서·루브릭 채점, **Partial = 기준별 통과율**) |
| 실행기(고정) | **Gemini 3.5 Flash**, **GLM-5** |
| 초기 하네스 | 오프더셸프 **OpenCode**, **Codex** → 2×2 = **4개 실행기–하네스 조합** |
| 편집기·선택기 | **Claude Opus 4.8**, OpenCode 하에서 high reasoning effort |
| 롤아웃 제한 | 최대 200 모델 턴, 3,600초, 다른 과제 기억 없음 |
| 보고 | 과제 순서를 섞은 **3회 실행의 평균·표준편차**, 그리고 과제당 실행 스텝 수(#Steps) |
| 기본값 | 본표는 **k=1**(한 단계), "+Recursion" 행은 **병렬 재귀 k=5**에서의 평균 변화 |
| 비교군 | Base harness / **ReasoningBank**(하네스 고정, 과거 궤적에서 증류한 전략 검색) / **Meta-Harness**(오프라인 학습 분할로 하네스 코드 탐색 후 배포 †) / **Harness Scaling**(인스턴스마다 추가 추론 예산으로 하네스 수정, 상태 미전달) |

[\[1\]](#ref1){:.cite} [\[2\]](#ref2){:.cite}

<div class="callout callout-warn" markdown="1">
**비교 시 주의.** Meta-Harness(†)는 **별도 학습 과제로 미리 최적화**된 오프라인 방법이라 출발선이 다르다. 그리고 Harness²의 편집기(Opus 4.8)는 실행기(GLM-5, Gemini 3.5 Flash)보다 강한 모델이다. 이 두 번째 우려는 §8의 "같은 모델이 실행기·편집기" 실험이 부분적으로 답한다.
</div>

---

## 7. 결과 — 숫자를 읽는 법 {#sec7}

### 7.1 WorkBuddy-Bench (평균 점수, 3회 평균)

| 실행기 | 하네스 | Base | ReasoningBank | Meta-Harness† | Harness Scaling | **Harness² (k=1)** | +Recursion (k=5) |
|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash | OpenCode | 72.4 | 73.4 | 76.4 | 75.3 | **77.5** | +3.3 |
| Gemini 3.5 Flash | Codex | 74.5 | 72.5 | 73.3 | 73.8 | **77.5** | +2.9 |
| GLM-5 | OpenCode | 64.2 | 65.6 | 69.7 | 67.8 | **75.7** | +3.9 |
| GLM-5 | Codex | 64.4 | 64.1 | 74.2 | 62.9 | **75.3** | +3.0 |

Harness² 1단계의 과제당 스텝 수는 대체로 Base보다 **적다**(예: Gemini/OpenCode 평균 25.4 → 21.9). 점수가 더 많은 실행으로 산 결과가 아니라는 뜻이다. [\[1\]](#ref1){:.cite}

### 7.2 JobBench · LAB

| 실행기 | 하네스 | JobBench Base → H² (k=5 추가) | LAB Partial Base → H² (k=5 추가) |
|---|---|---|---|
| Gemini 3.5 Flash | OpenCode | 31.5 → **36.0** (+3.0) | 79.9 → **81.9** (+2.6) |
| Gemini 3.5 Flash | Codex | 33.9 → **35.3** (+4.2) | 71.6 → 75.6 (+2.9) · *Meta-Harness 76.5가 최고* |
| GLM-5 | OpenCode | 20.6 → **24.2** (+4.2) | 59.6 → **71.4** (+6.7) |
| GLM-5 | Codex | 23.6 → **24.8** (+3.1) | 58.1 → **65.9** (+4.8) |

[\[1\]](#ref1){:.cite}

### 7.3 저자들의 주요 관찰

- **모든 설정에서 1단계가 개선**: 12개 벤치마크–설정 쌍 전부에서 Base보다 높다. 최대 개선폭은 GLM-5/OpenCode의 WorkBuddy-Bench **+11.5**와 LAB Partial **+11.8%p**.
- **비교군은 불안정**: ReasoningBank는 코딩 과제에서 Base보다 최대 **6.6점 낮고**, Harness Scaling은 12쌍 중 **7쌍에서 Base 미만**.
- **약한 실행기가 더 많이 얻는다**: WorkBuddy-Bench에서 GLM-5 + Harness²(75.7/75.3)가 **원래 하네스의 Gemini(72.4/74.5)를 앞선다**.

> "A weaker model with an improved harness can thus outperform a stronger one with its original harness." — Harness² §3.2 [\[1\]](#ref1){:.cite}

- **재귀가 하네스 간 격차를 항상 닫지는 않는다**: JobBench에서는 OpenCode–Codex 격차가 0.5까지 줄었지만, WorkBuddy-Bench GLM-5는 0.2 → 1.3으로 오히려 벌어졌다.

---

## 8. 분석 — 예산·비용·어블레이션·전이·같은 모델 편집 {#sec8}

### 8.1 예산 k를 늘리면

WB-code·WB-office에서 k=1→5로 늘릴 때 병렬·순차 재귀 **모두 단조 증가**한다. 병렬 재귀는 Code 76.5 → **80.8**, Office 79.5 → **83.4**. 반면 ReasoningBank는 요동치고 Harness Scaling은 k=2→3에서 두 도메인 모두 후퇴했다. **k=2의 Harness²(두 형태 모두)가 k=5의 모든 비교군을 이긴다.** k=5에서는 병렬이 순차보다 높지만, Code k=2에서는 순차가 더 높았다. [\[1\]](#ref1){:.cite}

### 8.2 계산량–성능

최종 산출물 제출 전까지 쓴 **모든 토큰(실행 + 개선)** 을 세었을 때 Harness² 두 설정이 경험적 파레토 전선 위에 있다. Gemini/OpenCode에서 k=1→5로 늘리면 Base 대비 개선이 JobBench **4.5→7.5**, WorkBuddy-Bench **5.1→8.4**. Meta-Harness는 Harness² k=5보다 **더 많은 계산을 쓰고도 낮다**. [\[1\]](#ref1){:.cite}

### 8.3 어블레이션 (Gemini 3.5 Flash / OpenCode, k=1)

| 설정 | WorkBuddy | JobBench | 하락폭 |
|---|---|---|---|
| Harness² 전체 | 77.5 | 36.0 | — |
| w/o 라이브러리(읽지도 쓰지도 않음) | 74.4 | 34.2 | −3.1 / −1.8 |
| w/o 범위 지정(불변·도메인 대신 일반 편집기 2개) | 74.6 | 32.3 | −2.9 / **−3.7** |
| w/o 합성(증거가 더 좋은 후보 하나만 반환) | 75.9 | 34.1 | −1.6 / −1.9 |

세 요소 모두 기여하며, JobBench에서는 **범위 지정(scoping)** 이 가장 크다. [\[1\]](#ref1){:.cite}

### 8.4 하네싱 수준 재귀가 실제로 효과가 있나

- 참조 실행·탐침·라이브러리 없이 **기본 하네스를 그냥 고치게** 하면 오히려 **나빠진다**(Code 73.4→63.2, Web 69.9→65.0). "에이전트에게 하네스를 고치라고 시키기만 하면 된다"가 아니라는 강력한 반례다.
- **k=1로 쌓은 라이브러리**는 Base 수준을 회복시키고, **k=5로 쌓은 라이브러리**는 추가 탐침 없이도 Code·Web·Office에서 +0.9 / +4.4 / +5.1을 준다. 과제 수준 탐색을 많이 할수록 다음 하네싱이 좋아진다.
- **JobBench에서 쌓은 라이브러리를 WorkBuddy-Bench에 옮겨도** 1단계 정제가 +0.6 / +0.5 / +2.9 좋아진다(벤치마크 간 전이).
- 각 과제 자신의 항목을 뺀 회고적 테스트에서도 WorkBuddy +1.9, JobBench +1.7. 단, 저자들은 이것이 "나중 과제의 경험을 써서 재사용성을 평가한 것"이지 **온라인 적응 자체는 아니다**라고 선을 긋는다. [\[1\]](#ref1){:.cite}

### 8.5 같은 모델이 실행기이자 편집기라면

"강한 편집기 덕 아니냐"는 반론에 대한 실험이다. OpenCode, k=2에서 **5개 모델(GLM-5 ~ Claude Opus 5) 모두**가 자기 자신을 편집기로 써서 **모든 벤치마크에서 개선**됐다. Opus 5는 WorkBuddy/JobBench/LAB에서 +3.3 / +5.5 / +3.0, GLM-5는 LAB에서 **+13.7**. [\[1\]](#ref1){:.cite}

> "These results demonstrate that harness refinement need not rely on a stronger editor." — Harness² §4 [\[1\]](#ref1){:.cite}

### 8.6 사례: JobBench 과제 하나가 43.1 → 77.8이 되기까지

Gemini 3.5 Flash + OpenCode의 기본 실행은 **43.1점**. 궤적을 보니 지식 부족이 아니라 **절차 실패**였다 — 원본 파일 간 데이터를 대조하지 않았고, 쓴 산출물을 다시 열어 검증하지 않았다.

| 개입 | 내용 | 수정된 구성요소 |
|---|---|---|
| 불변 개입 | 모든 입력 목록화, 수치를 정확한 출처까지 추적, **검증 스크립트로 산출 파일을 다시 열어 확인** | 가드레일 + 스크립트 |
| 도메인 개입 | 일정·장소·인력·예산 파일 **대조 절차 스킬**, 특정 숫자 형식 처리용 도구 안내 | 스킬 + 도구 안내 |

합성기는 두 개입의 **편집 4개를 모두 유지**했고, 재실행은 수치를 교차 확인하고 메모의 빠진 절을 복원해 **77.8점**이 됐다. [\[1\]](#ref1){:.cite}

---

## 9. 계보 — Meta-Harness부터 Harness-Zero까지 {#sec9}

Harness²는 2026년에 폭발한 "하네스 최적화" 흐름의 한 가지다. 논문 부록 A의 비교 축(대상·단계·라벨·스트리밍·스케일링·개선기 업데이트)을 바탕으로 정리하면 다음과 같다.

| 계열 | 대표 연구 | 언제 고치나 | 정답 신호 | 다음 과제로 넘기는 것 |
|---|---|---|---|---|
| 오프라인 하네스 탐색 | **Meta-Harness**(Lee·Khattab·Finn 등, COLM 2026), **AHE**(관측성 기반 코딩 에이전트 하네스 진화), HarnessX, DarwinX | 배포 전 | 학습 과제 점수·유닛 테스트 | 최적 하네스 1개 |
| 오프라인 + 온라인 | MemoHarness(진단 경험 은행) | 둘 다 | 라벨 있는 탐색 | 경험 은행 |
| 과제별 테스트 타임 | Recursive Harness Self-Improvement, **Harness Scaling**(평가 재고 논문) | 배포 중, 과제마다 | 실행 피드백 | 없음(상태 미전달) |
| 배치 간 상속 | **TTHE**(test-time harness evolution) | 배포 중 | 대리 신호 | 실행 하네스 자체 |
| 학습형 편집기 | Harness-R1, JIT-Agent | 사전 학습 | 과제 보상 | 편집기 가중치 |
| **Harness²** | — | 배포 중, 과제마다 | **없음**(행동 대비) | **개선 하네스(라이브러리 + 경험)** |

[\[1\]](#ref1){:.cite} [\[3\]](#ref3){:.cite} [\[4\]](#ref4){:.cite} [\[5\]](#ref5){:.cite} [\[6\]](#ref6){:.cite} [\[7\]](#ref7){:.cite}

같은 시기 주변 연구도 함께 보면 그림이 선명해진다.

- **STITCH**(UIUC): 실패 궤적에서 채굴한 **재사용 가능한 하네스 프리미티브**를 과제 정보로 골라 테스트 타임에 조립. 처음부터 하네스 코드를 생성하는 것보다 **638배 효율적**, 고정 하네스 대비 성공률 최대 **+12점**. Harness²의 "라이브러리 재사용"을 더 정형화한 방향이다. [\[9\]](#ref9){:.cite}
- **Harness-Zero**(북경대): 최적화된 하네스가 유도한 행동을 **모델 가중치로 증류**해, 배포 때 특화 하네스를 떼어 낸다. 매크로 평균 성공률 23.3% → **44.3%**(하네스를 붙인 상태의 41.7%보다도 높음), 추론 토큰 27~86% 절감. Harness²가 "하네스를 계속 키우는" 방향이라면, 이쪽은 "하네스를 모델에 흡수시키는" 방향이다. [\[10\]](#ref10){:.cite}
- **Harness Scaling for Agentic RL**(IQuest·인민대): 이름이 같지만 다른 논문. **하네스 다양성 자체를 RL의 스케일링 축**으로 삼아, 인수분해된 하네스 공간에서 학습한 정책이 미지의 블랙박스 하네스로 전이됨을 보인다. [\[11\]](#ref11){:.cite}
- **모델-하네스 적합성 평가**(상하이 AI Lab): VCR(정상 완료율), Model–Harness Fit 등 5개 지표로 "하네스는 모델과의 상호작용으로 평가해야 한다"고 주장. [\[8\]](#ref8){:.cite}

---

## 10. 한계와 실무 시사점 {#sec10}

### 10.1 저자들이 밝힌 한계 (부록 F·G)

> "Without ground-truth supervision, refinement relies on behavioral contrasts and model judgment. These signals help assess the effects of a proposed change, but remain sensitive to execution variability and shared model biases." — Harness² Appendix F [\[1\]](#ref1){:.cite}

| 한계 | 내용 |
|---|---|
| 비용 | 제안·탐침·합성마다 추가 실행과 편집기 세션이 든다. 병렬 세션은 **지연**은 줄여도 **계산량**은 줄이지 못한다. 실험은 제한된 예산 범위만 다뤘다 |
| 증거의 신뢰성 | 행동 대비는 정답을 보장하지 않고, 채택된 변경이 다른 과제로 전이된다는 보장도 없다 |
| 라이브러리 관리 | 현재는 단순 인덱스. 커지면 중복 통합, 낡은 경험 수정, 검색 정교화가 필요(향후 과제) |
| 고정된 재귀 예산 | 형태와 k를 미리 정한다. 난이도·경험 관련성에 따라 적응적으로 배분하거나 새 증거가 없으면 멈추는 것은 향후 과제 |

저장소 README는 실무 경고도 단다 — 모델 기반 실행은 API 비용이 들므로 작은 과제 선택으로 시작할 것, 실행기 네트워크 접근은 무제한이고 Codex는 샌드박스를 끈 채 돈다는 것, 평가 전에 벤치마크 정답 호스트를 차단할 것. 코드는 Apache-2.0이다. [\[2\]](#ref2){:.cite}

### 10.2 이 블로그의 독해 — 실무에 가져갈 것

1. **"하네스를 고쳐 줘"만으로는 오히려 나빠진다.** 참조 실행, 같은 조건의 탐침, 대비 근거 없이 직접 고치면 Code 73.4 → 63.2였다. 자동 하네스 편집을 붙인다면 **비교 실행(A/B on the same task)** 은 필수다.
2. **편집을 두 범위로 나눠 제안하라.** "범용 에이전트 결함"과 "이 도메인의 절차"를 분리한 것이 어블레이션에서 가장 큰 기여(JobBench −3.7) 중 하나였다.
3. **넘길 것은 하네스가 아니라 "왜 그 하네스였는지"다.** `EXPERIENCE.md`처럼 **적용 조건·교훈·근거**를 실행 가능한 구성요소와 함께 저장하라. 매 과제는 깨끗한 기본 하네스에서 시작하라.
4. **절차적 실패는 하네스로, 지식 부족은 스킬·메모리로.** 사례 연구의 43.1 → 77.8은 지식이 아니라 "대조하지 않음, 다시 열어 보지 않음"이라는 절차 결함을 가드레일·스크립트로 고친 결과였다.
5. **숫자의 맥락**: 편집기 기본값이 프런티어 모델이고, 개선 이득에는 그만큼의 추가 토큰이 든다. 다만 같은 모델로 편집해도 이득이 남는다는 점, k=1에서도 스텝 수가 오히려 줄었다는 점은 고무적이다.

---

## 11. 참고문헌 {#sec11}

> 본문의 `[N]`을 누르면 해당 항목으로 이동한다. 모든 수치는 1차 출처(논문 본문·저장소 문서)에서 직접 확인했다.

**핵심 논문 · 코드**

<span id="ref1"></span>**[1]** Harness²: Recursive Agent Harnessing for an Open World — Ruiyao Xu, Yanfei Chen, … Chen-Yu Lee, Tomas Pfister (Google Cloud AI Research, Northwestern University), arXiv:2610.14224, 2026-10 · [https://arxiv.org/abs/2610.14224](https://arxiv.org/abs/2610.14224) — 두 층 재귀(Propose–Probe–Compose 과제 수준 + 개선 하네스 라이브러리), 3개 벤치마크·4개 설정 실험, 어블레이션·전이·한계.

<span id="ref2"></span>**[2]** google-research/harness2 (README, docs/BENCHMARKS.md) — Google Research GitHub, 2026 · [https://github.com/google-research/harness2](https://github.com/google-research/harness2) — 8개 편집 구성요소, `--k`/`--mode parallel|sequential` 실행법, 벤치마크 어댑터의 정답 차단 방식, Apache-2.0, 비용·보안 경고.


**비교군 · 선행 하네스 최적화**

<span id="ref3"></span>**[3]** Meta-Harness: End-to-End Optimization of Model Harnesses — Y. Lee, R. S. Nair, Q. Zhang, K. Lee, O. Khattab, C. Finn, COLM 2026 · [https://arxiv.org/abs/2603.28052](https://arxiv.org/abs/2603.28052) — 학습 분할에서 하네스 코드를 오프라인 탐색해 최적 하네스를 배포하는 대표 오프라인 방법(Harness²의 † 비교군).

<span id="ref4"></span>**[4]** Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses — J. Lin et al., arXiv:2604.25850, 2026 · [https://arxiv.org/abs/2604.25850](https://arxiv.org/abs/2604.25850) — 하네스를 파일 단위 구성요소로 분해. Harness²가 이 분해에 플러그인을 더해 8개로 확장.

<span id="ref5"></span>**[5]** Rethinking the Evaluation of Harness Evolution for Agents (Harness Scaling 비교군) — Y. Wang et al., COLM 2026 Lifelong Agents Workshop, arXiv:2607.12227 · [https://arxiv.org/abs/2607.12227](https://arxiv.org/abs/2607.12227) — 인스턴스마다 추가 추론 예산으로 하네스를 수정, 상태는 넘기지 않음.

<span id="ref6"></span>**[6]** ReasoningBank: Scaling Agent Self-Evolving with Reasoning Memory — S. Ouyang et al. (Google), ICLR 2026 · [https://arxiv.org/abs/2509.25140](https://arxiv.org/abs/2509.25140) — 하네스는 고정하고 과거 궤적에서 증류한 추론 전략을 검색해 주입하는 메모리 방법(비교군).

<span id="ref7"></span>**[7]** TTHE: Test-Time Harness Evolution — J. Nie et al., arXiv:2607.08124, 2026 · [https://arxiv.org/abs/2607.08124](https://arxiv.org/abs/2607.08124) — 라벨 없는 배치에 걸쳐 진화하는 실행 하네스를 들고 가는 방식(Harness²가 차별점으로 지목).

**주변 연구**

<span id="ref8"></span>**[8]** When Agents Fail: Model or Harness — Who's to Blame? — Shao Zhang et al. (Shanghai AI Lab), arXiv:2610.32483, 2026-10 · [https://arxiv.org/abs/2610.32483](https://arxiv.org/abs/2610.32483) — 4개 하네스 × 4개 모델, 111개 설정·52,168 궤적. 하네스 순위가 모델·벤치마크에 따라 바뀜.

<span id="ref9"></span>**[9]** Composing Task-specific Agent Harnesses at Test Time with Reusable Primitives (STITCH) — Peng Kuang et al. (UIUC), arXiv:2609.38912, 2026-09 · [https://arxiv.org/abs/2609.38912](https://arxiv.org/abs/2609.38912) — 실패 궤적에서 채굴한 하네스 프리미티브를 테스트 타임에 조립, 최대 +12점, 처음부터 생성 대비 638배 효율.

<span id="ref10"></span>**[10]** Harness-Zero: Harness Distillation via Agent-as-Harness — Haoran Ye et al. (Peking University), arXiv:2609.24974, 2026-09 · [https://arxiv.org/abs/2609.24974](https://arxiv.org/abs/2609.24974) — 최적화 하네스의 행동을 가중치로 증류, 23.3%→44.3%, 토큰 27~86% 절감.

<span id="ref11"></span>**[11]** Harness Scaling for Generalizable Agentic Reinforcement Learning — Fei Bai et al. (IQuest Research, Renmin University), arXiv:2610.29458, 2026-10 · [https://arxiv.org/abs/2610.29458](https://arxiv.org/abs/2610.29458) — 하네스 다양성을 에이전트 RL의 스케일링 축으로, 미지의 블랙박스 하네스로 전이.

---

## 12. 학습 퀴즈 {#sec12}

**Q1.** Harness²에서 "실행 하네스"와 "개선 하네스"는 각각 무엇이고, 다음 과제로 넘어가는 것은 어느 쪽인가?

<details markdown="1"><summary>정답</summary>

실행 하네스는 과제를 수행하는 8개 구성요소(프롬프트·가드레일·메모리·스킬·도구 안내·스크립트·서브에이전트·플러그인)이고, 개선 하네스는 그것을 고치는 편집기를 이끄는 하네스(핵심은 라이브러리)다. 다음 과제로는 **개선 하네스만** 진화한 채 넘어가고, 실행 하네스는 매 과제 공통 초기 하네스 𝓗₀에서 다시 시작한다. 과거 하네스는 라이브러리를 통해 **선택적으로 재사용**될 뿐 자동 상속되지 않는다.
</details>

**Q2.** 정답·검증기가 없는데 어떻게 편집을 채택하는가? 그 신호의 한계는?

<details markdown="1"><summary>정답</summary>

같은 과제를 같은 모델·환경 설정으로 참조 하네스와 후보 하네스로 각각 실행해, 궤적·산출물의 **행동 대비**(겨냥한 결함이 줄었나, 그대로인가, 회귀가 생겼나)를 근거로 합성한다. 저자들은 이것이 정답 판정이 아니라 합성의 근거이며, **실행 확률성과 모델 공통 편향** 때문에 신뢰도에 한계가 있다고 명시한다.
</details>

**Q3.** "라이브러리·참조 실행·탐침 없이 편집기에게 기본 하네스를 바로 고치게 하면" 어떤 결과가 나왔나? 여기서 얻을 실무 교훈은?

<details markdown="1"><summary>정답</summary>

오히려 **나빠졌다**(WB-Code 73.4→63.2, Web 69.9→65.0). 자동 하네스 편집은 같은 과제에서의 비교 실행과 증거 기반 합성 없이는 해롭다. k=1로 쌓은 라이브러리가 Base 수준을 회복시키고, k=5 라이브러리는 추가 탐침 없이도 이득을 준다.
</details>

**Q4.** 어블레이션에서 JobBench 점수를 가장 크게 떨어뜨린 제거 항목은 무엇이고, 그 요소는 무엇을 하는가?

<details markdown="1"><summary>정답</summary>

**범위 지정(scoping)** 제거(36.0→32.3, −3.7). 후보를 "도메인을 가리지 않는 에이전트 결함(불변)"과 "현재 도메인 지식·절차(도메인 특화)"라는 서로 다른 범위로 궤적을 읽어 제안하게 하는 장치다. 일반 편집기 2개로 바꾸면 같은 수의 후보·같은 예산이어도 성능이 떨어진다.
</details>

**Q5.** "강한 편집기(Opus 4.8) 덕분 아니냐"는 반론에 논문은 어떻게 답했나?

<details markdown="1"><summary>정답</summary>

OpenCode, k=2에서 실행기와 편집기를 **같은 모델**로 맞춘 실험에서 GLM-5부터 Claude Opus 5까지 5개 모델 모두 모든 벤치마크에서 개선됐다(Opus 5: +3.3/+5.5/+3.0, GLM-5 LAB +13.7). 저자들은 하네스 정제가 더 강한 편집기에 의존하지 않는다고 결론짓는다. 다만 본표의 수치 자체는 Opus 4.8 편집기 기준이라는 점은 별개로 기억해야 한다.
</details>
