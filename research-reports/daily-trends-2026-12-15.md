# 데일리 트렌드 리서치 — 2026-12-15

> 조사 시점: 2026-12-15 20:05 UTC · 관심 도메인: AI 에이전트 / LLM / 개발자 도구
> 표기 규칙: 한국어 설명 + 주요 단어 영어 원문 병기 + 주요 키워드는 [영어 발음] 표기

---

## TL;DR — 오늘의 한 줄

**"말하면 컴퓨터가 알아서 움직이는" 음성·화면 제어 에이전트(Computer-Use Agent)가 OpenAI(Skydive)와 Google(Gemini Agent)에서 같은 날 동시에 소비자용으로 공개됐습니다.** 오픈소스 쪽은 새 모델보다 **에이전트 하네스·컨텍스트 최적화·스킬(Skills)** 도구가 계속 강세입니다.

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 (원문) | 발음 | 설명 |
|---|---|---|
| **Computer Use** (컴퓨터 사용 에이전트) | [컴퓨러 유즈] | AI가 화면을 보고 마우스·키보드를 직접 조작. Skydive, Gemini Agent, 오픈소스 Freefall까지 하루 사이에 쏟아짐 |
| **Voice-first Computing** (음성 우선 컴퓨팅) | [보이스 퍼스트 컴퓨팅] | 타이핑 대신 말로 PC를 조작하는 인터페이스. Axios는 "음성 컴퓨팅 전환점"으로 평가 |
| **Persistent Mode** (지속 실행 모드) | [퍼시스턴트 모드] | GPT-6.3 Astra가 도입. 하나의 요청에 수 시간~24시간 이상 에이전트가 계속 작업 |
| **Context Engineering** (컨텍스트 엔지니어링) | [컨텍스트 엔지니어링] | 도구 출력을 컨텍스트 창 밖으로 빼거나 압축·영속화. context-mode, claude-mem 등이 급상승 |
| **Agent Skills** (에이전트 스킬) | [에이전트 스킬즈] | 개발 방법론을 설치형 스킬 패키지로 배포. superpowers, mattpocock/skills 상승 |
| **Agent Interoperability / Gatekeeping** (에이전트 상호운용·문지기) | [인터오퍼러빌리티] / [게이트키핑] | 영국 CMA가 Meta의 WhatsApp 경쟁 에이전트 차단을 조사. 플랫폼이 타사 에이전트를 막을 수 있는지가 규제 쟁점화 |
| **CPU for Agentic AI** (에이전트용 CPU 컴퓨트) | [에이전틱 에이아이] | Cloudflare 86억 달러 계약, 앞선 Akamai–Anthropic 계약 모두 GPU가 아닌 **CPU** 인프라 중심 → 에이전트 실행(툴 호출·샌드박스)용 수요 |
| **Autonomous Red Teaming** (자율 레드팀) | [오토너머스 레드 티밍] | 공격 시뮬레이션 에이전트(Decepticon) 급상승 + 사이버 특화 모델(GLM-5.3 Flash Cybersecurity, Kimi K3.1 Pro Cyber) 연이어 출시 |

---

## 2. 떠오르는 GitHub 저장소 (Emerging Repositories)

> 출처: GitHub Search API(12월 생성 저장소, 스타 순) + 일일 트렌딩 다이제스트(ai-radar, agents-radar, gitstock). 스타 수는 조사 시점 기준 근사치.

### 🔥 일일 상승폭 상위 (12/15 기준)

