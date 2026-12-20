# 데일리 트렌드 리서치 — 2026-12-20 (UTC)

> 범위: AI/LLM · 에이전트(Agent) · 개발자 도구 중심. 표기 형식: **한글 설명 (English 원문, [발음])**
> ⚠️ 일부 항목은 뉴스 애그리게이터(aggregator) 기반이며, 원문 미확인 항목은 별도로 표시함.

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 | 발음 | 한 줄 설명 |
|---|---|---|
| **에이전트 하네스 (Agent Harness)** | [에이전트 하-니스] | 모델 가중치는 그대로 두고 프롬프트·도구·메모리·스킬 등 "모델을 감싸는 틀"을 개선하는 흐름. Google `harness2`, `jcode`, `OpenHack` 등이 동시에 트렌딩. |
| **에이전트 스킬 (Agent Skills)** | [에이전트 스킬즈] | Claude Code·Codex·Cursor·Gemini CLI에서 재사용 가능한 스킬 묶음. `agentic-awesome-skills`(3,800+개 스킬)가 하루 600+ 스타. |
| **AI 커널 자동 생성 (AI-written Kernels)** | [에이아이 리튼 커널즈] | 모델이 처음 보는 하드웨어용 GPU/가속기 커널을 직접 작성·최적화. OpenAI × Etched 사례가 화제. |
| **루프라인 (Roofline)** | [루프-라인] | 하드웨어 연산량·메모리 대역폭 한계로 계산한 성능 천장. "97% of roofline"이 이번 주 핵심 숫자. |
| **로컬 우선 (Local-first)** | [로컬 퍼-스트] | 클라우드 없이 내 기기에서 돌리는 AI 도구 — 회의 노트(`anarlog`), 음성 복제(`VoiceStudio`), 로컬 추론(`ds4`). |
| **검증 가능한 지식 공유 (Verifiable Knowledge Sharing)** | [베리파이어블 날리지 셰어링] | 에이전트 간 지식을 해시(SHA-256)로 고정·검증해 주고받는 개념 (`knolo-core`). |
| **파라메트릭 휴먼 모델 (Parametric Human Model)** | [파라메트릭 휴-먼 모들] | 정체성·표정·포즈를 파라미터로 제어하는 3D 인체 모델. Google GNM 공개로 급부상. |
| **AI 안전장치/프런티어 개발 제한 (Safeguards)** | [세이프가-즈] | 모델 제공사가 특정 고위험 요청(사이버, 프런티어 AI 개발 등)을 차단·다운그레이드하는 정책 논쟁. |

---

## 2. 주목할 GitHub 저장소 (2026-12-20 Daily Trending 기준)

