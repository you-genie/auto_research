# 데일리 트렌드 리서치 — 2026-12-13

> 조사 기준 시각: 2026-12-13 20:05 UTC · 범위: 지난 24~72시간 (12/8 ~ 12/13)
> 표기법: **한글 (English 원문, [영어 발음])**
> ⚠️ 벤치마크·성능 수치는 대부분 **벤더 자체 발표**이며 독립 검증 전입니다.

---

## 한눈에 보기 (TL;DR)

| # | 항목 | 한 줄 요약 |
|---|------|-----------|
| 1 | **GPT-6.3 Astra** | OpenAI 새 플래그십. 네이티브 오디오·비디오 인식, 24시간짜리 지속 모드 (Persistent mode) |
| 2 | **TensorFlow 유지보수 모드** | Google이 TF 2.22를 마지막 기능 릴리스로 발표. 신규 작업은 Keras 3 / JAX / TorchTPU로 |
| 3 | **Nano Banana 3** | Google 이미지 모델. 객체 단위 편집·레이어·8K 업스케일 |
| 4 | **Gemini Transcribe 1** | 8시간 배치 음성 전사, 93개 언어, WER 2.2% |
| 5 | **Dario Amodei, TIME 올해의 인물** | Anthropic CEO가 2026 Person of the Year로 선정 |
| 6 | **Microsoft의 AI 안전 법안 제안** | 프런티어 모델에 정부의 출시 전 의무 안전성 평가 요구 |
| 7 | **에이전트 스킬/컨텍스트 도구 강세** | GitHub 트렌딩 상위를 `context-mode`, `ponytail`, `security-audit-skill`이 차지 |

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 (원문) | 발음 | 설명 |
|---------------|------|------|
| 지속 모드 (**Persistent Mode**) | [퍼-**시**스턴트 모드] | 한 작업을 최대 하루 동안 붙잡고 수행하는 장기 실행 에이전트 모드. GPT-6.3 Astra가 도입 |
| 네이티브 멀티모달 인식 (**Native Audio/Video Perception**) | [**네**이티브 **오**디오 **비**디오 퍼-**셉**션] | 텍스트로 변환하지 않고 소리·영상을 직접 이해하는 방식 |
| 컨텍스트 엔지니어링 (**Context Engineering**) | [**컨**텍스트 엔지-**니**어링] | 도구 출력이 컨텍스트 창 (context window)을 잡아먹지 않게 관리하는 기법. 이번 주 GitHub 1위 |
| 에이전트 스킬 (**Agent Skills**) | [**에**이전트 스킬즈] | 코딩 에이전트에 붙이는 재사용 가능한 작업 지침 패키지. 보안 감사·코드 최소화 스킬 급부상 |
| 유지보수 모드 (**Maintenance Mode**) | [**메**인터넌스 모드] | 신규 기능 없이 버그·보안 수정만 하는 단계. TensorFlow가 진입 |
| 루프 트랜스포머 (**Loop / Looped Transformer**) | [**룹**트 트랜스-**포**-머] | 같은 레이어를 반복 실행해 파라미터 대비 성능을 높이는 구조. Z.ai GLM-5.4가 채택 (이 레포 11/30 글 참고) |
| 프런티어 모델 안전성 평가 (**Frontier Model Safety Testing**) | [프런-**티**어 **모**델 **세**이프티 **테**스팅] | 정부가 최상위 모델 출시 전 위험성을 평가하자는 규제 논의 |
| 객체 단위 편집 (**Object-level Editing**) | [**압**젝트 **레**벨 **에**디팅] | 이미지의 특정 객체만 분리해서 수정. Nano Banana 3의 핵심 기능 |

---

## 2. 주목할 GitHub 저장소

GitHub Trending (Daily) 기준. 대부분 **코딩 에이전트 생태계** 관련입니다.

