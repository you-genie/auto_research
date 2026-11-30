---
layout: default
title: "NVIDIA Auto Ontology 해부: 스키마·쿼리 기록으로 온톨로지 초안을 만들어 에이전트 text-to-SQL을 붙잡는 법 (2026)"
date: 2026-11-30
categories: [research, agents]
tags: [nvidia, auto-ontology, ontology, semantic-layer, text-to-sql, mcp, nemotron, nim, apache-ossie, knowledge-graph, autoontologybench]
---

# NVIDIA Auto Ontology 해부

<div class="doc-hero" markdown="1">
**이 글이 답하려는 질문** — NVIDIA가 2026년 가을 오픈소스로 공개한 **Auto Ontology**는 "에이전트가 회사 데이터에 대해 틀린 숫자를 말하지 않게 하려면 무엇이 필요한가"에 대한 답으로 **온톨로지(=거버넌스가 걸린 비즈니스 의미 지도)** 를 내놓았다. 정확히 무엇을 입력받아, 어떤 단계에서 LLM을 쓰고 어디서 SQL·규칙으로 검증하며, 에이전트는 이를 어떻게 소비하는가. 그리고 "BIRD-Interact·BEAVER 1위"라는 주장은 어디까지 읽어야 하는가.

**3줄 요약**
1. Auto Ontology는 **생성(Generate)** 과 **답변(Answer)** 두 단계다. 생성은 DB 카탈로그(테이블·컬럼·키·뷰·**쿼리 기록**)를 읽어 SQL로 값을 프로파일링한 뒤, LLM이 FK 후보·컬럼 설명·**용어(term)** 를 만들고, **추론한 조인은 실제 데이터로 조인이 성립할 때만** 저장한다. 결과는 Postgres+pgvector에 저장되고 **Apache Ossie YAML**로 가져오기·내보내기된다.
2. 답변은 **ReAct 루프 하나**다. 추론 모델이 스키마 없이 시작해 `retrieve`(의미·이름 검색, 임베딩만 사용) → `run_sql`(카탈로그 대조 후 실행) → `submit`(같은 검사 후 최종 실행)을 고른다. 별도의 의도 분류기·SQL 판정기·수리 모델이 없고, **결정적 검사**가 모르는 이름과 실패하는 쿼리를 걸러낸다. 외부 에이전트는 **MCP**(읽기 전용 9개 도구), REST, 에이전트 스킬로 쓴다.
3. "Auto"는 **초안**까지다. README 스스로 "전문가 수정과 인증(certification)이 필수"라고 쓴다. 공개된 정확도 수치는 리더보드 배지뿐이며, 평가 저장소의 대조군은 "스키마 덤프 한 번에 도구 없음"이라 측정된 차이에는 **온톨로지 + 에이전트 루프**의 효과가 함께 들어간다.
</div>

