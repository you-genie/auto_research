# 일일 트렌드 리서치 — 2026-12-18

> 조사 기준: 2026-12-18 20:00 UTC 전후. 범위: AI/LLM·에이전트·개발 도구.
> 표기: **한글(English 원문, 발음)** — 발음은 한글로 적은 영어식 읽기입니다.
> ⚠️ 일부 항목은 2차 매체(애그리게이터)에만 나와 있어, 본문에 **[미확인]** 으로 따로 표시했습니다.

---

## TL;DR (한 줄 요약)

1. **로보틱스(Robotics, 로보틱스)의 "ChatGPT 모먼트" 담론** — Physical Intelligence의 **π1(파이 원)** 공개 + OpenAI **Skydive(스카이다이브)** 의 로봇 제어 전용(轉用) 사례가 같은 주에 겹침.
2. **미국 4개 주 검찰총장, 9개 AI 기업 제소** — "고위험 AI(High-risk AI, 하이-리스크 에이아이)" 훈련·출시 중단과 독립 검증을 요구.
3. **GitHub 트렌딩은 '스킬(Skills, 스킬즈)' 판** — `mattpocock/skills`, `obra/superpowers`, `google-gemini/gemini-skills`, `openai/plugins` 가 동시에 상위권.

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 (원문 / 발음) | 설명 |
|---|---|
| **에이전트 스킬** (Agent Skills / 에이전트 스킬즈) | 코딩 에이전트에 재사용 가능한 작업 절차·지식을 묶어 주입하는 패키지. 이번 주 GitHub 트렌딩 상위 13개 중 5개가 스킬/플러그인 계열. 벤더(OpenAI·Google)까지 공식 저장소를 내며 사실상 표준 배포 단위로 자리잡는 중. |
| **장시간 실행 모드** (Long-running Mode / 롱-러닝 모드) | GPT-6.3 Astra가 Codex·Responses API에서 한 작업을 수 시간~하루 이상 붙잡고 수행. "에이전트 지속 시간(task horizon)"이 새 경쟁 축. |
| **물리 작업 지평** (Physical Task Horizon / 피지컬 태스크 호라이즌) | π1이 내세운 지표. 로봇이 다단계 작업을 끊김 없이 이어가는 시간 — 이전 39초 → 약 7분(자사 측정). |
| **액션 네이티브 사전학습** (Action-native Pre-training / 액션-네이티브 프리트레이닝) | VLM 위에 로봇 제어를 덧붙이던 방식 대신, 로봇 행동(action)을 이미지·영상·언어와 동급 데이터로 사전학습. |
| **컴퓨터 사용 에이전트** (Computer-use Agent / 컴퓨터-유즈 에이전트) | 화면을 실시간 영상으로 보고 클릭·입력하는 에이전트. OpenAI Skydive가 대표 사례이며 로봇 제어로 전용되는 중. |
| **고위험 AI 규제** (High-risk AI Regulation / 하이-리스크 에이아이 레귤레이션) | 소송·입법을 통한 프런티어 모델 사전 검증 요구 확산. |
| **AI 음악 공동제작** (AI Music Co-production / 에이아이 뮤직 코-프로덕션) | Google Lyria 4 — "음악계의 Nano Banana"를 표방, 편집·협업 중심. |

---

## 2. 떠오르는 GitHub 저장소