| 저장소 | 언어 | ⭐ 총 / 오늘 | 설명 |
|---|---|---|---|
| [google/GNM](https://github.com/google/GNM) | Python | 3,975 / **+1,241** | Google의 **GNM (Generative aNthropometric Model, [제너러티브 앤스로포메트릭 모들])**. 첫 공개는 3D 머리 모델 *GNM Head* — 정체성·표정·포즈 제어, 눈알·치아·혀 포함. Apache 2.0, NumPy/JAX/PyTorch/TF 백엔드, WebXR 데모. [프로젝트 페이지](https://google.github.io/GNM/) · [80.lv 기사](https://80.lv/articles/google-open-sources-gnm-head-3d-parametric-human-head-model) |
| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) | TypeScript | 6,607 / **+1,368** | 코드로 시네마틱 런치 영상·모션 디자인을 생성 (오늘 최다 증가). |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | Python | 52,668 / +613 | 3,823+개 에이전트 스킬 모음 (Claude Code, Codex, Cursor, Gemini CLI). |
| [fastrepl/anarlog](https://github.com/fastrepl/anarlog) | Rust | 11,608 / +532 | 로컬 우선 AI 회의 노트패드. |
| [openhackai/OpenHack](https://github.com/openhackai/OpenHack) | TypeScript | 2,748 / +512 | 오픈소스 침투 테스트(펜테스트, Pentest [펜-테스트]) 하네스. |
| [google-research/harness2](https://github.com/google-research/harness2) | Python | 30,787 / +357 | **Harness² ([하-니스 스퀘어드])** — 에이전트 하네스를 재귀적으로 개선하는 프레임워크 (arXiv:2610.14224). 벤더 보고 기준 WorkBuddy-Bench 최대 +11.5pt. 연구용·Linux/Python 3.12 전용. |
| [HiveForensics-AI/knolo-core](https://github.com/HiveForensics-AI/knolo-core) | JavaScript | 723 / +326 | 에이전트 간 지식을 "Knowledge Image"로 묶어 SHA-256으로 고정·검증. 벡터 DB 불필요, `@knolo/mcp`로 Claude Code 등에 MCP 서빙. *신생 프로젝트 — 주시 대상.* |
| [antirez/ds4](https://github.com/antirez/ds4) | C | 25,010 / +202 | Redis 창시자 antirez의 DeepSeek 4 Flash/PRO 로컬 추론 엔진 (Metal·CUDA·ROCm). |
| [1jehuang/jcode](https://github.com/1jehuang/jcode) | Rust | 22,986 / +180 | 멀티 에이전트용 고성능 코딩 에이전트 하네스. |
| [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | TypeScript | 23,266 / +91 | **AG-UI (Agent-User Interaction Protocol, [에이지-유아이])** — 에이전트를 프런트엔드에 붙이는 표준 프로토콜. |

---

## 3. 주시할 떠오르는 기술 / 프레임워크

1. **재귀적 하네스 최적화 (Recursive Harness Optimization)** — Harness²처럼 "가중치 학습 없이 하네스만 개선"하는 접근이 GLM-5 등에서 두 자릿수 개선을 보고. 단, 과제당 에이전트를 여러 번 돌리므로 **비용(cost)** 검토 필수.
2. **에이전트 프로토콜 계층 (Agent Protocol Stack)** — MCP ([엠씨피], 도구 연결) + AG-UI (UI 연결) + 검증 가능한 지식 팩(Knolo) 조합이 점점 표준 스택화.
3. **AI 기반 하드웨어 소프트웨어 포팅 (AI-driven Hardware Bring-up)** — 학습 데이터에 없는 새 칩(Etched Sohu)에서 모델이 문서만 보고 커널을 작성. 엔비디아 외 가속기 생태계의 진입 장벽을 낮출 가능성.
4. **3D 디지털 휴먼 오픈 모델 (Open Digital Human Models)** — GNM이 FLAME 계열 기존 모델의 대안으로 부상 가능. 아바타·co-speech gesture·VR 연구와 직접 연결.
5. **로컬 추론 엔진 (Local Inference Engines)** — `ds4` 등 특정 모델 전용 경량 C 엔진 트렌드 지속.

---

## 4. 지난 24시간 주요 뉴스

- **OpenAI × Etched: 모델이 작성한 커널이 루프라인 97% 도달 (12/18 발표, 이번 주 확산)** — Etched 칩 아키텍처는 학습 데이터에 없었고, 문서만 제공받아 28시간 만에 Gated MLA 커널을 작성·최적화 (코사인 유사도 >0.999). 별도로 Kimi-K3 프리필(prefill) 처리량 +14.2%. ⚠️ 루프라인 계산 방식·E2E 속도 향상은 미공개. [OpenAI](https://openai.com/index/faster-inference-with-etched/) · [Unite.AI](https://www.unite.ai/openai-models-optimize-inference-on-unfamiliar-etched-hardware/) · [RuntimeWire](https://runtimewire.com/article/openai-says-its-models-built-an-etched-kernel-that-hit-97-of-its-estimated)
- **Anthropic 차기 Opus, LLM 사전학습(Pretraining [프리-트레이닝]) 관련 요청 차단 보도** — 데이터·토크나이저·아키텍처·옵티마이저·스케일링 관련 요청을 차단하고 Opus 5.5로 넘긴다는 애그리게이터 보도. ⚠️ **공식 문서 미확인**. 배경: 6월 Fable 5의 "조용한 다운그레이드(silent downgrade)" 논란 이후 명시적 폴백으로 전환한 전례 있음. [AI Weekly](https://aiweekly.co/ai-news-today/edition/2026-12-20) · [Fortune(6월 배경)](https://fortune.com/2026/06/11/anthropic-fable-5-silent-downgrade-backlash-national-security-transparency/) · [Simon Willison(6월 배경)](https://simonwillison.net/2026/Jun/11/anthropic-walks-back-policy/)
- **ServiceNow AI Platform 샌드박스 탈출(Sandbox Escape [샌드박스 이스케이프]) 취약점 CVE-2026-138442 패치** — 에이전트 샌드박스 보안 이슈 지속. [AI Weekly](https://aiweekly.co/ai-news-today/edition/2026-12-20)
- **美 대형 유통사, AI 챗봇 장난감 판매 중단** — Amazon·Walmart·eBay·Macy's가 US PIRG 보고서 이후 철수. [AI Weekly](https://aiweekly.co/ai-news-today/edition/2026-12-20)
- **트럼프, AI 태스크포스 "Super Intelligence Force" 공식 발표** (ABC News 인용 보도). [AI Universe Journal](https://aiuniversejournal.org/issues/2026-12-20/)
- **Pew 조사: 2026년 미국인의 AI 인식 악화, 30세 미만이 반발 주도.** [AI Weekly](https://aiweekly.co/ai-news-today/edition/2026-12-20)
- **(참고) 12월 모델 릴리스 트래커** — GPT-6.3 Astra(12/11), GPT-Live 1.2(12/18), Gemini Transcribe 1, Molmo 3(Ai2, 4B/8B), InfiX-V1(209B MoE, 14B 활성) 등. ⚠️ 커뮤니티 트래커 기반, 날짜 교차검증 필요. [llmgateway](https://llmgateway.io/timeline/2026) · [nocode.mba](https://www.nocode.mba/ai-release-tracker/2026/12)

---

## 요약 (TL;DR)

- 오늘의 키워드는 **"하네스(Harness)"** — 모델이 아니라 모델을 감싸는 틀을 개선하는 프로젝트들이 GitHub 트렌딩을 장악.
- **Google GNM**(3D 머리 모델 오픈소스)이 하루 +1,200 스타로 급부상 — 디지털 휴먼/제스처 연구자는 확인 권장.
- **OpenAI의 "AI가 처음 보는 칩의 커널을 짰다"** 발표가 하드웨어·컴파일러 커뮤니티 화제.
- Anthropic 사전학습 요청 차단설은 **미확인 보도** — 공식 발표 대기.

### 수집 한계
- `news.ycombinator.com`, `huggingface.co`, `aiweekly.co`, `dailycited.com`은 세션 네트워크 정책상 직접 접근 불가 → 검색 결과 요약으로 대체.
