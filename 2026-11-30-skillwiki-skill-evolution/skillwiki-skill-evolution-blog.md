---
layout: default
title: "SkillWiki와 스킬 진화 연구 지형도: 에이전트 스킬을 '온라인으로' 만들고·고치고·버리는 법 (2026)"
date: 2026-11-30
categories: [research, agents]
tags: [agent-skills, skill-md, skillwiki, wikiskill, skill-v, selfevoskill, ease, skillrl, skillsvote, skill-library, lifecycle, self-evolving-agents]
---

# SkillWiki와 스킬 진화 연구 지형도

<div class="doc-hero" markdown="1">
**이 글이 답하려는 질문** — `SKILL.md` 기반 에이전트 스킬이 표준이 되자, 질문이 "스킬을 어떻게 쓰나"에서 **"스킬 라이브러리를 시간에 따라 어떻게 키우고, 고치고, 버리나"** 로 옮겨 갔다. 하얼빈공대·텐센트의 **SkillWiki**(arXiv 2606.16523)는 이 문제를 "위키피디아·GitHub 같은 **인프라**가 스킬에는 없다"는 관점에서 푼다. SkillWiki는 무엇을 하고, 비슷한 문제를 푸는 연구들(WikiSkill, Skill-V, SelfEvoSkill, EASE, SkillRL, SkillsVote …)은 **언제, 무슨 신호로, 무엇을** 고치는가.

**3줄 요약**
1. **SkillWiki**는 알고리즘이라기보다 **스킬 거버넌스 인프라**다. 지식(궤적·문서·API 명세·스크립트·과거 스킬)과 스킬을 **분리 저장**하고, 스킬을 **8단계 수명주기(S0 Raw → S7 Archived)** 를 가진 자산으로 다루며, 모든 변경을 **Git식 스냅숏·구조화 diff·리뷰·릴리스**로 통과시키고, **출처 그래프(provenance graph)** 로 "이 스킬이 어떤 근거에서 왔는지"를 추적한다. 논문 평가는 데모 수준(125개 아티팩트 중 99개 스킬화)이다.
2. 스킬 진화 연구는 **"무엇이 업데이트를 촉발하고(trigger), 무엇이 그것을 승인하나(verifier)"** 로 갈린다. 과제 보상·검증 분할 점수(SkillOpt, WikiSkill, EvoSkill) / 계약·리플레이 회귀 검사(Skill-V) / **정답 없이 스킬 유무 쌍 실행 비교**(SelfEvoSkill) / 실행기 행동에 맞춘 **RL 큐레이터**(EASE) / 정책과 **함께 진화**(SkillRL, SLIM) / 사용 통계 기반 **건강도·거버넌스**(SkillWiki, SkillsVote).
3. 2026 서베이(124편)의 결론이 실무 지침이다 — **승인(admission)과 수리(repair)가 반복적으로 중요하고, 검증기 품질이 성패를 가르며, 평평한 검색은 스킬이 수십~수백 개만 돼도 성능이 꺾인다.** "많이 쌓기"보다 "**걸러서 넣고, 고치고, 지우기**"가 핵심이다.
</div>