| 저장소 | 오늘 증가 | 한 줄 설명 |
|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | +3,188★ | HTML로 작성 → MP4로 렌더링하는 오픈소스 AI 비디오 에디터. "코드로 영상 만들기(Video-as-Code)" [비디오 애즈 코드] |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | +1,689★ | 레드팀용 자율 해킹 에이전트(Autonomous Hacking Agent). 허가된 침투 테스트 자동화 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 일 +1.1~1.3K★ | "가장 게으른 시니어 개발자처럼 생각하게" 만드는 에이전트 프롬프트/하네스 — 과잉 구현(over-engineering) 억제 |
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | +970★ | 툴 출력이 코딩 에이전트의 컨텍스트 창(Context Window)을 오염시키지 않게 막는 로컬 플러그인 |
| [mattpocock/skills](https://github.com/mattpocock/skills) | +904★ | Matt Pocock의 `.agents` 디렉터리에서 추출한 엔지니어링 스킬 모음 |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) | +671★ (누적 ~273K) | 오픈모델 연구소 Nous Research의 범용 에이전트. 연구소의 소비자 에이전트 진출 상징 |
| [obra/superpowers](https://github.com/obra/superpowers) | +589★ | 에이전트 스킬 프레임워크 + 소프트웨어 개발 방법론 |
| [shiyu-coder/Kronos](https://github.com/shiyu-coder/Kronos) | +321★ | 금융 시계열(K-line) 파운데이션 모델(Foundation Model) |

### 🌱 12월 신규 생성 중 스타 상위

| 저장소 | 스타 | 생성일 | 설명 |
|---|---|---|---|
| [wrong-nebula/sculta](https://github.com/wrong-nebula/sculta) | ~28K | 12/02 | 1.2MB 순수 Rust 3D 모델링 엔진, **AI 에이전트용 headless Blender 대체**. B-rep [비-렙] 모델링 + CLI |
| [tiann/iDroid](https://github.com/tiann/iDroid) | ~13.9K | 12/09 | "앱을 열면 iOS 안" — Android에서 iOS 앱 환경 실행 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | ~5.3K | **12/15 (오늘)** | **OpenAI Skydive의 오픈소스 대안**. macOS용 음성+화면 에이전트, 모델 무관(model-agnostic) |
| [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) | ~7.7K | 12/06 | "게임하며 무엇이든 배우기" — 학습 콘텐츠를 게임으로 생성 (홍콩대 HKUDS) |
| [sai2fast/zword](https://github.com/sai2fast/zword) | ~3.1K | 12/07 | AI 에이전트용 리버스 엔지니어링 엔진. 바이너리 전체를 초 단위로 디컴파일 |
| [QwenLM/Qwen-SVG](https://github.com/QwenLM/Qwen-SVG) | ~3.3K | 12/08 | Alibaba Qwen 팀의 SVG(벡터 그래픽) 생성 모델/도구 |
| [MiniMax-AI/MFlashKV](https://github.com/MiniMax-AI/MFlashKV) | ~3.2K | 12/05 | MiniMax의 KV 캐시(KV Cache) [케이브이 캐시] 최적화 — 장문맥 추론 효율화 |
| [ACE-Music/ACE-Music-V1-Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) | ~2.7K | 12/11 | 로컬에서 텍스트→전곡 생성, 재생 속도보다 빠른 스트리밍. **루프형(looped) 2B 언어모델** 기반 |
| [Covex-Code/covex-neuron](https://github.com/Covex-Code/covex-neuron) | ~3.5K | 12/05 | AWS Trainium용 vLLM 기반 프로덕션 LLM 추론 엔진 + NKI 커널 |
| [xikhar/pixelcore](https://github.com/xikhar/pixelcore) | ~3.0K | 12/04 | 픽셀아트 게임·애니메이션 제작용 Agent Skill |

**읽는 법:** "에이전트가 쓸 도구"(sculta·zword·pixelcore), "에이전트의 컨텍스트를 아끼는 도구"(context-mode), "에이전트의 습관을 고치는 스킬"(ponytail·skills·superpowers)이라는 세 갈래가 뚜렷합니다. 새 범용 LLM보다 **에이전트 주변 도구(tooling)** 에 관심이 몰리고 있습니다.

---

## 3. 주목할 기술·프레임워크 (Rising Technologies)

1. **실시간 Computer-Use 인터페이스** [컴퓨러 유즈] — Skydive는 기존 OpenAI 컴퓨터 사용 기능 대비 응답 속도 17배(기본), 26배(Fastest 티어)라고 주장. Google도 Duplex 기반 전화 걸기 + Password Manager 로그인까지 묶은 소비자 에이전트를 출시. → "에이전트 UX의 병목은 지능이 아니라 **지연시간(latency)** [레이턴시]"라는 흐름.
2. **장시간 자율 실행(Long-horizon Autonomy)** [롱 호라이즌] — GPT-6.3 Astra의 Persistent Mode(24시간+). 에이전트 체크포인트·상태 관리·비용 통제가 새 엔지니어링 과제가 됩니다.
3. **네이티브 오디오·비디오 지각(Native AV Perception)** — GPT-6.3 Astra가 처음으로 음성·영상을 별도 파이프라인 없이 직접 처리.
4. **Skills as Packages** [스킬즈 애즈 패키지즈] — 프롬프트/방법론을 설치 가능한 스킬로 배포하는 생태계(superpowers, mattpocock/skills, pixelcore).
5. **루프 트랜스포머의 실전 투입(Looped Transformers)** [룹트 트랜스포머] — ACE-Music V1 Flash가 루프형 2B LM을 사용. 이 블로그의 [루프 트랜스포머 글](../2026-11-30-looped-transformers/)과 연결되는 실제 사례.
6. **에이전트용 CPU 인프라** — Cloudflare(86억 달러/7년, 그중 약 79억 달러가 CPU 컴퓨트), Akamai–Anthropic(116억 달러/7년). GPU 학습 다음 단계로 **에이전트 실행용 CPU·샌드박스** 수요가 커지는 신호.

---

## 4. 지난 24~72시간 주요 뉴스 (Notable News)

| 날짜 | 뉴스 | 핵심 |
|---|---|---|
| 12/14 | **OpenAI, Skydive 출시** [스카이다이브] | ChatGPT 데스크톱(macOS)에서 화면을 보고 음성·텍스트로 컴퓨터를 실시간 조작. Pro·Business Premium 먼저, Windows 버전은 개발 중. 스크린샷·영상·음성을 저장하지 않는다고 밝힘. ChatGPT/Codex 사용량 한도를 공유해 헤비 유저는 몇 시간 만에 주간 한도 소진 가능 — [OpenAI](https://openai.com/index/meet-skydive/), [TechCrunch](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/), [CNBC](https://www.cnbc.com/2026/12/14/openai-rolls-out-skydive-lets-users-control-computer-by-talking-to-it.html), [Axios](https://www.axios.com/2026/12/14/openai-skydive-speech-computing) |
| 12/14 | **Google, 개인용 Gemini Agent 출시** [제미나이 에이전트] | Gemini 앱의 새 Agent 탭. 미국·캐나다·호주·**한국**에서 무료로 먼저 출시. 질문·계획·백그라운드 심부름을 하나의 긴 대화로 처리하고, Duplex로 전화 예약, Password Manager로 사이트 로그인(사용자 허락 시) — [tech-ish](https://tech-ish.com/2026/12/14/google-gemini-agent-launch-free/), [TestingCatalog](https://www.testingcatalog.com/google-launches-proactive-gemini-agent-in-the-gemini-app/) |
| 12/14 | **Cloudflare, 86억 달러+ AI 컴퓨트 계약** | 미국 AI 기업(비공개)과 7년 계약, 약 79억 달러가 CPU 컴퓨트 — [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000063/net8k12142026exhibit991.htm) |
| 12/11 | **OpenAI GPT-6.3 Astra** [아스트라] | 네이티브 오디오·비디오, Codex/Responses API용 Persistent Mode, Terminal-Bench 4.1 67.3%. GPT-6.2 Astra 이후 약 한 달 만. 사이버보안 "critical" 등급 — [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/), [SiliconANGLE](https://siliconangle.com/2026/12/11/openai-launches-flagship-gpt-6-3-model-with-efficiency-video-processing-improvements/), [VentureBeat](https://venturebeat.com/ai/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode) |
| 12/09~ | **영국 CMA, Meta의 WhatsApp 타사 에이전트 차단 조사** | Meta 자체 에이전트 Muse가 11/23 영국 출시 후 경쟁 에이전트 접근 차단 의혹. CMA는 임시 조치(interim measures)를 "고려 중(minded to)" — **아직 최종 명령 아님** — [GOV.UK](https://gov.uk/government/news/cma-launches-investigation-into-meta-preventing-rival-ai-agents-being-used-via-whatsapp) |
| 12/14 | **영국, AI 안전 경고** | 영국 정치인 Burnham이 "위험한 AI 사고가 몇 주 안에 일어날 수 있다"고 경고 — [ITV](https://itv.com/news/2026-12-14/burnham-warns-dangerous-ai-incident-could-be-weeks-away) |
| 12월 초 | **모델 출시 러시** | Qwen4-35B-A3B(12/4), GLM-5.4(12/2), GLM 5.3 Flash Cybersecurity·Kimi K3.1 Pro Cyber(12/8), Nano Banana 3(12/8), Gemini Transcribe 1(12/10) — [LLM Gateway 타임라인](https://llmgateway.io/timeline) (집계 사이트 기준, 일부 미검증) |

### ⚠️ 확인되지 않은 항목
- **DeepSeek V4.1 Flash 1214** (12/14, 에이전트 속도 개선): 집계 사이트에만 등장, DeepSeek 공식 발표는 찾지 못함. 직전 확인된 버전은 [V4.1-Flash-1017](https://the-decoder.com/deepseek-v4-1-flash-1017-beats-larger-rivals-in-agentic-tasks-while-once-again-massively-cutting-per-task-costs/).
- **Perplexity 350억 달러 가치평가**: 확인된 최신 보도는 8월의 "Nvidia, 300억 달러+ 가치로 투자 논의" 수준 — [SiliconANGLE](https://siliconangle.com/2026/08/24/nvidia-reportedly-eyes-another-investment-in-perplexity-ai-at-a-30b-valuation/).
- **Kling 45초 영상 생성**, **Brad Smith(Microsoft) 규제 강화 촉구**, **G20 마이애미 AI 거버넌스 논의**: 다이제스트에만 언급, 원문 미확인.

---

## 5. 이 블로그 관점의 후속 리서치 후보

- **Skydive vs Gemini Agent vs Freefall 비교** — 12/09 [모바일 에이전트 지형도](../2026-12-09-mobile-agents/)의 데스크톱판 후속편으로 적합.
- **Persistent Mode와 장시간 에이전트 하네스** — 체크포인트, 비용 상한, 사람 개입(human-in-the-loop) 설계.
- **context-mode / ponytail 해부** — "컨텍스트 다이어트"와 "과잉 구현 억제" 하네스 패턴.

---

### 출처 (Sources)
- OpenAI — [Meet Skydive](https://openai.com/index/meet-skydive/), [Introducing GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- [TechCrunch](https://techcrunch.com/2026/12/14/openais-skydive-offers-high-speed-voice-controlled-computer-use/) · [CNBC](https://www.cnbc.com/2026/12/14/openai-rolls-out-skydive-lets-users-control-computer-by-talking-to-it.html) · [Axios](https://www.axios.com/2026/12/14/openai-skydive-speech-computing) · [The Decoder](https://the-decoder.com/openai-launches-skydive-to-let-chatgpt-control-computers-via-live-video/) · [The National](https://www.thenationalnews.com/future/technology/2026/12/15/openai-launches-skydive-as-fastest-way-for-ai-to-operate-a-computer/)
- [tech-ish — Gemini agent](https://tech-ish.com/2026/12/14/google-gemini-agent-launch-free/) · [TestingCatalog](https://www.testingcatalog.com/google-launches-proactive-gemini-agent-in-the-gemini-app/) · [Longbridge](https://longbridge.com/en/news/308825240)
- [SiliconANGLE — GPT-6.3](https://siliconangle.com/2026/12/11/openai-launches-flagship-gpt-6-3-model-with-efficiency-video-processing-improvements/) · [VentureBeat](https://venturebeat.com/ai/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode) · [9to5Mac](https://9to5mac.com/2026/12/11/openai-gpt-6-3-astra-announcement/)
- [Cloudflare 8-K](https://www.sec.gov/Archives/edgar/data/0001477333/000147733326000063/net8k12142026exhibit991.htm) · [TechCrunch — Anthropic/Akamai](https://techcrunch.com/2026/09/25/anthropic-to-pay-akamai-11-6-billion-over-seven-years-in-cloud-deal/)
- [GOV.UK — CMA 조사](https://gov.uk/government/news/cma-launches-investigation-into-meta-preventing-rival-ai-agents-being-used-via-whatsapp) · [CMA 사건 페이지](https://gov.uk/cma-cases/suspected-abuse-of-a-dominant-position-by-meta-in-relation-to-its-treatment-of-third-party-ai-assistants-and-agents-on-its-whatsapp-platform-in-the-uk)
- [ITV](https://itv.com/news/2026-12-14/burnham-warns-dangerous-ai-incident-could-be-weeks-away) · [LLM Gateway timeline](https://llmgateway.io/timeline)
- 트렌딩: [ai-radar 12/15](https://github.com/HuggerHustle/ai-radar/issues/482) · [agents-radar 12/14](https://github.com/kouweizhu/agents-radar/issues/1374) · [gitstock 12/13](https://gitstock.org/trending/2026-12-13)
- 참고: [The Neuron 12/15](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-15-2026/) · [aienews 12/15](https://aienews.org/digest/2026-12-15/) (세션 네트워크 제한으로 본문 직접 확인 불가)