| 저장소 | 언어 | ⭐ 전체 / 오늘 | 설명 |
|--------|------|---------------|------|
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | JS | 38.8k / +1,067 | 도구 출력을 로컬 샌드박스 (sandbox) + SQLite FTS5에 저장하고, 에이전트는 필요한 부분만 검색해서 가져옴. 315KB → 5.4KB (약 98% 절감, 자체 수치). Claude Code·Codex·Gemini CLI 지원. **라이선스는 ELv2**라 재배포 시 주의 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | JS | 211.7k / +1,323 | "가장 게으른 시니어 개발자"처럼 행동하게 만드는 프롬프팅 스킬. 코드를 덜 쓰는 쪽을 택하되 보안·데이터 손실·접근성은 양보하지 않음. 코드량 약 54% 감소 (자체 수치) |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | JS | 86.9k / +835 | 12/9에 전면 재작성. 오케스트레이션 (orchestration)은 스크립트로 처리하고, 각 취약점은 별도 모델이 재검증. 약 500개 공격 유형, 451개 케이스 벤치마크 포함. 감사 1회에 모델 비용 $15~100 예상. MIT |
| [koala73/worldmonitor](https://github.com/koala73/worldmonitor) | TS | 94.0k / +606 | 지정학·시장·리스크를 실시간으로 보여주는 대시보드. REST API와 MCP 서버 제공 |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | Python | 271.6k / +579 | 사용자에 맞춰 적응하는 에이전트. 꾸준히 상위권 (이 레포 5/22 글 참고) |
| [AlexsJones/llmfit](https://github.com/AlexsJones/llmfit) | Rust | 40.1k / +193 | 명령 한 줄로 내 하드웨어에서 돌아가는 모델·프로바이더를 찾아줌 |
| [abhinavxd/libredesk](https://github.com/abhinavxd/libredesk) | Go | 4.1k / +247 | 단일 바이너리로 셀프호스팅하는 고객지원 데스크. 규모 대비 증가세가 빠름 |
| [KeygraphHQ/shannon](https://github.com/KeygraphHQ/shannon) | TS | 53.3k / +78 | 소스코드를 분석하고 실제 익스플로잇 (exploit)까지 시도해 취약점을 검증하는 AI 펜테스터 |

> 💡 **패턴**: 상위권은 "모델 자체"가 아니라 **에이전트 하네스 (harness)를 보강하는 도구**들입니다. 컨텍스트 절약, 출력 최소화, 검증 가능한 보안 감사처럼, 에이전트의 **비용과 신뢰성**을 다루는 도구로 관심이 옮겨가고 있습니다.

---

## 3. 떠오르는 기술 & 프레임워크 (모니터링 추천)

### 🔹 TorchTPU [토치 티-피-유]
- Google이 TensorFlow를 유지보수 모드로 돌리면서 대안으로 공식 제시한 **TPU에서 PyTorch를 돌리는 경로**.
- 3월(TF 2.21)엔 "그냥 PyTorch"를 권했는데 12월엔 TorchTPU로 바뀜 → Google이 PyTorch 생태계를 TPU로 끌어오려는 신호.
- 함께 볼 것: **Keras 3** (멀티 백엔드 API), **LiteRT** [라이트 알-티] (TensorFlow Lite 후속, 온디바이스용).

### 🔹 장기 실행 에이전트 (Long-running Agents)
- GPT-6.3 Astra의 Persistent mode(최대 24시간), Terminal-Bench 4.1 67.3%(OpenAI 발표).
- 코딩 에이전트 평가가 "한 번에 답하기"에서 "하루 동안 작업 완수하기"로 이동 중.

### 🔹 검증 루프가 붙은 보안 스킬 (Verified Security Audits)
- Cloudflare 스킬 재작성의 핵심: **찾는 모델과 검증하는 모델을 분리**. 탐지 결과를 기계가 읽는 형식 (machine-readable)으로 내보냄.
- Microsoft 정책 제안, GPT-6.3 Astra의 사이버보안 "Critical" 등급과 함께 보면 **AI 보안 역량이 정책·제품의 중심 의제**가 된 흐름.

### 🔹 루프 트랜스포머 상용화
- Z.ai **GLM-5.4** (11/23 출시)가 "레이어를 두 번 실행해서 2~3T 파라미터급 모델과 경쟁"을 내세움. 단, **오픈 웨이트 (open weights)는 아직 공개 전** ("safety hardening 이후"라고만 밝힘).

---

## 4. 지난 24~72시간 주요 뉴스

### 🤖 모델 & 제품
- **[12/11] OpenAI GPT-6.3 Astra 출시** — GPT-6.2 Astra가 혹평받은 지 약 한 달 만에 나온 후속작. Sam Altman은 "6.2에 사람들이 싫어한 부분이 분명히 있었다"고 언급. 네이티브 오디오·비디오 인식, API 가격은 6.2와 동일, `gpt-6.3-astra`. 안전 등급은 사이버보안 **Critical**, 자기개선·생물·화학 **High**.
  → [CNBC](https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html) · [VentureBeat](https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode) · [OpenAI Community](https://community.openai.com/t/introducing-gpt-6-3-astra-with-stronger-coding-native-audio-and-video-understanding-and-persistent-mode/1429732)
- **[12/10] Google Gemini Transcribe 1 / Transcribe Live 1** — 요청당 최대 8시간, 93개 언어, 단어 단위 타임스탬프, 커스텀 어휘 1,000개. WER 2.2%(이전 2.6%), 약 $0.19/시간.
  → [Google Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/)
- **[12/8] Google Nano Banana 3** — 객체 단위 편집, 투명 배경, 레이어드 SVG, 8K 업스케일. API ID는 `gemini-nano-banana-3`. SynthID와 C2PA 출처 표시 적용.
  → [Google Blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) · [9to5Google](https://9to5google.com/2026/12/08/nano-banana-3-launch/)
- **[12월] Microsoft MAI Code 2.1 발표** — Artificial Analysis 코딩 에이전트 지수 (Coding Agent Index) 53점으로 GPT-6.2 Astra와 동률. 아직 **공개 API는 없고** GitHub Copilot과 Foundry 탑재 예정이라고만 발표.
  → [Crypto Briefing](https://cryptobriefing.com/microsoft-mai-code-2-1-coding-agent-index/) · [InfoWorld](https://www.infoworld.com/article/4250152/microsoft-launches-mai-code-2-models-to-challenge-openai-and-anthropic-in-ai-coding.html)

### 🛠 개발 생태계
- **[12/9~10] TensorFlow 2.22, 유지보수 모드 진입** — 신규 기능 개발 종료(서비스 종료는 아님). 종료 시점은 미정.
  → [Google Developers Blog](https://developers.googleblog.com/whats-new-in-tensorflow-222/) · [Help Net Security](https://www.helpnetsecurity.com/2026/12/10/tensorflow-2-22-released/)
- **[12/9] Cloudflare security-audit-skill 재작성 공개**
  → [Cloudflare Blog](https://blog.cloudflare.com/new-security-audit-skill/)

### 🏛 정책 & 업계
- **[12/10] TIME 2026 올해의 인물: Dario Amodei** (Anthropic CEO). 2025년 "Architects of AI" 공동 선정에 이어 이번엔 단독 선정. 12/18 특별호 발행.
  → [The Next Web](https://thenextweb.com/news/dario-amodei-time-person-of-the-year-2026) · [ABC7](https://abc7news.com/story/anthropic-ceo-san-francisco-native-dario-amodei-named-times-2026-person-year/20142185/)
- **[12/8] Microsoft Brad Smith, 의무 안전성 평가 법안 제안** — 2027년 상반기 입법 촉구. 프런티어 모델의 출시 전 정부 평가, 위험 모델 출시 중단 권한, 중대 사고는 72시간 내 신고. 영국 AISI를 평가 기관 모델로 제시.
  → [GeekWire](https://geekwire.com/2026/microsoft-calls-for-ai-safety-law-that-would-let-the-government-halt-dangerous-model-releases) · [BNN Bloomberg](https://www.bnnbloomberg.ca/business/2026/12/08/microsoft-president-urges-mandatory-safety-testing-for-advanced-ai/)
- **기타 단신** (2차 출처 기반, 추가 확인 필요): 삼성의 리벨리온 (Rebellions) 지분 투자 검토(기업가치 약 $3.8B), 미 법무부의 AI 칩 중국 밀반출 기소, Nvidia CEO 연봉 $1 조정.
  → [AI Weekly](https://aiweekly.co/ai-news-today)

---

## 5. 이 레포 관점에서 후속 리서치 후보

1. **GPT-6.3 Astra Persistent mode 해부**: 24시간 에이전트의 상태 관리와 컨텍스트 압축 방식 (기존 `agent-architecture`, `model-agent-api-session-memory` 글과 연결됨).
2. **context-mode vs 기본 컴팩션 (compaction)**: 도구 출력을 밖으로 빼는 방식의 실제 효과 비교.
3. **TensorFlow → Keras 3 / JAX / TorchTPU 마이그레이션 가이드** (기존 `llm-training-frameworks` 글 보강).
4. **GLM-5.4 루프 트랜스포머**: 기존 `looped-transformers` 글에 상용 사례로 추가.

---

### 확인 한계
- `news.ycombinator.com`, `huggingface.co`는 이 세션의 네트워크 정책에서 차단돼 Hacker News와 HF Trending Papers는 확인하지 못했습니다.
- 모델 릴리스 일부(예: LLM Gateway 타임라인의 "Abliterated" 변형 등)는 공식 출처로 검증되지 않아 제외했습니다.

### Sources
- https://github.com/trending?since=daily
- https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html
- https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode
- https://developers.googleblog.com/whats-new-in-tensorflow-222/
- https://www.helpnetsecurity.com/2026/12/10/tensorflow-2-22-released/
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/
- https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/
- https://blog.cloudflare.com/new-security-audit-skill/
- https://github.com/mksglu/context-mode
- https://github.com/DietrichGebert/ponytail
- https://cryptobriefing.com/microsoft-mai-code-2-1-coding-agent-index/
- https://thenextweb.com/news/dario-amodei-time-person-of-the-year-2026
- https://geekwire.com/2026/microsoft-calls-for-ai-safety-law-that-would-let-the-government-halt-dangerous-model-releases
- https://letsdatascience.com/news/zai-launches-glm-54-its-first-loop-transformer-flagship-7b50e4c7
- https://aiweekly.co/ai-news-today
- https://llmgateway.io/timeline