<div class="toc" markdown="1">
<span class="toc-title">목차</span>
1. [배경 — 왜 "스킬 라이브러리 관리"가 문제인가](#sec1)
2. [SkillWiki — 스킬을 위한 위키피디아 + GitHub](#sec2)
3. [SkillWiki의 평가와 한계](#sec3)
4. [공통 언어 — 6가지 "스킬", 8단계 수명주기, 10가지 연산자](#sec4)
5. [연구 지형 ① 지식층을 따로 두는 계열 — WikiSkill](#sec5)
6. [연구 지형 ② 검증·승인을 엄격히 하는 계열 — Skill-V, SkillFoundry](#sec6)
7. [연구 지형 ③ 정답 없이 고치는 계열 — SelfEvoSkill](#sec7)
8. [연구 지형 ④ 학습으로 큐레이션하는 계열 — EASE, SkillRL, SLIM](#sec8)
9. [연구 지형 ⑤ 거버넌스·생태계 계열 — SkillsVote, MUSE-Autoskill](#sec9)
10. [한눈에 비교 + 실무 설계 지침](#sec10)
11. [참고문헌](#sec11)
12. [학습 퀴즈](#sec12)
</div>

---

## 1. 배경 — 왜 "스킬 라이브러리 관리"가 문제인가 {#sec1}

에이전트 스킬은 모델 밖에 저장되는 **재사용 가능한 절차**다. 2026년 서베이는 이렇게 정의한다.

> "These reusable procedures are often called skills: they may be code functions, natural-language instructions, SKILL.md packages, workflow graphs, or learned adapters that a future agent can retrieve and invoke." — Dynamic Agent Skills survey, Abstract [\[9\]](#ref9){:.cite}

스킬이 효과가 있다는 것은 이미 측정됐다. **SkillsBench**(87개 과제, 8개 도메인, 18개 모델–하네스 설정)에서 큐레이션된 스킬은 평균 통과율을 33.9% → **50.5%**(+16.6%p)로 올렸고, **모듈 3개 이하의 집중된 스킬이 큰·망라형 번들보다 나았다.** [\[12\]](#ref12){:.cite} 문제는 그다음이다.

- 스킬을 **사람이 쓰면** 비싸고, 사람과 모델의 인지 차이로 오히려 성능을 떨어뜨리기도 한다. [\[13\]](#ref13){:.cite}
- 스킬을 **에이전트가 경험에서 자동으로 만들면** 라이브러리가 빠르게 커지고, 중복·낡은 것·잘못된 것이 섞인다.
- 스킬이 많아지면 **고르기가 어려워진다**. 서베이에 따르면 평평한(flat) 검색은 **수십~수백 개** 수준에서 이미 성능이 꺾인다. [\[9\]](#ref9){:.cite}

> "adding skills eventually adds distractors faster than utility." — Dynamic Agent Skills survey §2 [\[9\]](#ref9){:.cite}

그래서 연구 초점이 "스킬 획득"에서 **"스킬 라이브러리의 시간적 변화 관리"**, 즉 **온라인 스킬 업데이트·관리**로 옮겨 왔다. 이 블로그의 [SkillOpt 리뷰](../research/2026-05-27-skillopt-self-evolving-agent-skills/skillopt-self-evolving-agent-skills-blog)가 "스킬을 딥러닝처럼 훈련"하는 한 갈래였다면, 이 글은 그 주변 전체 지형을 그린다.

---

## 2. SkillWiki — 스킬을 위한 위키피디아 + GitHub {#sec2}

### 2.1 문제 설정

> "While knowledge is managed through Wikipedia and software through GitHub, agent skills still lack an infrastructure for large-scale production, governance, and evolution." — SkillWiki Abstract [\[1\]](#ref1){:.cite}

저자들(하얼빈공대·텐센트·NTU)의 주장은 기존 연구가 획득·메모리·진화 중 **한 단계만** 최적화하거나 스킬을 **개별 에이전트의 능력 부품**으로만 본다는 것이다. 스킬이 늘어나면 스킬–도구–원천 지식 간의 관계가 복잡해지고, 문제는 "스킬 하나를 잘 만드는 것"에서 **"계속 커지는 스킬 생태계를 조직·추적·거버넌스하는 것"** 으로 바뀐다. [\[1\]](#ref1){:.cite}

### 2.2 두 개의 워크플로

```mermaid
flowchart LR
  subgraph K["지식층 (원본 보존, 장기 자산)"]
    k1["궤적"]
    k2["문서"]
    k3["API 명세"]
    k4["스크립트"]
    k5["과거 스킬"]
    k6["실행 기록"]
  end
  subgraph P["① 지식 기반 생산 워크플로"]
    e["재사용 가능한 액션·워크플로·<br/>운영 패턴 추출"] --> s["구조화된 스킬 자산<br/>(+ 근거 링크)"]
  end
  subgraph G["② 거버넌스 워크플로"]
    c["후보 변경"] --> snap["스냅숏"] --> diff["구조화 diff<br/>(인터페이스·구현·의존성·평가계약)"] --> rev["리뷰<br/>(메타 스킬·자기관리 에이전트,<br/>사용자 개입 우선)"] --> rel["릴리스"]
  end
  K --> P --> G
  G --> RUN["에이전트 실행"]
  RUN -- "사용 통계·실패 패턴·<br/>반성 메모리" --> H["건강도 평가"]
  H -- "열화·환경 변화·반복 실패 →<br/>유지보수 제안" --> c
  RUN -. "새 실행 기록" .-> K
  s --- PG[("스킬 출처 그래프<br/>(지식·스킬·실행·검증·버전·의존)")]
```

**① 지식 기반 생산.** 핵심 설계는 **지식층과 스킬층의 분리**다. 원본 지식은 수정·대체하지 않고 장기 자산으로 보존하며, 스킬은 거기서 **계속 다시 파생**된다. 문서·궤적을 바로 프롬프트로 바꾸지 않고, 재사용 가능한 액션·워크플로·운영 패턴을 추출해 구조화된 능력 표현으로 정리한다. 원본은 증거로서 스킬과 **명시적으로 연결된 채** 남는다. [\[1\]](#ref1){:.cite}

**스킬의 데이터 모델** — SkillWiki에서 스킬은 프롬프트 템플릿이나 도구 래퍼가 아니라 **수명주기를 아는 능력 자산**이다.

> "Each skill encapsulates its identity, classification, lifecycle state, interface specification, implementation, evaluation contract, provenance information, graph relations, and runtime metrics." — SkillWiki §2.2 [\[1\]](#ref1){:.cite}

| 필드 | 의미 |
|---|---|
| identity · classification | 식별자, 계층 분류(아래) |
| lifecycle state | S0–S7 중 현재 상태 |
| interface specification | 입력·출력 계약 |
| implementation | 실제 절차·코드 |
| **evaluation contract** | 무엇을 만족하면 "검증됨"인지(사후조건) |
| **provenance** | 어떤 지식에서 왔는지 |
| graph relations | `depends_on`, `composes_with`, `evolved_from`, `replaces` 등 타입 있는 간선 [\[2\]](#ref2){:.cite} |
| runtime metrics | 실행 수, 성공률, 지연, 실패 패턴 |

**계층 분류**는 세 층이다 — **원자(atomic)** 스킬(기본 동작), **기능(functional)** 스킬(재사용 가능한 과제 능력), **전략(strategic)** 스킬(상위 계획·조율). [\[1\]](#ref1){:.cite}

### 2.3 8단계 수명주기

| 상태 | 이름 | 의미 (저장소 README 기준) |
|:---:|---|---|
| S0 | Raw (Raw Experience) | 수집된 원자료, 아직 추출 전 |
| S1 | Candidate | 추출된 스킬 후보, 리뷰 대기 |
| S2 | Draft | 스키마로 정형화, 검증 대기 |
| S3 | Verified | 자동 사후조건 검사 통과 |
| S4 | Released | 프로덕션 에이전트 사용 승인 |
| S5 | Degraded | 성공률이 건강 임계값 아래로 하락 |
| S6 | Deprecated | 대체되었거나 퇴역 |
| S7 | Archived | 읽기 전용 역사 기록 |

[\[1\]](#ref1){:.cite} [\[2\]](#ref2){:.cite}

<div class="callout callout-key" markdown="1">
**포인트는 S5 Degraded다.** 대부분의 스킬 진화 연구는 "추가"와 "수정"만 다룬다. SkillWiki는 **릴리스된 스킬이 나빠지는 상태**를 1급 상태로 두고, 거기서 수리·분해·교체·퇴역 제안이 자동으로 나오게 한다. 소프트웨어의 "릴리스 이후 운영"을 스킬에 가져온 셈이다.
</div>

### 2.4 거버넌스 — "덮어쓰지 않는다"

> "Unlike conventional skill repositories that directly modify or overwrite skills, SkillWiki places all skill changes under an auditable governance workflow." — SkillWiki §2.3 [\[1\]](#ref1){:.cite}

스킬 생성·수리·분해·조합·버전 업데이트는 모두 먼저 **후보 변경**으로 표현되고, 스냅숏 → 구조화 diff → 리뷰 → 릴리스를 거친다. 내부 **메타 스킬**과 **자기관리 에이전트**가 인터페이스·구현·의존성·평가 계약의 변경을 자동 식별하고 **호환성을 깨는(breaking) 수정**을 탐지한다. 기본값은 **완전 자율**이지만, 사용자는 언제든 기록을 보고 개입할 수 있고 **사용자 결정이 항상 우선**한다. [\[1\]](#ref1){:.cite}

### 2.5 진화 — 실행 피드백이 유지보수를 촉발

실행 중 수집하는 신호는 네 가지다 — ① 실행 통계(실행 수, 성공률 SR(s) = N_success / N_exec), ② 실패 증거와 반복 실패 패턴, ③ 실패·복구 시도에서 나온 **반성 메모리(reflection memory)**, ④ 상태 전이와 유지보수 제안. 이를 바탕으로 **열화·낡음·위급** 스킬을 식별하고, **정제·분해·교체·퇴역** 제안을 만들어 거버넌스 워크플로로 보낸다. [\[1\]](#ref1){:.cite}

같은 기능을 **CLI**로도 노출한다(수집·검증·거버넌스·실행·검사). 구현은 Python 백엔드(`skillwiki serve`, Git 백엔드 + 거버넌스 저장소)와 이중 언어 웹 UI이며, 라이선스는 MIT, 모델은 OpenAI 호환 엔드포인트를 사용자가 지정한다. [\[2\]](#ref2){:.cite}

---

## 3. SkillWiki의 평가와 한계 {#sec3}

### 3.1 논문(데모 트랙) 평가

| 원천 유형 | 아티팩트 | 후보 | 거버넌스 편입 |
|---|---|---|---|
| 궤적 | 25 | 24 | 24 |
| 문서 | 25 | 17 | 17 |
| API 명세 | 25 | 24 | 24 |
| 스크립트 | 25 | 18 | 18 |
| 과거 스킬 | 25 | 16 | 16 |
| **합계** | **125** | **99** | **99** |

코퍼스는 SkillsBench, WebArena, Anthropic Skills, 공개 문서·워크플로 저장소에서 큐레이션했고, 파싱·후보 생성은 **DeepSeek-V4-Flash**가 맡았다. 수명주기는 API 문서 아티팩트 하나로 S0–S7 전 구간을 통과하는 **사례 연구**로 보였다. [\[1\]](#ref1){:.cite}

### 3.2 저장소의 갱신된 평가

GitHub README는 논문 이후 확장된 평가를 싣고 있다 — 60개 과제 입력, 60개 쌍 거버넌스 상태, 12개 원천 변경 이벤트, 4,590회 모델 호출. **고정 스킬로 120/120 정답**(원자료를 그대로 줄 때 112/120), 독립적인 Git/CI 워크플로와 거버넌스 결정이 일치하고 **오승인(false accept)·상태 불일치 0건**, 12개 버전 진화 이벤트 중 11개가 성공적 수명주기 체인. [\[2\]](#ref2){:.cite}

<div class="callout callout-warn" markdown="1">
**냉정하게 읽기.** 논문 스스로 한계를 셋 적었다. ① 수만 개 규모 저장소에서의 동작은 **체계적으로 평가하지 않았다**. ② 평가는 인프라와 거버넌스 워크플로의 **동작 여부**를 잰 것이지, **다양한 에이전트 벤치마크·장기 과제에서의 하류 성능 향상**을 잰 것이 아니다. ③ 계속 진화하는 스킬 생태계의 **장기 안정성**은 열린 문제다. [\[1\]](#ref1){:.cite} 즉 SkillWiki는 "성능을 올리는 방법"이라기보다 **"스킬을 운영 자산으로 관리하는 시스템 설계도"** 로 읽는 것이 맞다.
</div>

---

## 4. 공통 언어 — 6가지 "스킬", 8단계 수명주기, 10가지 연산자 {#sec4}

다른 연구를 비교하려면 공통 어휘가 필요하다. CMU의 **Dynamic Agent Skills** 서베이(2023–2026 논문 124편 감사, OpenReview 심사)가 그 틀을 준다. [\[9\]](#ref9){:.cite}

### 4.1 "스킬"의 여섯 가지 의미

| 의미 | 실행 가능 | 수정 가능 | 이식성 | 검증 수단 | 대표 |
|---|---|---|---|---|---|
| **실행 코드** | ✓ | ✓ | 런타임 공유 시 | 유닛 테스트·검증기·환경 피드백 | Voyager, LATM, SAGE, ASI, SkillOps |
| **자연어 휴리스틱** | – | ✓ | ✓ | 하류 성공으로만 간접 | ERL, RetroAgent, EvolveR |
| **SKILL.md 패키지** | L3 코드가 붙을 때 | ✓ | ✓ | L3 코드 게이트, 루브릭 판정 | MetaClaw, Memento, Trace2Skill, AutoRefine, **SkillOpt**, MUSE-Autoskill |
| **파라메트릭** | 호환 모델에서만 | 학습으로만 | 호환 모델 | 행동 탐침 | SKILL0, LSE, SELAUR |
| 메모리/궤적 | (경계 사례) | | | | SimpleMem, CASCADE, XSkill |
| 레지스트리 검색·능력 라벨 | (경계 사례, 동적 진화에 가장 취약) | | | | SkillsVote, SkillsInjector |

SKILL.md 의미는 **점진적 공개(progressive disclosure)**: L1 메타데이터(라우팅용) → L2 지시문 → L3 코드·스키마·하위 스킬. [\[9\]](#ref9){:.cite}

### 4.2 8단계 수명주기 아키텍처

① 증거 획득 → ② 제안 → ③ **검증/승인(admission)** → ④ 저장 → ⑤ 검색/조합 → ⑥ **유지보수** → ⑦ 증류/이식 → ⑧ **거버넌스**. 서베이는 라이브러리 𝓛ₜ를 **에이전트 상태의 일부**로 보고, 𝓛ₜ → 𝓛ₜ₊₁ 전이를 **학습 규칙**, 검증을 **선택 메커니즘**, 유지보수를 **정규화**, 증류를 **통합(consolidation)** 으로 해석한다. [\[9\]](#ref9){:.cite}

> "Interaction produces evidence; evidence selects edits; edits change the library; the changed library alters the distribution of future actions through retrieval, composition, and execution." — Dynamic Agent Skills survey §1 [\[9\]](#ref9){:.cite}

### 4.3 10가지 라이브러리 연산자

| 연산자 | 의미 | 대표 |
|---|---|---|
| Add | 스킬 삽입 | Voyager, SAGE |
| Refine | 인터페이스는 두고 내용 수정 | Memento, PSN, SkillOpt, SkillGrad |
| Merge | 스킬 병합 | Trace2Skill, AutoRefine |
| Split | 한 스킬을 구성요소로 분해 | SkillX |
| Prune | 제거·격리 | Wild-Skills, ClawSafety |
| Distill | 궤적을 스킬로 압축 | CASCADE, MUSE |
| Abstract | 구체 절차를 템플릿으로 승격 | CUA-Skill, CoEvoSkills, SkillGen |
| Compose | 스킬을 연결해 복합 스킬 | SkillCraft, SkillOrchestra, HASP |
| Rewrite | 본문(+인터페이스) 재작성 | EvolveR, EmbodiSkill |
| Rerank | 내용은 두고 검색 우선순위 변경 | SkillRouter, SkillsInjector |

> "Almost no method implements all ten; the supported subset is one of the clearest taxonomic fingerprints." — survey §3 [\[9\]](#ref9){:.cite}

**트리거의 시간 척도**도 다양하다 — 스텝 단위 실패(SELAUR), 과제 단위 회고(SAGE, ERL), 주기적 유지보수(AutoRefine), 릴리스 결정(AgentDevel). 그리고 MetaClaw·SKILL0·LSE처럼 빠른 루프의 라이브러리 업데이트를 **가중치로 증류**하는 느린 루프를 더한 시스템도 있다. [\[9\]](#ref9){:.cite}

**서베이가 증거 등급과 함께 정리한 패턴**: 승인과 수리는 반복적으로 중요하다 / 스킬 인지 RL에서 검증기 품질이 결과를 크게 좌우한다 / 라이브러리가 커지면 평평한 검색은 저하된다 / 현재 벤치마크는 라이브러리 궤적, 사용–효용 격차, 안전 표면을 충분히 보고하지 않는다. [\[9\]](#ref9){:.cite}

---

## 5. 연구 지형 ① 지식층을 따로 두는 계열 — WikiSkill {#sec5}

SkillWiki와 이름이 뒤집힌 **WikiSkill**(Google Research, arXiv 2608.27454)은 "지식층 분리"라는 같은 직관을 **성능 최적화 알고리즘**으로 구현했다. [\[3\]](#ref3){:.cite}

> "the insights that guide skill development typically remain scattered across optimization histories, limiting their systematic reuse across iterations." — WikiSkill Abstract [\[3\]](#ref3){:.cite}

**3층 작업공간**

| 층 | 디렉터리 | 내용 | 특징 |
|---|---|---|---|
| Raw | `raw/` | 매 반복의 원시 실행 궤적(추론·도구 호출·출력·답) | **불변** |
| Wiki | `wiki/` | `patterns/`(실패 모드·성공 전략·우회책 마크다운), `logs.md`(진화 로그), `skill-impact.md`(검증 게이트 후 하네스가 기록) | **반복 간 리셋하지 않고 누적** |
| Skills | `skills/` | 활성 스킬. 각 디렉터리에 `SKILL.md` + **`PURPOSE.md`**(어떤 위키 패턴이 이 스킬을 만들었나) | 추론 에이전트가 읽음 |

**루프**: 추론 에이전트가 활성 스킬로 롤아웃(이때 **위키 접근은 막음**) → 위키 관리자가 궤적을 분석해 패턴·로그 갱신 → 스킬 제안자가 위키와 최신 궤적을 읽고 스킬 생성·수정 → **검증 분할에서 게이팅**, 나빠지면 **롤백**. 위키에 승인 이력이 남아 있어 **이미 거절된 개입을 다시 제안하지 않는다**. [\[3\]](#ref3){:.cite}

**결과(5개 벤치마크 평균, 3회 진화 평균)** — 모든 방법은 빈 스킬에서 시작.

| 추론 모델 | No skill | Trace2Skill | EvoSkill | SkillOpt | **WikiSkill** |
|---|---|---|---|---|---|
| Qwen-3.5-9B | 29.9 | 36.7 | 42.3 | 40.2 | **47.4** |
| Qwen-3.6-27B | 39.4 | 47.3 | 53.3 | 50.7 | **63.3** |
| Gemma-4-31B | 41.3 | 45.8 | 43.4 | 49.1 | **54.9** |
| Gemini-3.5-Flash | 49.5 | 55.6 | 56.1 | 55.9 | **68.1** |

[\[3\]](#ref3){:.cite}

흥미로운 관찰 세 가지. ① **강한 모델일수록 진화된 스킬의 이득이 크다**(Qwen 4B +12.3 → 9B +17.5 → 27B +23.9). ② **스킬이 모델 크기를 메운다** — 스킬을 단 9B(47.4)가 스킬 없는 27B(39.4)를 이긴다. ③ 다른 모델이 진화시킨 스킬이 자기 진화 스킬보다 나을 때도 있다(교차 모델 전이). 어블레이션은 **위키의 지속적 축적이 핵심**임을 확인했다. [\[3\]](#ref3){:.cite}

---

## 6. 연구 지형 ② 검증·승인을 엄격히 하는 계열 — Skill-V, SkillFoundry {#sec6}

### 6.1 Skill-V — 스킬을 "반증 가능한 계약"으로

샤먼대·콰이쇼우의 **Skill-V**(arXiv 2610.11781)는 기존 자기진화 라이브러리가 **"쌓기만 한다"** 는 점을 문제 삼는다. [\[4\]](#ref4){:.cite}

> "Reliable skill evolution therefore requires not only adding knowledge, but also testing and revising what is already stored." — Skill-V Abstract [\[4\]](#ref4){:.cite}

| 메커니즘 | 내용 |
|---|---|
| **버전 관리되는 반증 가능 계약** | 의미적 의도를 **관찰 가능한 행동 기준**에 연결. 저장된 지식을 테스트 가능하게 만든다 |
| 추가 트리거 | **과제 실패** → 새 스킬 |
| 수정 트리거 | **계약 평가와 과제 결과의 불일치** → 기존 스킬의 **적용 경계** 수정 |
| 수정 승인 | 보호된 의미 제약 유지 + **과거 리플레이 증거에서 루브릭–결과 지표 비회귀** |
| 적용 필터 | 현재 과제에 **확실히 적용 불가**로 판단된 후보를 제외 |

ALFWorld **95.3%**, WebShop **85.9%** 성공률을 성장 중심 기준선보다 **작은 라이브러리**로 달성했다. 적용성 필터는 잘못된 스킬 호출을 줄였다. [\[4\]](#ref4){:.cite}

### 6.2 SkillFoundry — 과학 자원에서 "테스트 딸린" 스킬 채굴

CMU의 **SkillFoundry**(arXiv 2604.03964)는 저장소·API·스크립트·노트북·문서·논문에 흩어진 과학 절차 지식을 **검증된 스킬 패키지**(범위, 입출력, 실행 단계, 환경 가정, 출처, **테스트**)로 바꾼다. 도메인을 **지식 트리**로 조직해 가치 높은 가지에서 자원을 채굴하고, 폐루프 검증으로 라이브러리를 **확장·수리·병합·가지치기**한다. 채굴한 스킬의 **71.1%가 기존 라이브러리(SkillHub, SkillSMP)와 다르며**, MoSciBench 6개 중 5개 데이터셋에서 코딩 에이전트를 개선했다. [\[5\]](#ref5){:.cite} SkillWiki의 "이종 지식 → 스킬" 파이프라인을 **과학 도메인 + 테스트 기반 승인**으로 특화한 사례다.

---

## 7. 연구 지형 ③ 정답 없이 고치는 계열 — SelfEvoSkill {#sec7}

실제 배포에서는 과제 보상도, 검증 분할도 없는 경우가 많다. 중국과학원 ICT·알리바바 통이랩의 **SelfEvoSkill**(arXiv 2606.14239)은 이 조건을 정면으로 다룬다. [\[6\]](#ref6){:.cite}

> "a single run reflects the combined effects of the agent, task, and workspace, making the skill's contribution difficult to isolate. Comparing executions with and without the skill, while holding these factors fixed, provides evidence about how the skill changes behavior." — SelfEvoSkill Abstract [\[6\]](#ref6){:.cite}

- **짝 실행 감사(paired execution audit)**: 에이전트·과제·작업공간을 고정하고 **스킬 있음/없음**을 비교한다. 행동 차이를 **관련 스킬 문단**에 연결해, 그 문단만 반복 수정·재평가한다.
- **제약 검사**: 과제의 명시적 요구사항에서 **한 번만** 도출한 검사로, 수정이 과제 제약을 어기지 않게 한다.
- **결과**: 8개 전문 도메인 89개 컨테이너 과제, 같은 best-of-two 예산에서 평균 과제 보상 **73.9%** — 스킬 없음 대비 **+33.0%p**, 벤치마크의 **큐레이션된 스킬 대비 +17.2%p**. 스킬 진화는 과제 보상도 검증기 출력도 받지 않았다.
- **어블레이션**: 짝(있음/없음) 대신 "스킬 있음 두 번"을 비교하면 −4.6%p, 수정을 1회로 제한하면 −9.0%p.

[\[6\]](#ref6){:.cite}

<div class="callout callout-key" markdown="1">
**Harness²와 같은 발상.** 같은 해 Google의 Harness²도 "정답 없이, 같은 과제를 같은 조건에서 돌린 실행의 **행동 대비**"로 하네스 편집을 고른다. 스킬(하네스의 한 구성요소)에서든 하네스 전체에서든, **통제된 비교 실행**이 보상 신호의 대체재로 자리 잡고 있다. (→ 함께 발행한 [Harness² 해부](../2026-11-30-harness-squared/harness-squared-blog) 참고)
</div>

---

## 8. 연구 지형 ④ 학습으로 큐레이션하는 계열 — EASE, SkillRL, SLIM {#sec8}

### 8.1 EASE — 실행기마다 다른 큐레이션

뉴욕대의 **EASE**(arXiv 2609.36746)는 **"좋은 스킬 큐레이션은 실행기(executor) 모델에 따라 다르다"** 는 것을 보였다. 특정 실행기로 학습한 큐레이터는 **자기 학습 실행기와 짝지을 때만 최고**이고, 다른 실행기에서는 체계적으로 저하된다. [\[7\]](#ref7){:.cite}

- **온라인 행동 프로필**: 최근 실행 패턴을 요약해 큐레이터에 조건으로 준다.
- 큐레이터가 현재 궤적 + 검색된 스킬 + 프로필을 보고 저장소에 **추가·수정·삭제**를 결정.
- 여러 고정 실행기에 걸쳐 **하나의 큐레이터를 RL로 공동 학습**, 검색 인지·행동 인지 **시간적 귀속(temporal attribution)** 으로 하류 영향이 관찰되는 큐레이션 행동에 최적화를 집중.
- ALFWorld·ScienceWorld·WebShop, Qwen3-8B/32B·GPT-OSS-120B와 **미학습 실행기**(Kimi K2.6, DeepSeek V4 Flash, Gemini 3.5 Flash)에서 실행기별 파인튜닝 없이 기준선 대비 우세. 스킬 수 **34.5~41.0% 감소**, 검색 **36.3~38.7%**·편집 효용 **51.8~60.0% 향상**, 배포 시 추론 토큰 **9.1~14.5% 절감**.

[\[7\]](#ref7){:.cite}

### 8.2 SkillRL — 스킬 라이브러리와 정책의 공진화

UNC의 **SkillRL**(arXiv 2602.08234)은 원시 궤적을 그대로 메모리에 쌓는 방식이 **중복과 노이즈**로 일반화를 막는다고 보고, 경험 기반 증류로 **계층적 스킬 라이브러리 SkillBank**를 만들고, 일반·과제 특화 휴리스틱의 적응적 검색, 그리고 **RL 중 정책과 라이브러리가 함께 진화**하는 재귀적 진화를 결합했다. ALFWorld·WebShop·검색 증강 과제 7종에서 강한 기준선 대비 **15.3% 이상** 우세. [\[8\]](#ref8){:.cite}

### 8.3 SLIM — "활성 스킬 집합"은 단조롭지 않다

**SLIM**(arXiv 2605.10923)은 스킬 기반 RL이 흔히 가정하는 두 극단 — 스킬이 계속 쌓이거나, 결국 정책에 내재화되어 **스킬 0개로 추론** — 을 모두 비판한다. 파라메트릭 용량은 한정되고 스킬별 한계 기여가 고르지 않으니, **최적 활성 스킬 집합은 비단조적이고 과제·단계에 따라 다르다**는 것이다. 그래서 **leave-one-skill-out 검증**으로 각 활성 스킬의 한계 외부 기여를 추정해 정책 진화에 맞춰 활성 집합을 갱신한다. [\[10\]](#ref10){:.cite}

---

## 9. 연구 지형 ⑤ 거버넌스·생태계 계열 — SkillsVote, MUSE-Autoskill {#sec9}

- **SkillsVote**(arXiv 2605.18401): 열린 스킬 생태계에는 중복·불균일·환경 민감 스킬이 넘치고, **무분별한 업데이트는 미래 컨텍스트를 오염**시킨다고 본다. **백만 규모 오픈소스 스킬 코퍼스**를 환경 요구·품질·검증 가능성으로 프로파일링하고, 실행 전에는 구조화된 스킬 폴더에 대한 에이전트식 검색, 실행 후에는 궤적을 **스킬에 연결된 하위 과제로 분해해 귀속(attribution)** 하는 수집–추천–귀속–진화 거버넌스를 제안한다. [\[11\]](#ref11){:.cite}
- **MUSE-Autoskill**(arXiv 2605.27366): 생성·메모리·관리·평가·정제의 통합 수명주기. SkillsBench의 성공적으로 커버된 부분집합에서 **자체 생성 스킬이 사람이 쓴 스킬을 앞섰다**(85.24% vs 81.17%). [\[14\]](#ref14){:.cite}
- **CoEvoSkills**(arXiv 2604.01687): 도구는 단일 함수지만 스킬은 **상호의존 다중 파일 번들**이라 도구용 자기진화 기법이 그대로 통하지 않는다며, **공진화 검증**으로 복잡한 다중 파일 스킬 패키지를 자율 구성. [\[13\]](#ref13){:.cite}
- **AutoSkill**(arXiv 2603.01145): 사용자가 반복해서 표현하는 선호(환각 줄이기, 기관 작성 규칙 등)를 대화 궤적에서 스킬로 추출·유지·주입하는 **모델 비종속 플러그인 층**. [\[15\]](#ref15){:.cite}

평가 쪽에서는 **SkillFlow**(166과제·20개 계열)가 "스킬 없이 시작 → 계열 내 과제를 순차로 풀며 궤적·루브릭 기반 **스킬 패치**로 교훈을 외재화 → 갱신된 라이브러리를 들고 다음으로"라는 **에이전트 평생학습 프로토콜**을 표준화하려 한다. [\[16\]](#ref16){:.cite}

---

## 10. 한눈에 비교 + 실무 설계 지침 {#sec10}

### 10.1 비교표

| 연구 | 주 관심 | 업데이트 트리거 | 승인/검증 신호 | 지원 연산자(주요) | 저장 단위 |
|---|---|---|---|---|---|
| **SkillWiki** | 생산·거버넌스 인프라 | 새 지식 유입, 건강도 하락(S5), 반복 실패 | 사후조건 검사 + 스냅숏·diff·리뷰(사람 우선) | Add, Refine, Split, Compose, Prune, Rewrite | 수명주기 자산 + 출처 그래프 |
| **WikiSkill** | 지식 누적형 진화 | 반복(iteration) 단위 | 검증 분할 점수 게이트 + 롤백 | Add, Refine | SKILL.md + PURPOSE.md + wiki |
| **Skill-V** | 신뢰성 | 과제 실패 / 계약–결과 불일치 | 의미 제약 유지 + 리플레이 비회귀 | Add, Refine(경계), Rerank(적용 필터) | 버전 관리 계약 |
| **SkillFoundry** | 과학 도메인 채굴 | 지식 트리 확장 | 패키지 테스트 | Add, Refine, Merge, Prune | 테스트 딸린 패키지 |
| **SelfEvoSkill** | 보상 없는 수정 | 과제 적응 시 | **스킬 있음/없음 짝 실행** 행동 차이 + 요구사항 검사 | Refine | SKILL.md 문단 |
| **EASE** | 실행기 적응 큐레이션 | 매 궤적 | RL(시간적 귀속) | Add, Refine, Prune | 저장소 |
| **SkillRL / SLIM** | 정책과 공진화 | RL 학습 중 | 과제 보상 / leave-one-out | Distill, Add, (SLIM: 활성화 on/off) | 계층 SkillBank / 활성 집합 |
| **SkillsVote** | 대규모 생태계 | 실행 후 귀속 | 스킬 연결 귀속 + 검증 가능 과제 합성 | Rerank, Refine, Prune | 백만 규모 코퍼스 |

### 10.2 이 블로그의 설계 지침 — 사내 스킬 라이브러리를 운영한다면

1. **지식과 스킬을 분리 저장하라.** (SkillWiki, WikiSkill) 원본 궤적·문서는 불변으로 두고, 스킬은 언제든 다시 파생할 수 있게 하라. 각 스킬에 **"왜 생겼나(PURPOSE/provenance)"** 를 붙이면 나중에 수정·퇴역 판단이 쉬워진다.
2. **승인 게이트 없이 넣지 마라.** 서베이의 첫 번째 패턴이 "승인과 수리가 반복적으로 중요"다. 검증 분할이 있으면 점수 게이트 + 롤백(WikiSkill), 없으면 **스킬 있음/없음 짝 실행**(SelfEvoSkill)이나 과거 리플레이 **비회귀 검사**(Skill-V)를 써라.
3. **"열화" 상태를 운영하라.** 릴리스된 스킬의 성공률을 계속 재고, 임계값 아래로 떨어지면 Degraded로 내려 수리·교체 제안을 띄워라(SkillWiki S5). 환경·도구·모델이 바뀌면 어제의 좋은 스킬이 오늘 해롭다.
4. **크기를 관리하라.** 평평한 검색은 수십~수백 개에서 꺾인다. Prune·Merge·Rerank를 정기적으로 돌리고, **집중된 소수 모듈**을 선호하라(SkillsBench: 모듈 3개 이하가 우수).
5. **실행 모델이 바뀌면 큐레이션도 다시 보라.** EASE가 보였듯 좋은 스킬 집합은 실행기 의존적이다. 모델 교체는 스킬 라이브러리 회귀 테스트를 트리거해야 한다.
6. **변경은 diff와 리뷰로.** 스킬을 직접 덮어쓰지 말고, 후보 변경 → 구조화 diff(인터페이스·의존성·평가 계약) → 리뷰 → 릴리스. 호환성을 깨는 변경은 자동 탐지해 사람에게 넘겨라.

---

## 11. 참고문헌 {#sec11}

> 본문의 `[N]`을 누르면 해당 항목으로 이동한다. 모든 수치는 각 논문 초록·본문과 공개 저장소에서 직접 확인했다.

**SkillWiki**

<span id="ref1"></span>**[1]** SkillWiki: A Living Knowledge Infrastructure for Agent Skills — Dingcheng Huang, … Dianbo Sui (Harbin Institute of Technology, Tencent, NTU), arXiv:2606.16523, 2026-06 · [https://arxiv.org/abs/2606.16523](https://arxiv.org/abs/2606.16523) — 지식층·스킬층 분리, 스킬 자산 스키마, 출처 그래프, S0–S7 수명주기, Git식 거버넌스, 실행 피드백 기반 진화, 125개 아티팩트 평가.

<span id="ref2"></span>**[2]** Huangdingcheng/SkillWiki (README) — GitHub, 2026 · [https://github.com/Huangdingcheng/SkillWiki](https://github.com/Huangdingcheng/SkillWiki) — 상태별 정의, 타입 있는 그래프 간선, CLI·웹 UI, MIT 라이선스, 확장 평가(120/120, 오승인 0건, 11/12 진화 체인).

**스킬 진화 알고리즘**

<span id="ref3"></span>**[3]** WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution — Liyan Tang, … Tu Vu (Google Research), arXiv:2608.27454, 2026-08 · [https://arxiv.org/abs/2608.27454](https://arxiv.org/abs/2608.27454) — Raw/Wiki/Skills 3층, 위키 관리자·스킬 제안자·게이팅·롤백, EvoSkill·SkillOpt·Trace2Skill 대비 우세.

<span id="ref4"></span>**[4]** Skill-V: Verifiable Self-Evolving Skill Library for Interactive Agents — Jie Ma et al. (Xiamen Univ., Kuaishou, Nankai Univ.), arXiv:2610.11781, 2026-10 · [https://arxiv.org/abs/2610.11781](https://arxiv.org/abs/2610.11781) — 반증 가능 계약, 계약–결과 불일치 기반 경계 수정, 리플레이 비회귀, ALFWorld 95.3%·WebShop 85.9%.

<span id="ref5"></span>**[5]** SkillFoundry: Building Self-Evolving Agent Skill Libraries from Heterogeneous Scientific Resources — Shuaike Shen et al. (Carnegie Mellon University), arXiv:2604.03964, 2026-04 · [https://arxiv.org/abs/2604.03964](https://arxiv.org/abs/2604.03964) — 도메인 지식 트리, 테스트 딸린 스킬 패키지, 확장·수리·병합·가지치기, 71.1% 신규.

<span id="ref6"></span>**[6]** SelfEvoSkill: Paired Execution Audits for Skill Revision without External Outcome Supervision — Haowen Gao, Haoran Chen, … (ICT CAS, Tongyi Lab Alibaba), arXiv:2606.14239, 2026-06 · [https://arxiv.org/abs/2606.14239](https://arxiv.org/abs/2606.14239) — 스킬 유무 짝 실행 감사, 89과제 73.9%(+33.0%p / 큐레이션 스킬 대비 +17.2%p).

<span id="ref7"></span>**[7]** EASE: Behavior-Adaptive Skill Curation for Self-Evolving Agents — Zhen Xiong, Qiaoyu Tan (NYU, NYU Shanghai), arXiv:2609.36746, 2026-09 · [https://arxiv.org/abs/2609.36746](https://arxiv.org/abs/2609.36746) — 실행기 의존 큐레이션, 행동 프로필 조건부 RL 큐레이터, 스킬 34.5~41.0% 감소.

<span id="ref8"></span>**[8]** SkillRL: Evolving Agents via Recursive Skill-Augmented Reinforcement Learning — Peng Xia et al. (UNC-Chapel Hill, UCSD), arXiv:2602.08234, 2026-02 · [https://arxiv.org/abs/2602.08234](https://arxiv.org/abs/2602.08234) — 계층적 SkillBank, 정책–라이브러리 공진화, 기준선 대비 15.3% 이상.

**서베이 · 거버넌스 · 벤치마크**

<span id="ref9"></span>**[9]** Dynamic Agent Skills: A Lifecycle Survey and Taxonomy of Evolving Skill Libraries — Yubo Li (Carnegie Mellon University), arXiv:2607.10113, 2026-07 · [https://arxiv.org/abs/2607.10113](https://arxiv.org/abs/2607.10113) — 124편 감사, 6가지 스킬 의미, 8단계 수명주기, 10개 연산자, 증거 등급 패턴과 미해결 문제.

<span id="ref10"></span>**[10]** Dynamic Skill Lifecycle Management for Agentic Reinforcement Learning (SLIM) — Junhao Shen, Teng Zhang, Xiaoyan Zhao, …, arXiv:2605.10923, 2026-05 · [https://arxiv.org/abs/2605.10923](https://arxiv.org/abs/2605.10923) — 비단조적 최적 활성 스킬 집합, leave-one-skill-out 한계 기여 추정.

<span id="ref11"></span>**[11]** SkillsVote: Lifecycle Governance of Agent Skills from Collection, Recommendation to Evolution — Hongyi Liu, Haoyan Yang, Tao Jiang, …, arXiv:2605.18401, 2026-05 · [https://arxiv.org/abs/2605.18401](https://arxiv.org/abs/2605.18401) — 백만 규모 스킬 코퍼스 프로파일링, 실행 후 스킬 연결 귀속, 컨텍스트 오염 방지 거버넌스.

<span id="ref12"></span>**[12]** SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks — Xiangyi Li, Yimin Liu, Wenbo Chen, …, arXiv:2602.12670, 2026-02 · [https://arxiv.org/abs/2602.12670](https://arxiv.org/abs/2602.12670) — 87과제·18설정, 큐레이션 스킬 33.9%→50.5%, 모듈 3개 이하가 우수.

<span id="ref13"></span>**[13]** CoEvoSkills: Self-Evolving Agent Skills via Co-Evolutionary Verification — Hanrong Zhang, Shicheng Fan, Henry Peng Zou, …, arXiv:2604.01687, 2026-04 · [https://arxiv.org/abs/2604.01687](https://arxiv.org/abs/2604.01687) — 다중 파일 스킬 패키지 자율 구성, 사람 작성 스킬의 인지 불일치 문제 제기.

<span id="ref14"></span>**[14]** MUSE-Autoskill: Self-Evolving Agents via Skill Creation, Memory, Management, and Evaluation — Huawei Lin, Peng Li, Jie Song, …, arXiv:2605.27366, 2026-05 · [https://arxiv.org/abs/2605.27366](https://arxiv.org/abs/2605.27366) — 통합 수명주기, 자체 생성 스킬 85.24% vs 사람 작성 81.17%.

<span id="ref15"></span>**[15]** AutoSkill: Experience-Driven Lifelong Learning via Skill Self-Evolution — Yutao Yang, Junsong Li, Qianjun Pan, …, arXiv:2603.01145, 2026-03 · [https://arxiv.org/abs/2603.01145](https://arxiv.org/abs/2603.01145) — 대화 궤적의 반복 선호를 스킬로 추출·유지·주입하는 모델 비종속 플러그인.

<span id="ref16"></span>**[16]** SkillFlow: Benchmarking Lifelong Skill Discovery and Evolution for Autonomous Agents — Ziao Zhang, Kou Shi, Shiting Huang, …, arXiv:2604.17308, 2026-04 · [https://arxiv.org/abs/2604.17308](https://arxiv.org/abs/2604.17308) — 166과제·20계열, 스킬 없이 시작하는 평생학습 프로토콜.

---

## 12. 학습 퀴즈 {#sec12}

**Q1.** SkillWiki가 "지식층"과 "스킬층"을 분리하는 이유는 무엇이고, 이것이 스킬 진화에 주는 이점은?

<details markdown="1"><summary>정답</summary>

원본 지식(궤적·문서·API 명세 등)을 수정·대체하지 않고 장기 자산으로 보존해야, 스킬이 잘못되었거나 환경이 바뀌었을 때 **근거로 돌아가 다시 파생**할 수 있다. 또 각 스킬이 출처와 연결되어 있어 검증·유지보수·퇴역 판단의 **증거 기반**이 된다. WikiSkill의 불변 `raw/` 층 + 누적 `wiki/` 층도 같은 직관이다.
</details>

**Q2.** SkillWiki의 S5 Degraded 상태는 무엇이고, 왜 중요한가?

<details markdown="1"><summary>정답</summary>

릴리스된(S4) 스킬의 성공률이 건강 임계값 아래로 떨어진 상태다. 대부분의 연구가 추가·수정만 다루는 반면, **배포 후 나빠지는 스킬**을 1급 상태로 두어 수리·분해·교체·퇴역 제안을 자동으로 띄운다. 도구·환경·모델이 바뀌면 좋던 스킬이 해로워질 수 있기 때문에 운영 관점에서 핵심이다.
</details>

**Q3.** 과제 보상도 검증 분할도 없을 때 스킬을 고치는 신호로 SelfEvoSkill이 쓴 것은? 어블레이션에서 그 설계의 어떤 부분이 중요했나?

<details markdown="1"><summary>정답</summary>

에이전트·과제·작업공간을 고정하고 **스킬 있음/없음**으로 실행해 행동 차이를 관련 스킬 문단에 연결하는 **짝 실행 감사**다. "스킬 있음 두 번" 비교로 바꾸면 −4.6%p, 수정을 1회로 제한하면 −9.0%p였다. 즉 **진짜 대조(유/무)** 와 **반복 수정**이 모두 중요하다.
</details>

**Q4.** Dynamic Agent Skills 서베이가 말하는 "평평한 검색의 저하"란 무엇이며, 동적 시스템은 이를 어떤 연산자로 다루나?

<details markdown="1"><summary>정답</summary>

라이브러리가 커지면 **선택이 저장보다 어려워져**, 대략 수십~수백 개 규모에서 평평한 검색의 성능이 꺾인다("스킬을 더하면 결국 효용보다 방해 요소가 더 빨리 늘어난다"). 정적 시스템은 크기 제한이나 검색 재설계밖에 못 하지만, 동적 시스템은 **Prune·Merge·Rerank** 유지보수 연산자로 라이브러리 자체를 줄이고 재정렬한다.
</details>

**Q5.** EASE가 발견한 "실행기 의존성"이 실무에 주는 함의는?

<details markdown="1"><summary>정답</summary>

어떤 실행기 모델로 최적화한 스킬 큐레이션은 그 실행기와 짝지을 때 가장 좋고, 다른 실행기에서는 체계적으로 저하된다. 따라서 **실행 모델을 교체하면 스킬 라이브러리도 회귀 테스트·재큐레이션**해야 한다. EASE는 최근 실행 행동 프로필을 조건으로 주는 공유 큐레이터로, 미학습 실행기에도 파인튜닝 없이 적응하게 했다.
</details>
