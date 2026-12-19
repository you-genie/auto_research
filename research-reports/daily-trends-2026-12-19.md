# 데일리 트렌드 리서치 — 2026-12-19 (UTC)

> 대상 기간: 2026-12-16 ~ 12-19 (최근 24~72시간 중심)
> 표기 규칙: **한글 (English 원문, [영어 발음])**
> ⚠️ 출처의 상당수가 뉴스 요약 사이트(aggregator)입니다. 공식 발표로 확인된 항목에는 ✅, 단일/2차 출처만 있는 항목에는 ⚠️를 붙였습니다.

---

## 0. 한 줄 요약 (TL;DR)

- **오픈 웨이트 (Open-weight, [오픈 웨잇])** 경쟁이 다시 뜨거워졌습니다. 미스트랄 (Mistral, [미스트랄])이 엔비디아와 함께 만든 **Mistral 5 Flash / Nano**를 공개했습니다(12/17). 둘 다 1M 토큰 컨텍스트를 지원합니다.
- **AI 과학 (AI for Science)**: 앤트로픽 (Anthropic, [앤쓰로픽])이 **Claude Conjectures**를 발표했습니다(12/17). AI가 생성한 생물학 가설을 모은 공개 카탈로그이며, 검증 연구에 최대 1억 달러를 지원합니다.
- **실시간 멀티모달 (Real-time Multimodal, [리얼타임 멀티모들])**: 씽킹 머신즈 (Thinking Machines, [씽킹 머신즈])가 **Inkling Interaction** 프리뷰를 열었습니다(12/17). 듣기·보기·말하기·툴 호출을 동시에 처리합니다.
- **규제 (Regulation, [레귤레이션])**: 미국 4개 주가 OpenAI·Google·Meta·Anthropic 등을 상대로 소송을 냈습니다(12/16). "고위험 AI 출시 전 독립 감시인 지정"을 요구합니다.
- **GitHub**: 지난주에 이어 **에이전트 스킬 (Agent Skills, [에이전트 스킬즈])**, **AI 보안/레드팀 에이전트**, **코드로 만드는 영상**이 트렌딩 상위를 차지했습니다.

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 (영문, [발음]) | 설명 | 왜 뜨는가 |
|---|---|---|
| **에이전트 스킬 (Agent Skills, [에이전트 스킬즈])** | 에이전트가 필요할 때 불러 쓰는 재사용 가능한 지침과 스크립트 묶음 | mattpocock/skills, gemini-skills, agentic-awesome-skills가 동시에 트렌딩에 올랐습니다. Claude Code·Codex·Gemini CLI 사이에서 스킬이 사실상 공통 포맷이 되어 가고 있습니다 |
| **오픈 웨이트 MoE (Mixture-of-Experts, [믹스처 오브 엑스퍼츠])** | 전체 파라미터 중 일부 전문가(expert)만 활성화하는 구조 | Mistral 5 Flash는 전체 422B 중 24B만 활성화합니다. "중국 외 최상위 오픈 모델" 경쟁이 붙었습니다 |
| **풀 듀플렉스 (Full-duplex, [풀 듀플렉스])** | 듣는 동안에도 말하고, 상대가 끼어드는 것도 처리하는 대화 방식 | Inkling Interaction, Gemini 4 Live, GPT-Live-1이 지연시간(latency)으로 경쟁하고 있습니다 |
| **오토노머스 레드팀 (Autonomous Red Team, [오토노머스 레드 팀])** | 정찰→침투→권한 상승까지 자동으로 수행하는 공격 시뮬레이션 에이전트 | Decepticon, hexstrike-ai 등 보안 에이전트가 주간·월간 트렌딩 상위에 있습니다. 이중 용도(dual-use) 논란도 함께 커지고 있습니다 |
| **AI 생성 가설 (AI-generated Conjectures, [컨젝처스])** | AI가 대규모 데이터에서 찾아낸 과학적 가설을 사람이 검증하는 흐름 | Claude Conjectures의 "genome gazing([지놈 게이징])" 기법이 화제가 됐습니다 |
| **결정 모델 (Decision Models, [디시전 모델즈])** | 텍스트 대신 선택지별 확률 점수를 출력하는 비생성형 모델 | Gemini Decision 2(12/15), Nemotron 3.5 Decision 등이 나왔습니다 ⚠️ |
| **로컬 퍼스트 (Local-first, [로컬 퍼스트])** | 클라우드 없이 내 기기에서 먼저 동작하는 앱 설계 | anarlog(회의 노트), antirez/ds4(로컬 추론 엔진)가 트렌딩에 올랐습니다 |

---

## 2. 떠오르는 GitHub 저장소

GitHub Trending(일간) 페이지에서 12/19에 직접 확인했습니다 ✅. 주간·월간 수치는 gitstock.org 집계를 인용했습니다 ⚠️.