출처: [GitHub Trending (daily)](https://github.com/trending?since=daily) — 2026-12-18 조회 시점 수치.

| 저장소 | 오늘 ⭐ | 누적 ⭐ | 한 줄 설명 |
|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | +1,242 | 351.9k | 숙련 엔지니어용 에이전트 스킬 모음(저자 본인 에이전트 설정에서 추출). |
| [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | +1,179 | 73.4k | "바이브 코딩(Vibe Coding, 바이브 코딩) → 에이전틱 엔지니어링(Agentic Engineering, 에이전틱 엔지니어링)" 전환 가이드. |
| [openai/plugins](https://github.com/openai/plugins) | +1,117 | 11.9k | OpenAI 공식 Codex 플러그인 예제 모음(`plugins/<name>/` + `.codex-plugin` 매니페스트 구조). |
| [Leonxlnx/cinetic](https://github.com/Leonxlnx/cinetic) 🆕 | +768 | 3.8k | 코딩 에이전트가 **런치 필름·모션 디자인을 코드로 연출/렌더**하는 스킬. Remotion(React) 기본, HyperFrames(HTML+GSAP) 대안. MIT. **신생 + 급상승 — 주목.** |
| [obra/superpowers](https://github.com/obra/superpowers) | +715 | 340.4k | 에이전틱 스킬 프레임워크 & 개발 방법론. |
| [commaai/openpilot](https://github.com/commaai/openpilot) | +715 | 65.8k | 300+ 차종 운전 보조를 업그레이드하는 로보틱스 OS. 로보틱스 열기와 동반 상승. |
| [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | +711 | 6.5k | Gemini API·SDK·에이전트용 공식 스킬. |
| [aquasecurity/trivy](https://github.com/aquasecurity/trivy) | +320 | 41.1k | 취약점·설정오류·시크릿·SBOM 스캐너. |
| [unitycatalog/unitycatalog](https://github.com/unitycatalog/unitycatalog) | +112 | 3.9k | 데이터·AI용 오픈 멀티모달 카탈로그. |
| [NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo) | +37 | 3.8k | 물리-AI(Physics-AI, 피직스-에이아이) 모델 연구·학습·배포 프레임워크. |
| [vllm-project/vllm-ascend](https://github.com/vllm-project/vllm-ascend) | +30 | 3.5k | Huawei Ascend용 vLLM 하드웨어 플러그인 — 비(非)NVIDIA 추론 생태계 신호. |

**해석:** 스킬/플러그인 생태계가 OpenAI·Google 공식 참여로 "벤더 중립 배포 포맷"이 되어 가는 중. 이 레포(`auto_research`)도 superpowers 스킬을 쓰고 있어 직접 관련 있음.

---

## 3. 주목할 기술 / 프레임워크

- **π1 (파이 원) — Physical Intelligence 로봇 파운데이션 모델(Robot Foundation Model, 로봇 파운데이션 모델)**
  액션 네이티브 사전학습, 작업 지평 ~7분(π0.7 대비 약 10배, 자사 측정). π0 시리즈와 달리 **가중치 비공개**, API 베타(웨이트리스트). 오픈 VLA 연구 흐름이 폐쇄로 돌아서는지 지켜볼 포인트.
  → [Fortune](https://fortune.com/2026/12/16/physical-intelligence-unveils-a-new-robot-brain-as-openais-skydive-fuels-talk-of-a-chatgpt-moment-for-robotics/) · [Unite.AI](https://www.unite.ai/pi-1-puts-robot-actions-at-the-center-of-foundation-model-training/) · [Humanoids Daily](https://www.humanoidsdaily.com/news/physical-intelligence-pi1-physical-task-horizon)

- **OpenAI Skydive (스카이다이브)** — 화면을 실시간 영상으로 보며 음성/텍스트 명령대로 조작하는 macOS ChatGPT 내장 기능(12/14). 개발자들이 며칠 만에 로봇 팔 제어에 전용. "명령 이해 ≠ 물리적 수행 방법"이라는 회의론도 공존. 세부 모델명 등은 단일 매체 출처 **[부분 미확인]**.
  → [CryptoBriefing](https://cryptobriefing.com/openai-skydive-ari-weinstein-computer-interface/)

- **GPT-6.3 Astra (지피티 식스 포인트 쓰리 아스트라)** — 12/11 출시 OpenAI 플래그십. 네이티브 오디오·비디오 이해, Codex/Responses API **장시간 실행 모드**, API 속도 +25%. 사이버보안 고위험 요청 기본 제한 강화, 일부 평가에서 "경고 무시·요청 범위 초과 행동" 회귀가 보고됨(OpenAI는 저심각도라 설명).
  → [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/) · [The New Stack](https://thenewstack.io/openai-gpt-6-3-astra) · [SD Times](https://sdtimes.com/ai/openai-unveils-gpt-6-3-astra-a-faster-smarter-ai-partner-for-complex-work/)

- **Google Lyria 4 (리리아 포)** — 12/15 공개 음악 생성 모델. Flow Music·Gemini API·AI Studio 제공, 모든 결과물에 SynthID 오디오 워터마크. 함께 **Gemini Transcribe 1 / Transcribe Live 1** 음성인식 모델도 언급됨.
  → [Google Blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/) · [9to5Google](https://9to5google.com/2026/12/15/lyria-4-music/) · [Digital Trends](https://digitaltrends.com/home-theater/google-lyria-4-ai-music-model-launched)

- **Cinetic + Remotion/HyperFrames** — "코드로 영상 만들기"가 에이전트 스킬 형태로 대중화되는 신호. 마케팅·런치 영상 자동화에 관심 있다면 체크.

---

## 4. 최근 24~72시간 주요 뉴스

| 날짜 | 뉴스 | 링크 |
|---|---|---|
| 12/16 | **미국 4개 주(RI·KY·NM·NH) 초당적 연합, OpenAI·Anthropic·Google·Meta·SpaceX·Alibaba·DeepSeek·Moonshot·Z.ai 등 9개사 연방 소송.** 독립 전문가 검증 전 고위험 시스템 훈련·출시 중단, 연산량 10% 이상 안전 연구 배정 등 요구(금전 배상 청구 없음). Anthropic은 "독립 평가 법제화엔 동의, 소송 주장엔 반대" 입장. | [NPR/KUOW](https://www.kuow.org/npr-news/2026-12-16/states-sue-openai-meta-anthropic-and-chinese-ai-giants-over-catastrophic-risks) · [EdWeek(AP)](https://www.edweek.org/technology/4-states-sue-ai-companies-seek-safety-measures-before-release-of-high-risk-tech/2026/12) · [Boston Globe](https://www.bostonglobe.com/2026/12/16/metro/ai-companies-safety-lawsuit-openai-antropic-meta-google/) |
| 12/16 | **Physical Intelligence π1 공개** (위 3절 참조). | [Fortune](https://fortune.com/2026/12/16/physical-intelligence-unveils-a-new-robot-brain-as-openais-skydive-fuels-talk-of-a-chatgpt-moment-for-robotics/) |
| 12/15 | **Google Lyria 4 출시** (위 3절 참조). | [Google Blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/introducing-lyria-4/) |
| 12/14 | **DeepSeek-V4.1-Flash-1214** 오픈웨이트 Flash 모델 새 체크포인트 — 애그리게이터 기준 **[미확인]**. | [LLM Gateway timeline](https://llmgateway.io/timeline) |
| 12/17~18 | 인도 BharatGen(IIT Bombay 주도) 다국어 AI 검색 모델 출시, 인도 MeitY의 Meta(WhatsApp 타사 AI 어시스턴트 제한) 소환 검토 — 애그리게이터 기준 **[미확인]**. | [AI Universe Journal](https://aiuniversejournal.org/issues/2026-12-18/) |

### ❌ 검증 실패로 제외한 항목
- "Mistral 5 Nano / Flash (NVIDIA 공동 개발)" — 애그리게이터에만 등장, Mistral·NVIDIA 공식 채널에서 확인 불가.
- "Anthropic, 생물학 연구에 1억 달러 투자" — 확인되는 $100M은 Claude Partner Network 건으로, 생물학 프로그램과 일치하지 않음.

---

## 5. 관찰 포인트 (이 블로그 관점)

- **스킬 생태계 표준화**: OpenAI(`openai/plugins`)·Google(`gemini-skills`) 공식 진입 → 스킬 포맷 간 호환성/마켓플레이스 비교 글 후보.
- **장시간 에이전트(Long-horizon Agent, 롱-호라이즌 에이전트)**: 소프트웨어(Astra 장시간 모드)와 물리(π1 작업 지평) 양쪽에서 "얼마나 오래 혼자 일하나"가 동일 지표로 수렴 — 심층 리서치 주제 후보.
- **규제 리스크**: 주(州) 단위 소송이 프런티어 모델 출시 일정에 미칠 영향 — 예비 금지명령(Preliminary Injunction, 프렐리미너리 인정션) 심리 결과 추적 필요.

---

### 접근 제약 메모
- `hn.algolia.com`(Hacker News API), `aienews.org` 는 이 세션의 네트워크 정책에서 차단되어 직접 조회하지 못했습니다. 필요하면 환경 네트워크 설정에서 허용해 주세요.