<div class="toc" markdown="1">
<span class="toc-title">목차</span>
1. [배경 — 왜 지금 "온톨로지"인가](#sec1)
2. [Auto Ontology가 답하는 여섯 가지 질문](#sec2)
3. [생성 단계 — 카탈로그에서 시맨틱 그래프까지](#sec3)
4. [답변 단계 — ReAct 하나, 결정적 검사들](#sec4)
5. [에이전트에서 쓰기 — MCP·REST·스킬](#sec5)
6. [구성·모델·커넥터](#sec6)
7. [평가 — 리더보드 배지를 어떻게 읽을까](#sec7)
8. [학계의 시각 — AutoOntologyBench가 보여 준 것](#sec8)
9. [한계·보안·도입 체크리스트](#sec9)
10. [참고문헌](#sec10)
11. [학습 퀴즈](#sec11)
</div>

---

## 1. 배경 — 왜 지금 "온톨로지"인가 {#sec1}

README의 첫 단락이 문제의식을 정확히 요약한다.

> "Agents can retrieve documents and query databases, but reliability gates agentic analytics: a revenue metric answered faster is worth nothing if the number is wrong." — NVIDIA Auto Ontology README [\[1\]](#ref1){:.cite}

에이전트에게 데이터베이스 접근권만 주면 테이블 이름에서 의미를 **추측**한다. 그런데 "매출"이 어느 테이블의 어느 컬럼인지, "활성 고객"이 무엇인지, 재무팀이 매출을 어떻게 인식하는지는 스키마에 없다. 그래서 필요한 것이 **온톨로지**다.

> "An ontology holds that context: a shared, governed map from the concepts people ask about to the data behind them." — README [\[1\]](#ref1){:.cite}

NVIDIA는 Auto Ontology를 이렇게 정의한다.

> "NVIDIA Auto Ontology is an open library that drafts an ontology from existing context (schemas, metadata, query history), reconciles definitions across systems, and serves it to any agent harness through MCP, CLI, and API." — README [\[1\]](#ref1){:.cite}

**공개 시점과 맥락.** 저장소는 Apache-2.0이며 소스 파일 헤더의 저작권 표기는 2024–2026이다. [\[1\]](#ref1){:.cite} 2차 보도들은 2026년 10월 GTC 행사에서 "Agent Knowledge" 계열 발표의 일부로 소개됐고, NVIDIA 자체 테스트 기준 "온톨로지 작성 시간 90% 단축"을 주장했다고 전하지만, [\[8\]](#ref8){:.cite} [\[9\]](#ref9){:.cite} 이 블로그는 이 내용을 NVIDIA 1차 자료(공식 블로그·보도자료)에서 확인하지 못했다. 1차 자료로 확인된 것은 저장소·문서·평가 저장소의 내용뿐이며, 이하 본문은 그것을 기준으로 쓴다.

학계도 같은 흐름을 짚는다. 2026년 11월의 AutoOntologyBench는 서론에서 Auto Ontology를 "기업 메타데이터에서 온톨로지 기반 시맨틱 레이어를 자동 구축하려는 산업계 관심의 사례"로 들고, Palantir·AWS·Microsoft Fabric의 온톨로지 에이전트도 함께 언급한다. [\[5\]](#ref5){:.cite}

<div class="callout callout-key" markdown="1">
**온톨로지가 특히 필요한 경우** (README): 질문이 다양·개방적·모호할 때 / 여러 출처에 겹치거나 상충하는 정의가 있을 때 / 의미를 실행·팀·에이전트 간에 재사용·거버넌스해야 할 때 / 모델이나 컨텍스트 예산이 전체 문서를 담을 수 없을 때 / 사용자가 비즈니스 용어로 묻고 올바른 출처와 **그레인(grain)** 으로 라우팅되어야 할 때. 반대로 **"잘 모델링된 출처 하나와 고정된 질문 집합이면 직접 SQL로 충분할 수 있다."** [\[1\]](#ref1){:.cite}
</div>

---

## 2. Auto Ontology가 답하는 여섯 가지 질문 {#sec2}

Auto Ontology의 데이터 모델은 OWL/RDF 같은 형식 온톨로지 언어가 아니라, **text-to-SQL에 필요한 의미를 여섯 질문으로 쪼갠 실용적 스키마**다.

| 질문 | 요소 | Auto Ontology에서의 구현 |
|---|---|---|
| 무슨 뜻인가? | **Concept** | *Customer*, *Invoice Line* 같은 **용어(term)** + 설명 + 동의어 |
| 어디에 있나? | **Mapping** | **컬럼 속성(column attribute)** 이 용어를 실제 테이블·컬럼에 연결 |
| 무엇과 이어지나? | **Relationship** | 테이블 간 조인(브리지 테이블 포함): 선언된 키 + **데이터로 확인된** 추론 링크 |
| 어떻게 계산하나? | **Metric** | **SQL 속성(SQL attribute)**: 용어 아래 검토된 SQL(예: 마진). 같은 지표를 늘 같은 방식으로 계산 |
| 어디서 왔나? | **Lineage** | 모든 용어·속성이 원본 테이블·컬럼에 연결, 모든 답변이 SQL을 반환 |
| 써도 되나? | **Certification** | 전문가가 이름·설명·속성을 인증하면 "검토됨"으로 표시 |

[\[1\]](#ref1){:.cite}

결과물은 UI에서 탐색 가능한 **시맨틱 그래프**다. 예시로 Microsoft의 샘플 판매 DB인 Wide World Importers를 한 번 컴파일하면 **31개 용어**가 생긴다. [\[1\]](#ref1){:.cite}

---

## 3. 생성 단계 — 카탈로그에서 시맨틱 그래프까지 {#sec3}

아키텍처 문서는 모든 단계를 "모델 호출인가, 결정적(SQL·규칙)인가, 기본값으로 켜져 있나"로 표기한다. [\[2\]](#ref2){:.cite} 이 구분이 Auto Ontology 설계의 핵심이다 — **LLM은 제안하고, SQL과 규칙이 확인한다.**

```mermaid
flowchart TD
  subgraph IN["입력"]
    i1[("스키마·키·선언된 FK")]
    i2[("쿼리 기록 (예: Snowflake QUERY_HISTORY)")]
    i3[("기존 온톨로지 (Ossie YAML)")]
  end
  subgraph ING["① 카탈로그 수집"]
    c1["SQL: 테이블·컬럼·키·뷰·쿼리 추출"] --> c2["규칙→LLM: PII 탐지 (기본 off)"] --> c3["EMBED: 테이블·컬럼 색인"]
  end
  subgraph PT["② 테이블별 패스 (3개씩 병렬)"]
    p1["SQL: 최대 1,000행 샘플, 고유성·저카디널리티 값·날짜 형식"] --> p2["LLM: FK 후보·정션 테이블"] --> p3["LLM: 컬럼 설명·용어·동의어"]
  end
  subgraph CT["③ 테이블 간 패스"]
    x0["규칙: 스키마 복사본을 term family로 묶기"] --> x1["EMBED+LLM: 시맨틱 FK → 값 비교 + 실제 조인 성립 시에만 저장"] --> x2["LLM: 남은 FK 컬럼 부착"] --> x3["LLM: 쿼리 기록에서 SQL 속성"] --> x4["LLM+RERANK: 브리지 테이블 SQL 속성"] --> x5["LLM: 컬럼 속성 한 문장 설명"]
  end
  subgraph OUT["④ 출력과 인증"]
    o1[("Postgres + pgvector")] --> o2["인증: 실제 질문으로 시험 → 수정 → certify"]
    o1 <--> o3["Ossie YAML 가져오기/내보내기"]
  end
  IN --> ING --> PT --> CT --> OUT
  OUT -. "수정은 보존: 다음 컴파일은 용어 없는 테이블만" .-> PT
```

### 3.1 카탈로그 수집

연결이 추가될 때, 시작 시, 24시간마다 돈다. 테이블·컬럼·키·뷰와 **쿼리 기록**(엔진이 노출하는 경우)을 SQL로 추출하고, 테이블과 컬럼을 임베딩해 pgvector에 넣는다. PII 탐지는 기본 꺼져 있으며, 켜면 **규칙이 먼저** 판정하고 규칙이 결정하지 못한 컬럼만 추론 LLM이 본다. [\[2\]](#ref2){:.cite}

### 3.2 테이블별 패스 — 프로파일링 + LLM 명명

시맨틱 컴파일은 관리자가 **Settings → Semantic Compilation**에서 켜야 시작된다. 테이블 3개씩, LLM 동시 요청은 최대 6개(`SEMANTIC_LLM_MAX_INFLIGHT`).

| 단계 | 종류 | 세부 |
|---|---|---|
| 값 샘플링 | SQL | 최대 1,000행 샘플, 샘플 값의 **95% 이상이 고유**하면 unique로 표시, 키 의심 컬럼은 최솟값 일부 보관 |
| 고유값 스캔 | SQL | 저카디널리티 컬럼의 distinct 값 (설정으로 on/off) |
| 날짜 형식 추론 | 규칙 | 샘플에서 형식 추론 |
| FK 후보·정션 테이블 | LLM | 선언된 키와 병합 |
| 컬럼 설명 / 용어 명명 | LLM | 설명·동의어·표시 이름 포함 |
| 용어 임베딩 | EMBED | — |
| 테이블 기반 파생 지표 | LLM+규칙 | **기본 off** (`ENABLE_TABLE_SQL_ATTRIBUTES`) |

[\[2\]](#ref2){:.cite}

### 3.3 테이블 간 패스 — "데이터가 확인한 링크만"

가장 공들인 부분이 **시맨틱 FK 해석**이다. 아키텍처 문서의 설명을 그대로 옮기면, 각 FK 컬럼을 그것이 가리키는 용어 속성에 연결할 때 **선언된 키를 먼저** 쓰고, 없으면 임베딩 검색 + LLM 선택 → 두 컬럼의 distinct 값 비교로 확인 → 값을 포함하는 키 후보로 압축한다. 그리고 결정적으로,

> "An inferred link is stored only if joining the two columns returns a row (retried with both sides cast to text), and never points into another family's copy of a table" — Auto Ontology architecture.md [\[2\]](#ref2){:.cite}

즉 **실제 조인이 한 행이라도 반환해야** 추론된 링크로 저장한다. 그 밖의 단계:

- **Term family**: `OLD_ROOMS`·`NEW_ROOMS`처럼 접두사로만 구분되는 같은 스키마의 복사본을 묶어 이후 단계가 이를 구별하게 한다(규칙).
- **기본 조인 선택**: 대체 링크 그룹마다 하나의 기본 조인을 LLM이 고르고, 실패 시 결정적 대체.
- **쿼리 기록 → SQL 속성**: 용어당 최대 10개 표현식에서 제안. 문서가 정직하게 적어 두었듯 **사용 빈도 순위는 아직 비활성**이라 "가장 많이 쓰인 10개가 아니라 처음 발견한 10개"다.
- **브리지 테이블 SQL 속성**: LLM이 작성하고, 어느 용어가 그 속성을 소유할지는 **리랭커(RERANK)** 가 고른다. 리랭커가 쓰이는 곳은 여기뿐이다.

[\[2\]](#ref2){:.cite}

### 3.4 출력·인증·재컴파일

<div class="callout callout-warn" markdown="1">
**알아 둘 동작 방식** (architecture.md [\[2\]](#ref2){:.cite})
- 저장 시 수정 사항은 **재임베딩**되고, 다음 컴파일은 **용어가 아직 없는 테이블만** 처리하므로 사람이 고친 용어는 보존된다.
- 예외: 컴파일마다 각 조인이 쓰는 시맨틱 FK를 **다시 선택**하므로, 특정 FK를 꺼도 유지되지 않는다.
- 모델이 용어 명명에 실패하면 **자리표시자 용어**(`fallback`)가 저장된다. 그러면 그 테이블은 "용어가 있는" 상태가 되어 이후 컴파일이 건너뛰므로, 손으로 고치거나 시맨틱 레이어를 리셋해야 한다.
- **인증(certify)은 UI와 검색 결과에 "검토됨" 표시를 할 뿐, 에이전트의 검색 방식을 바꾸지 않는다.**
</div>

마지막 항목은 도입 시 중요하다. "인증된 정의만 쓰게" 하고 싶다면 별도의 정책이 필요하다는 뜻이다.

---

## 4. 답변 단계 — ReAct 하나, 결정적 검사들 {#sec4}

답변 에이전트는 **하나의 ReAct 루프**다. 추론 모델은 **스키마 없이** 시작해 다음 도구를 스스로 고른다. 시스템 프롬프트에는 **Settings → Semantic Input**의 용어집 정의와 커스텀 프롬프트가 들어간다. 루프 전에는 비추론 모델이 후속 질문을 독립 질문으로 바꾸고, 루프 후에는 답을 정리하고 차트를 그린다. [\[2\]](#ref2){:.cite}

| 도구 | 하는 일 | 종류 | 기본 |
|---|---|---|---|
| `retrieve` | 시맨틱 레이어를 **의미(pgvector) + 이름(부분 문자열)** 으로 검색. 용어=테이블, 속성=컬럼, SQL 속성=정의. 결과는 테이블·컬럼(설명, 저장된 값, 참조), 정의(SQL), **조인 경로**(`find_join_path`), 유사 복사본 테이블. `purpose=information`이면 SQL 없이 용어 설명용 | EMBED + SQL, **LLM 없음** | 항상 |
| `run_sql` | 쿼리의 테이블·컬럼 이름을 **실행할 DB의 카탈로그와 대조**(모르는 이름엔 가장 가까운 실제 이름 제안), **`retrieve`가 보여 주지 않은 테이블은 거부**, 타임아웃 내 실행 후 최대 100행 반환 | SQL, 모델 없음 | 항상 |
| `submit` | 같은 검사 후 최종 쿼리 실행. 깨끗하게 돌면 답, 오류·재작성은 모델로 되돌림 | SQL, 모델 없음 | 항상 |
| `grep` | 너무 긴 `run_sql` 결과 전체 행 검색 | 결정적 | off |
| `ask_user` | 사용자에게 명확화 질문 | 호출자 함수 | off |
| `predict` | KumoRFM 그래프 구성 → 비추론 LLM이 PQL 작성 → 예측 | LLM + KumoRFM | `KUMO_RFM_API_URL` 설정 시 |

> "Only the loop itself and `predict` call a language model. There's no separate intent classifier, SQL judge, or repair model: the reasoning model reads each tool result and decides what to do next, and the deterministic checks in `run_sql` and `submit` reject unknown names and failing queries." — architecture.md [\[2\]](#ref2){:.cite}

### 4.1 꺼져 있는 두 개의 추가 검사

- **팬아웃 검사**(`TEXT_TO_SQL_REACT_FANOUT_CHECK`): 조인이 집계 대상 행을 **중복**시키면 한 번 되돌린다. 단 프로파일링이 증명한 경우(샘플 값이 반복되는 단일 컬럼 조인)만 잡는다. 매출 이중 집계 같은 고전적 text-to-SQL 오류를 겨냥한다.
- **빈 결과 검사**(`TEXT_TO_SQL_REACT_EMPTY_RESULT_CHECK`): 결과가 비면 필터를 최대 4개까지 하나씩 돌려 보고, 아무것도 맞지 않는 필터에 대해 **저장된 실제 값**을 돌려준다(예: `'PA'`가 아니라 `'Pennsylvania'`).

[\[2\]](#ref2){:.cite}

### 4.2 멈추는 조건과 한도

| 종료 | 결과 |
|---|---|
| `submit` 정상 실행 | 답 + SQL + 행 (+차트) |
| 정보 질문에 SQL 없이 `submit` | 문장 답 |
| 도구 예산 소진 / 두 번 재촉해도 도구 호출 없음 / 모델 엔드포인트 계속 실패 | **거절**(답할 수 없음) |

기본 한도는 질문당 도구 호출 **24회**, `run_sql` **10회**, 도구 결과 8,000자, `retrieve`당 새 테이블 6개, 넓은 테이블은 컬럼 25개까지. 같은 도구 호출을 반복하면 다시 실행하지 않고 이전 결과를 가리키지만 예산은 깎인다. 그리고 문서가 명시하듯 **ReAct 에이전트는 명확화 질문을 하지 않는다**(`ask_user`는 기본 off). [\[2\]](#ref2){:.cite}

### 4.3 답변 예시

README의 예시 질문 "2015년 6월 펜실베이니아에서 USB food flash drive - sushi roll의 매출은?"에 대해 에이전트는 *revenue*, *product*, *state*를 온톨로지 용어로 해석하고, invoice line → invoice → customer → city → state province로 조인을 따라가, **필터 값을 데이터로 검증한 뒤** 실행해 "$588.80, 송장 행 3개"를 SQL·단계와 함께 돌려준다. [\[1\]](#ref1){:.cite} 이는 저장소의 예시 출력이지 독립 평가 결과는 아니다.

### 4.4 답할 수 있는지 먼저 묻기 — `check_answerable`

`POST /api/question-entity-coverage`(MCP `check_answerable`)는 SQL을 쓰지 않고 온톨로지가 질문을 얼마나 덮는지 채점한다. ① 추론 LLM이 질문의 엔터티를 추출 → ② 임베딩 + LLM으로 후보 컬럼 속성·SQL 속성·분석·주제 용어를 찾아 관련 있는 것만 유지 → ③ **결정적으로** "거리 임계값 안에 후보가 있거나, 검색된 컬럼의 저장 값과 정확히 일치하는 엔터티의 비율"로 coverage를 매긴다(PII 컬럼 제외). Chat은 이를 호출하지 않고, **외부 에이전트가 먼저 호출해 사용자에게 되물을지 결정**하도록 설계됐다. [\[2\]](#ref2){:.cite}

README의 예: 광고 데이터가 없는 DB에 "ROAS(광고 수익률)"를 물으면 `check_answerable → coverage 0.5; no term covers "ad spend"`가 나오고, 에이전트는 매출만 줄 수 있다며 다른 출처 연결 여부를 되묻는다. [\[1\]](#ref1){:.cite}

---

## 5. 에이전트에서 쓰기 — MCP·REST·스킬 {#sec5}

### 5.1 MCP 서버 (읽기 전용)

| 용도 | 도구 |
|---|---|
| 준비 상태 | `check_readiness` — 이 배포가 뭐라도 답할 수 있나 |
| 용어 | `search_terms`, `get_term`, `get_term_columns`, `get_term_sql_attributes`, `get_sql_attribute`, `describe_table` |
| 답변 가능성 | `check_answerable` |
| 질문 | `ask_question` — 답, SQL, 행 |

각 사용자가 Auto Ontology로 로그인하고, **모든 호출이 그 사용자의 권한으로** 실행된다. 서버는 `uvx --from "git+https://github.com/NVIDIA/auto-ontology.git#subdirectory=mcp" auto-ontology-mcp`로 띄우고, Cursor는 `http://localhost:3003/mcp`, Claude Desktop은 `mcp-remote`로 브리지한다. [\[1\]](#ref1){:.cite} [\[3\]](#ref3){:.cite}

<div class="callout callout-key" markdown="1">
**설계 포인트**: MCP 도구와 내부 ReAct 도구는 **별개**다. MCP 도구는 외부에서 공개 REST API를 부르고, ReAct 도구는 백엔드 내부에서 카탈로그·온톨로지를 직접 읽는다. 외부 에이전트가 내부 에이전트를 쓰려면 `ask_question`(= `POST /api/chat/completions`)을 부른다. [\[2\]](#ref2){:.cite} 즉 "내 에이전트가 직접 SQL을 짜며 용어만 참고"하는 방식(용어 도구)과 "질문을 통째로 위임"하는 방식(`ask_question`) 두 가지를 모두 지원한다.
</div>

### 5.2 REST API (Python 예시)

`POST /api/chat/completions`에 API 토큰(`x-api-key`)을 붙이면 **SSE 스트림**으로 응답하고, `result` 이벤트에 답이, `data: [DONE]`이 끝을 알린다.

```python
import json
import os

import requests

# Auto Ontology 웹 앱(포트 3000)에 질문을 보내고 SSE 스트림에서 결과를 읽는다
response = requests.post(
    "http://localhost:3000/api/chat/completions",
    headers={"x-api-key": os.environ["AUTO_ONTOLOGY_API_TOKEN"]},
    json={"question": "How many orders shipped last week?"},
    stream=True,
    timeout=900,
)
response.raise_for_status()

for line in response.iter_lines(decode_unicode=True):
    if not line or not line.startswith("data:"):
        continue
    payload = line.removeprefix("data:").strip()
    if payload == "[DONE]":
        break
    event = json.loads(payload)
    if event["type"] == "result":
        print(event["answer"]["response"])   # 자연어 답
        print(event["answer"]["sql_code"])   # 근거 SQL
    elif event["type"] == "error":
        raise RuntimeError(event["message"])
```

[\[1\]](#ref1){:.cite}

### 5.3 에이전트 스킬

코딩 에이전트용 스킬 3종이 저장소에 들어 있다 — `nvidia-ontology-setup`(설치·연결·컴파일·준비 증명), `nvidia-ontology-management`(검사·모델링·인증·가져오기/내보내기·게시), `nvidia-ontology-query`(질문하고 SQL·행·답 검증). [\[1\]](#ref1){:.cite}

---

## 6. 구성·모델·커넥터 {#sec6}

| 구성요소 | 기술 | 역할 | 포트 |
|---|---|---|---|
| Frontend | Next.js, Better Auth, Prisma | UI, 인증·RBAC, 공개 API 게이트웨이 | 3000 |
| Backend | FastAPI (Python 3.12+), LangChain | text-to-SQL 에이전트, 카탈로그·온톨로지 API | 3001 |
| Ingestion service | FastAPI | 수집·시맨틱 컴파일 | 3002 |
| MCP server | FastMCP | 읽기 전용 에이전트 도구 | 3003 |
| Postgres + pgvector | PostgreSQL 17 | 카탈로그·온톨로지·앱 데이터·벡터 | 5432 |
| Vault (선택) | HashiCorp Vault | 연결 자격 증명 | — |

**모델 역할 4개** — `nvapi-` 키가 있으면 build.nvidia.com의 NIM이 기본값이고, `<ROLE>_ENDPOINT/_API_KEY/_MODEL`로 셀프 호스팅 NIM이나 OpenAI 호환 엔드포인트로 바꿀 수 있다.

| 역할 | 기본 모델 | 쓰임 |
|---|---|---|
| `REASONING` | `nvidia/nemotron-3.5-lightning-30b-a3b` | 답변 에이전트, `check_answerable`, 온톨로지 생성, PII 탐지 |
| `NON_REASONING` | 같은 모델 | 후속 질문 재작성, 차트 계획, 예측용 PQL, 대화형 분석의 빠른 단계 |
| `EMBED` | `nvidia/nemotron-3.5-embed-1b` | 테이블·컬럼·용어·SQL 속성 색인, 질문 매칭 |
| `RERANK` | `nvidia/nemotron-3.5-rerank-8b` | 컴파일 중 브리지 테이블 SQL 속성의 소유 용어 선택(**답변엔 미사용**) |

README는 **구조화 출력(structured output)을 지원하는 모델**을 쓰고, **수집과 질의에 같은 임베딩 모델**을 유지하라고 권한다. [\[1\]](#ref1){:.cite}

**커넥터 11종**: PostgreSQL, MySQL, Databricks, Snowflake, ClickHouse, Trino, Google BigQuery, Apache Kyuubi, HeavyDB, DuckDB, SQLite. [\[1\]](#ref1){:.cite}

**이식성**: Apache Ossie(시맨틱 모델 교환 오픈 표준) 측에 Auto Ontology 변환기가 있고, 이를 통해 Ossie YAML로 가져오기·내보내기한다. [\[1\]](#ref1){:.cite}

---

## 7. 평가 — 리더보드 배지를 어떻게 읽을까 {#sec7}

README는 BIRD-Interact(모호한 입력이 섞인 대화형 text-to-SQL)와 BEAVER(크고 지저분한 기업형 DB) 리더보드 **1위 배지**를 달고 있다. [\[1\]](#ref1){:.cite} [\[6\]](#ref6){:.cite} [\[7\]](#ref7){:.cite} 동시에 다음과 같이 평가 원칙을 밝힌다.

> "Judge an ontology by the lift it gives agent answers over the same agent without it: higher accuracy, with fewer tool calls and tokens." — README [\[1\]](#ref1){:.cite}

이 "lift"를 재는 도구가 별도 저장소 **auto-ontology-eval**이다. NeMo Gym 위에서 같은 질문을 같은 모델에 두 번 던지고, 하나의 결정적 검증기(BIRD 실행 정확도, BEAVER는 `ex_acc`, **LLM 판정 없음**)로 두 쪽 SQL을 채점한다. [\[4\]](#ref4){:.cite}

| 데이터셋 | 질문 수 | 엔진 |
|---|---|---|
| BIRD | 1,534 (Dev), 500 (Mini-Dev) | SQLite |
| BEAVER | `dw` 샘플 100문항 | MySQL |
| FDABench-Lite | 169 | SQLite |
| Wide World Importers | 41 | Postgres |
| BIRD-Interact | ~300 (Lite), 600 (Full) | Postgres, 다중 턴(명확화 질문 포함), Auto Ontology 단독으로 실행 |

[\[4\]](#ref4){:.cite}

<div class="callout callout-warn" markdown="1">
**숫자를 읽을 때 주의할 점**
1. **대조군 설계**: control 팔은 `schema_only_sql` — "질문 + 스키마 덤프를 **프롬프트 하나에, 도구 없이**". treatment 팔은 Auto Ontology 에이전트가 **스스로 검색하는 ReAct 루프**다. [\[4\]](#ref4){:.cite} 따라서 측정된 차이에는 "온톨로지"뿐 아니라 "**도구 사용·실행 검증 루프**"의 효과가 함께 들어간다. 온톨로지만의 기여를 보려면 "같은 ReAct 루프 + 카탈로그만" 같은 추가 대조군이 필요하다.
2. **선택적 추가 입력**: BIRD용 SQL 예시·값 앵커를 넣으면 treatment만 받으므로, 평가 저장소 스스로 "그 차이는 온톨로지만의 효과가 아니다"라고 적는다. [\[4\]](#ref4){:.cite}
3. **공개 수치 부재**: 이 글 작성 시점에 README·평가 저장소 어디에도 구체적 정확도 수치는 없고 배지뿐이다. 배지는 리더보드 순위이지, 여러분 데이터에서의 lift가 아니다.
4. **건강 지표 먼저**: 평가 저장소는 rate limit에 걸린 실행이 "약한 모델"처럼 0점 근처로 보이므로, 무응답이 5%를 넘거나 결과가 빠진 문항이 있으면 헤드라인 숫자를 내지 않는다. [\[4\]](#ref4){:.cite}
</div>

---

## 8. 학계의 시각 — AutoOntologyBench가 보여 준 것 {#sec8}

Auto Ontology가 "기업 DB → text-to-SQL"에 집중한다면, 2026년 11월 공개된 **AutoOntologyBench**(Durham University, SUFE, PUMCH, Alibaba DAMO)는 더 근본적인 질문을 던진다. [\[5\]](#ref5){:.cite}

> "Can autonomous agents construct ontologies that help them solve real tasks, and do they offer measurable benefits over alternative knowledge representations?" — AutoOntologyBench Abstract [\[5\]](#ref5){:.cite}

- **규모**: 7개 도메인(화학·생물·임상·워크플로·홈·정책·웹)의 18개 실제 지식 출처에서 만든 **19,947개 감사된 과제**, 각 출처의 **고유 엔진으로 채점**(source-native verification).
- **과제 유형**: Application, Repair, Organization, Construction.
- **모델**: Claude Opus 5.5, GPT6-sol, Gemini 3.5 Flash, DeepSeek v4-pro 등 **9개 프런티어 모델**, OpenCode 하네스, 179,523개 모델-과제 관측.

**지식 표현별 과제 성공률(TSR, 9개 모델 평균)**

| 조건 | 전체 TSR | RAG 대비 | 유효 성공당 토큰 |
|---|---|---|---|
| Direct(지식 표현 없음) | 36.0 | −2.7 | 37.9k |
| RAG only | 38.7 | — | 44.3k |
| Native DSL | 39.0 | +0.3 | 51.0k |
| Ontology only (에이전트가 구축) | 41.9 | +3.2 | 52.0k |
| **RAG + Ontology** | **44.8** | **+6.1** | 53.7k |
| 전문가 유도 참조(상한) | 57.8 | +19.1 | 32.4k |

[\[5\]](#ref5){:.cite}

이 표에서 Auto Ontology 도입자가 읽을 수 있는 교훈은 세 가지다.

1. **온톨로지는 검색(RAG)을 대체하기보다 보완한다.** 의미 있는 이득(+6.1, 레인을 균등 가중하면 +4.1이고 구간이 0을 배제)은 RAG 위에 얹었을 때 나왔고, Ontology only의 +3.2는 레인 균등 가중 시 +1.4로 줄며 구간이 0을 포함했다. Auto Ontology의 `retrieve`가 임베딩 검색 위에 용어·조인 경로를 얹는 구조와 같은 방향이다.
2. **에이전트가 만든 온톨로지와 전문가 온톨로지 사이에는 13점의 격차가 있다.** 저자들은 이를 "자율적 지식 획득이 병목"이라고 해석한다. Auto Ontology가 "Auto는 초안까지, 인증은 사람"이라고 말하는 것과 정확히 맞물린다.
3. **좋은 온톨로지는 더 싸다.** 전문가 참조는 성공당 토큰이 32.4k로 가장 적다. 의미가 잘 정리되면 에이전트가 헤매지 않는다.

> "These findings suggest that the central challenge for autonomous research is not merely to generate structured knowledge, but to acquire the right knowledge and make it reliably actionable." — AutoOntologyBench §6 [\[5\]](#ref5){:.cite}

같은 논문은 관련 연구로 데이터 에이전트용 온톨로지 레이어를 진화시키는 **EvoOntology**, 실행 중 과제 지향 온톨로지를 다듬는 **OaK**, 그리고 NVIDIA의 **스키마 전용 vs 온톨로지 기반 text-to-SQL 비교 평가**를 들면서, 이들 중 어느 것도 "특정 의미 결함이 특정 실패를 유발하는지"를 통제 실험으로 검증하지는 않았다고 지적한다. [\[5\]](#ref5){:.cite}

---

## 9. 한계·보안·도입 체크리스트 {#sec9}

### 9.1 한계 (1차 자료에 명시된 것)

| 항목 | 내용 |
|---|---|
| 범위 | 현재는 **구조화 데이터(text-to-SQL)만**. 비정형 데이터는 계획 |
| 사람 필요 | "**The *Auto* in the name covers the first draft.**" 스키마·메타데이터에 없는 비즈니스 로직(재무의 매출 인식, 활성 고객 정의)은 전문가 수정·인증 필수 [\[1\]](#ref1){:.cite} |
| 인증의 효과 | 인증은 "검토됨" 표시일 뿐 검색 방식은 그대로 [\[2\]](#ref2){:.cite} |
| 쿼리 기록 | SQL 속성 제안은 사용 빈도 순위 미적용(처음 찾은 10개) [\[2\]](#ref2){:.cite} |
| 명확화 | 내장 ReAct 에이전트는 되묻지 않음. 되묻기는 외부 에이전트가 `check_answerable`로 판단 [\[2\]](#ref2){:.cite} |
| 임베딩 | 수집·질의 임베딩 모델이 같아야 함 [\[1\]](#ref1){:.cite} |

### 9.2 보안

- Docker Compose는 **모든 서비스를 호스트에 공개**한다. 신뢰할 수 있는 머신에서 돌리고 기본 비밀번호를 모두 바꿀 것.
- **3001(백엔드)·3002(수집) 포트는 사설망에만**: 백엔드는 프론트가 전달하는 `x-auto-ontology-user-id` 헤더의 신원을 **그대로 믿고**, 수집 서비스의 ingest·delete·reset·compile 엔드포인트에는 **자체 인증이 없다**.
- KumoRFM 예측을 켜면 검색된 테이블의 **행 데이터**(기본 최대 20개 테이블)가 외부 엔드포인트로 간다. 조직의 데이터 검토를 먼저 끝낼 것.

[\[1\]](#ref1){:.cite} [\[2\]](#ref2){:.cite}

### 9.3 도입 체크리스트 (이 블로그의 제안)

1. **평가 질문부터 만든다.** 실제 사용자 질문 + 업무 담당자가 검증한 정답 SQL. README 말대로 "좋은 평가에는 도메인 전문성이 필요"하다.
2. **대조군을 셋으로**: (a) 스키마 덤프 단발 (b) 같은 ReAct 루프 + 카탈로그만 (c) 루프 + 온톨로지. (b)–(c)의 차이가 온톨로지의 몫이다.
3. **인증 정책을 별도로 설계**: 인증이 검색에 영향을 주지 않으므로, 미인증 SQL 속성을 쓰지 못하게 할지 프롬프트·필터로 정한다.
4. **쿼리 기록을 정리해 둔다**: SQL 속성 제안의 원천이다. 오래된·잘못된 쿼리가 섞여 있으면 그대로 지표 정의 후보가 된다.
5. **팬아웃·빈 결과 검사는 켜 볼 가치가 있다.** 이중 집계와 값 표기 불일치는 가장 흔한 text-to-SQL 오답 원인이다.
6. **외부 에이전트는 `check_answerable`을 먼저** 부르게 해서, 커버리지가 낮으면 추측 대신 되묻게 한다.

---

## 10. 참고문헌 {#sec10}

> 본문의 `[N]`을 누르면 해당 항목으로 이동한다. [8]–[9]는 2차 보도로, 인용한 발표 시점·수치를 NVIDIA 1차 자료로 재확인하지 못했다.

**1차 자료 (NVIDIA 저장소 · 문서)**

<span id="ref1"></span>**[1]** NVIDIA Auto Ontology — README — NVIDIA, GitHub, 2026 · [https://github.com/NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) — 정의, 여섯 요소, 생성·답변 단계 요약, MCP·REST·스킬, 모델 4역할, 커넥터 11종, 한계·보안·라이선스(Apache-2.0).

<span id="ref2"></span>**[2]** Auto-Ontology architecture — NVIDIA, GitHub docs/architecture.md, 2026 · [https://github.com/NVIDIA/auto-ontology/blob/main/docs/architecture.md](https://github.com/NVIDIA/auto-ontology/blob/main/docs/architecture.md) — 모든 단계의 모델 호출 여부·기본값·설정, 시맨틱 FK 검증, ReAct 도구·한도·종료 조건, check_answerable.

<span id="ref3"></span>**[3]** Auto-Ontology MCP server — NVIDIA, GitHub docs/mcp.md, 2026 · [https://github.com/NVIDIA/auto-ontology/blob/main/docs/mcp.md](https://github.com/NVIDIA/auto-ontology/blob/main/docs/mcp.md) — MCP 서버 실행·로그인·클라이언트 설정.

<span id="ref4"></span>**[4]** Auto-Ontology Eval — README — NVIDIA, GitHub, 2026 · [https://github.com/NVIDIA/auto-ontology-eval](https://github.com/NVIDIA/auto-ontology-eval) — 스키마 전용 대조군 vs 온톨로지 에이전트 처리군, NeMo Gym, 결정적 검증기, 데이터셋 5종, 건강 지표 규칙.

**학술 연구**

<span id="ref5"></span>**[5]** AutoOntologyBench: A Task-Grounded Benchmark for Agentic Knowledge Engineering — Minye Shao, Chenghao Xiao, Xingyue Zhao, Yang Long (Durham Univ., SUFE, PUMCH, Alibaba DAMO), arXiv:2611.27734, 2026-11 · [https://arxiv.org/abs/2611.27734](https://arxiv.org/abs/2611.27734) — 19,947 과제·7도메인·9모델. RAG+에이전트 온톨로지 +6.1, 전문가 참조와 13.0 격차.

<span id="ref6"></span>**[6]** BIRD-Interact 리더보드 — BIRD 팀 · [https://bird-interact.github.io/](https://bird-interact.github.io/) — 모호한 사용자 입력을 포함한 대화형 text-to-SQL 벤치마크(README 배지의 출처).

<span id="ref7"></span>**[7]** BEAVER 리더보드 — BEAVER 팀 · [https://beaverbench.github.io/](https://beaverbench.github.io/) — 크고 지저분한 기업형 데이터 웨어하우스 text-to-SQL 벤치마크(README 배지의 출처).

**2차 보도 (미검증)**

<span id="ref8"></span>**[8]** NVIDIA Auto Ontology: Open Semantic Layer for AI Agent SQL — Emergent, 2026 · [https://emergent.sh/news/nvidia-auto-ontology-open-semantic-layer-ai](https://emergent.sh/news/nvidia-auto-ontology-open-semantic-layer-ai) — GTC 발표·오픈소스 공개 시점과 "작성 시간 90% 단축" 주장을 전함(본문 검색 요약 기준, 원문 미열람).

<span id="ref9"></span>**[9]** NVIDIA Auto Ontology: Ground AI Agents in Trusted Data — Royal Cyber, 2026 · [https://www.royalcyber.com/blogs/nvidia-auto-ontology-ai-agents/](https://www.royalcyber.com/blogs/nvidia-auto-ontology-ai-agents/) — 기업 도입 관점의 해설(본문 검색 요약 기준, 원문 미열람).

---

## 11. 학습 퀴즈 {#sec11}

**Q1.** Auto Ontology의 시맨틱 FK 해석에서 "추론한 조인"이 저장되는 조건은?

<details markdown="1"><summary>정답</summary>

선언된 키가 없을 때 임베딩 검색 + LLM으로 후보를 고르고 두 컬럼의 distinct 값으로 확인한 뒤, **실제로 두 컬럼을 조인했을 때 한 행 이상이 반환되어야**(양쪽을 text로 캐스팅해 재시도 포함) 저장한다. 또한 다른 term family의 테이블 복사본을 가리키지 않아야 한다. "LLM이 제안하고 데이터가 확인한다"는 설계 원칙의 대표 사례다.
</details>

**Q2.** 답변 단계에서 언어 모델을 호출하는 것은 무엇이고, 오답을 막는 장치는 무엇인가?

<details markdown="1"><summary>정답</summary>

ReAct 루프의 추론 모델 자체와(선택적) `predict`만 LLM을 부른다. `retrieve`는 임베딩+SQL, `run_sql`·`submit`은 모델 없는 결정적 검사다. 별도의 의도 분류기·SQL 판정기·수리 모델 없이, **카탈로그 대조(모르는 이름 거부, `retrieve`가 안 보여 준 테이블 거부)** 와 **실행 실패 시 모델로 되돌림**이 오류를 거른다. 선택적으로 팬아웃·빈 결과 검사를 켤 수 있다.
</details>

**Q3.** 전문가가 어떤 SQL 속성을 "certify"하면 에이전트의 답변이 바뀌는가?

<details markdown="1"><summary>정답</summary>

아니다. 아키텍처 문서에 따르면 인증은 UI와 검색 결과에 "검토됨"으로 표시할 뿐 **에이전트의 검색 방식은 바꾸지 않는다**. 인증된 정의만 쓰게 하려면 별도 정책이 필요하다. (반면 **수정**은 저장 시 재임베딩되어 다음 질문부터 반영된다.)
</details>

**Q4.** auto-ontology-eval로 잰 "lift"를 온톨로지만의 효과로 해석하면 안 되는 이유는?

<details markdown="1"><summary>정답</summary>

대조군은 "스키마 덤프를 한 프롬프트에, 도구 없이" 주는 반면 처리군은 도구를 쓰며 실행 검증을 반복하는 ReAct 에이전트다. 차이에는 **에이전트 루프·실행 검증의 효과**가 섞인다. 또 BIRD용 SQL 예시·값 앵커를 켜면 처리군만 받는다. 온톨로지의 순수 기여를 보려면 "같은 루프 + 카탈로그만" 대조군이 필요하다.
</details>

**Q5.** AutoOntologyBench 결과가 Auto Ontology 도입에 주는 시사점 두 가지는?

<details markdown="1"><summary>정답</summary>

① 에이전트가 만든 온톨로지는 **RAG 위에 얹을 때** 의미 있는 이득(+6.1)을 주며, 단독으로는 효과가 불안정했다 — 검색과 온톨로지를 함께 쓰는 구조가 맞다. ② 자동 구축 온톨로지는 전문가 온톨로지보다 **13점 낮다** — "Auto는 초안"이라는 README의 입장처럼, 전문가 수정·인증 프로세스를 도입 계획에 반드시 넣어야 한다. (덤으로, 잘 정리된 온톨로지는 성공당 토큰도 가장 적었다.)
</details>