| 저장소 | 언어 | 설명 | 지표 |
|---|---|---|---|
| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | TypeScript | 코딩 에이전트가 연출하는 **코드 기반 시네마틱 런치 영상·모션 디자인 (Motion Design, [모션 디자인])** 생성기 | 오늘 ★1,319 (일간 1위급) |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Shell | TypeScript 교육자 Matt Pocock이 실제로 쓰는 엔지니어용 에이전트 스킬 모음 | 오늘 ★1,170 |
| [fastrepl/anarlog](https://github.com/fastrepl/anarlog) | Rust | 회의 봇 없이 쓰는 **로컬 퍼스트 AI 회의 노트** | 오늘 ★598 |
| [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Python | Gemini API/SDK용 공식 스킬 모음. 구글도 '스킬' 포맷에 합류했습니다 | 오늘 ★464 |
| [0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai) | Python | AI 에이전트가 150개 이상의 보안 도구를 쓰게 해 주는 **MCP (Model Context Protocol, [엠씨피])** 서버 | 오늘 ★334 |
| [google/GNM](https://github.com/google/GNM) | Python | 파라메트릭 인체 모델과 인지 스택 생태계. 첫 공개는 GNM Head | 오늘 ★329 |
| [NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo) | Python | **물리 AI (Physics-AI, [피직스 에이아이])** 모델 학습·배포 프레임워크 | 오늘 ★305 |
| [antirez/ds4](https://github.com/antirez/ds4) | C | Redis 창시자 antirez가 만든 DeepSeek 4 Flash/Pro 로컬 추론 엔진 (Metal/CUDA/ROCm) | 오늘 ★95 |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | Python | LangGraph 기반 멀티 에이전트 **자율 레드팀** 도구(Apache-2.0). 소유 조직은 PurpleAILAB로 표기된 곳도 있어 확인이 필요합니다 | 주간 ★약 8.9k ⚠️ |
| [pingdotgg/t3code](https://github.com/pingdotgg/t3code) | TypeScript | Claude Code·Codex 등을 어느 컴퓨터나 폰에서든 원격 조종하는 도구 | 월간 ★약 40.8k ⚠️ |

**관찰 포인트**: "스킬 저장소"(mattpocock, google-gemini, sickn33)와 "보안 에이전트"(Decepticon, hexstrike-ai, ARTEX)라는 두 축이 몇 주째 이어지고 있습니다.

---

## 3. 주목할 기술 / 프레임워크

1. **Mistral 5 (코드명 NemoChonk, [니모청크]) ✅**
   - Flash: 422B 전체 / 24B 활성, H100 8장 또는 B200 2장 필요. Nano: 95B / 약 6.7B 활성, H100 1장으로 구동됩니다.
   - 1M 컨텍스트에 텍스트·이미지 입력을 지원합니다. 라이선스는 수정 MIT이며, 연매출 10억 달러 이상 기업과 MaaS 사업자는 별도 계약이 필요합니다.
   - Artificial Analysis 지수는 Flash 약 40, Nano 약 36입니다. **중국 외 최상위 오픈 웨이트**라는 포지셔닝입니다.
2. **Inkling Interaction (Thinking Machines) ✅**
   - 듣기·영상 보기·말하기·MCP 툴 호출을 **동시에** 처리합니다. 뒷단에서는 Inkling 2 Small이 대화 중에 다이어그램과 슬라이드를 생성합니다.
   - 첫 오디오까지 걸리는 시간(TTFA)은 0.55초로, Gemini 4 Live(0.41초)보다 느립니다. 현재는 미국 무료 플레이그라운드와 API 대기열만 열려 있습니다.
3. **에이전트 스킬 표준화**
   - Anthropic Skills, Gemini Skills, Codex가 같은 포맷으로 수렴하고 있습니다. 개인 스킬 저장소를 만들어 공개하는 흐름이 계속 이어지는 중입니다.
4. **Gemini 4 Helium (헬리움, [힐리엄]) ⚠️ 미발표**
   - Antigravity 코드에서 `gemini-helium-medium` 문자열이 발견됐습니다(12/17). Gemini 4 계열의 Flash-Lite 급으로 추정됩니다. 구글은 아직 공식 발표하지 않았습니다.

---

## 4. 최근 24~72시간 주요 뉴스

| 날짜 | 뉴스 | 신뢰도 | 링크 |
|---|---|---|---|
| 12/17 | **Anthropic, Claude Conjectures 공개**: Claude 에이전트가 생성한 생물학 가설 수백 건(제3자 집계로는 약 270건)을 공개했습니다. 4건은 예비 실험으로 지지됐으며, 새로운 RNA 가이드 DNA 절단 효소 계열 'FRIDGE'가 여기에 포함됩니다. 최대 1억 달러 규모의 연구 지원금도 함께 발표했습니다 | ✅ | [anthropic.com/conjectures](https://anthropic.com/conjectures) · [Interesting Engineering](https://interestingengineering.com/ai-robotics/claude-conjectures-genome-search-biological-discoveries) |
| 12/17 | **Mistral 5 Flash/Nano 오픈 웨이트 프리뷰** (NVIDIA 협업). 가중치는 토렌트로 먼저 풀린 뒤 Hugging Face에 올라왔습니다 | ✅ | [TechCrunch](https://techcrunch.com/2026/12/17/mistral-takes-aim-at-chinas-open-ai-dominance-with-two-new-models/) · [Mistral Docs](https://docs.mistral.ai/models/mistral-5-flash) |
| 12/17 | **Thinking Machines, Inkling Interaction 프리뷰** 공개 | ✅ | [thinkingmachines.ai](https://thinkingmachines.ai/news/inkling-interaction/) |
| 12/16 | **미국 4개 주(KY·NM·NH·RI)가 AI 기업들을 제소**했습니다. 대상은 OpenAI, Anthropic, Google, Meta, SpaceX(xAI), DeepSeek, Alibaba 등입니다. 금전 배상 대신 회사가 비용을 대고 회사는 통제하지 못하는 **독립 감시인 (Independent Monitor, [인디펜던트 모니터])** 지정을 요구합니다 | ✅ | [Boston Globe](https://www.bostonglobe.com/2026/12/16/metro/ai-companies-safety-lawsuit-openai-antropic-meta-google/) · [EdWeek](https://www.edweek.org/technology/4-states-sue-ai-companies-seek-safety-measures-before-release-of-high-risk-tech/2026/12) |
| 12/18 | Microsoft·Amazon이 백악관 자발적 AI 안전 협약에 합류 | ⚠️ 요약 사이트 | [AIBriefs](https://aibriefs.news/briefing/2026-12-18) |
| 12/18 | Apple–Micron, 85억 달러 규모 메모리 칩 계약 | ⚠️ 요약 사이트 | [Vector Wire](https://vectorwire.ai/daily/2026-12-18) |
| 12/18 | Meta 루이지애나 AI 데이터센터 때문에 Entergy가 가스 발전소 7기 건설을 제안 | ⚠️ 요약 사이트 | [aitimes.fyi](https://aitimes.fyi/edition/2026-12-18) |
| 12/11 | (참고·1주 전) **GPT-6.3 Astra** 출시. Terminal-Bench 4.1에서 67.3%(OpenAI 자체 발표), 작업당 약 4.40달러 | ✅ (회사 발표 수치) | [MarkTechPost](https://www.marktechpost.com/2026/12/12/openai-gpt-6-3-astra-release/) · [The New Stack](https://thenewstack.io/openai-gpt-6-3-astra) |

### 확인되지 않은 항목 (보류)
- **GPT-Live-1.2**(풀 듀플렉스 영상): 릴리스 타임라인 사이트에만 나옵니다. 공식 자료로 확인되는 것은 GPT-Live-1(9/10, 음성 전용)뿐입니다.
- **Gemini Helium / Gemini Titanium**: 유출과 추측 단계입니다.

---

## 5. 다음에 지켜볼 것 (Watchlist)

- Gemini 4 Helium 정식 출시 여부. 선례(Neon)를 보면 코드 발견 후 수일 안에 출시될 수 있습니다.
- 4개 주 소송에 대한 법원의 가처분(Preliminary Injunction, [프릴리미너리 인정션]) 판단
- Mistral 5 정식판과 독립 벤치마크
- Claude Conjectures 중 실험 검증이 추가로 나오는지 여부

---

### 출처 (Sources)
- GitHub Trending: https://github.com/trending (2026-12-19 직접 조회)
- gitstock 주간/월간: https://gitstock.org/trending/weekly/2026-12-19 , https://gitstock.org/trending/monthly/2026-12-18
- Mistral 5: https://thenextweb.com/news/mistral-5-nano-flash-open-weight-nvidia , https://ai-tldr.dev/releases/mistral-5-flash-nano-preview/
- Claude Conjectures: https://anthropic.com/conjectures , https://letsdatascience.com/news/anthropic-releases-claude-conjectures-catalog-with-up-to-100-5ac7bf0c
- Inkling Interaction: https://thinkingmachines.ai/news/inkling-interaction/ , https://testingcatalog.com/thinking-machines-opens-inkling-interaction-playground
- 4개 주 소송: https://techstartups.com/2026/12/16/openai-anthropic-meta-google-spacex-and-others-sued-by-four-u-s-states-over-ai-safety-risks/
- Gemini Helium: https://testingcatalog.com/google-prepares-gemini-helium-and-antigravity-agents-menu
- Decepticon: https://ossinsight.io/analyze/BitterSecurity/Decepticon
- 12/18 다이제스트: https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-18-2026/ , https://killtheai.com/news/top-10-ai-news-today-december-18-2026/
