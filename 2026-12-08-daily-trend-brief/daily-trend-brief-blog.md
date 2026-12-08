---
layout: default
title: "데일리 트렌드 브리프 2026-12-08: 에이전트 하네스·생성형 UI·로컬 추론, 그리고 AI발 암호 쇼크"
date: 2026-12-08
categories: [trends, daily-brief]
tags: [agent-harness, generative-ui, local-inference, post-quantum, qwen4, lean4, arc-agi, neurips-2026, github-trending]
---

# 데일리 트렌드 브리프 — 2026-12-08 (월)

<div class="doc-hero" markdown="1">
**한 줄 요약** — 지난 24~72시간의 큰 줄기는 세 가지다. ① 프런티어 AI가 **암호(Cryptography)** 약점을 찾아냈다는 OpenAI·Anthropic 공동 성명 이후 비트코인 급락과 **포스트 양자 암호(Post-Quantum Cryptography)** 전환 논쟁, ② **에이전트 하네스(Agent Harness)** 가 깃허브 트렌딩의 중심이 됨(Andrew Ng의 OpenWorker, Chrome DevTools MCP 등), ③ **오픈 웨이트(Open-weight)** 경량 MoE(Qwen4-35B-A3B)와 **로컬 추론 엔진(Local Inference Engine)** 의 급부상.

**표기 규칙** — 주요 단어는 `한글(English)`, 핵심 키워드는 `[발음: /IPA/ 한글 근사]`를 함께 적었다.

**신뢰도 주의** — 다수 항목이 2차 보도·자동 생성 다이제스트 기반이다. 원문(1차 출처)이 확인되지 않은 수치는 ⚠️로 표시했다.
</div>

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 | 발음 | 한 줄 설명 |
|---|---|---|
| **Agent Harness** (에이전트 하네스) | /ˈeɪdʒənt ˈhɑːrnɪs/ 에이전트 하-니스 | LLM을 감싸 컨텍스트·도구·가드레일·메모리를 제공하는 "외피 코드". 모델보다 하네스가 성능을 좌우한다는 인식이 확산. |
| **Post-Quantum Cryptography, PQC** (포스트 양자 암호) | /poʊst ˈkwɒntəm krɪpˈtɒɡrəfi/ 포우스트 콴텀 크립타-그러피 | 양자·AI 공격에 견디는 차세대 암호. NSA의 12/2 전환 촉구 + AI 랩 공동 성명으로 단숨에 메인 이슈화. |
| **Generative UI** (생성형 UI) | /ˈdʒɛnərətɪv juː aɪ/ 제너러티브 유-아이 | 모델이 텍스트 대신 UI 컴포넌트를 직접 출력. OpenUI가 "오픈 표준"을 표방하며 트렌딩. |
| **Autoformalization** (자동 형식화) | /ˌɔːtoʊˌfɔːrməlaɪˈzeɪʃən/ 오-토우포-멀라이제이션 | 자연어 수학을 Lean 같은 증명 언어로 자동 변환. DeepMind의 대규모 공개로 화제. |
| **MoE, Mixture-of-Experts** (전문가 혼합) | /ˈmɪkstʃər əv ˈɛkspɜːrts/ 믹스처 어브 엑스퍼츠 | 전체 파라미터 중 일부(Active)만 켜서 추론 비용을 낮추는 구조. 35B 중 ~3B 활성 모델이 표준화되는 추세. |
| **Agent App Store** (에이전트 앱스토어) | /ˈeɪdʒənt æp stɔːr/ | 애플이 앱에 "동반 에이전트"를 묶어 심사하는 방안을 검토 중이라는 보도. |
| **Self-evolving Agents** (자기 진화 에이전트) | /sɛlf ɪˈvɒlvɪŋ/ 셀프 이발빙 | 운영 경험으로 스스로 행동을 갱신하는 에이전트. NeurIPS 2026 워크숍 주제. |

---

## 2. 떠오르는 GitHub 저장소 (2026-12-08 기준 Daily Trending)

| 저장소 | 언어 | 오늘 ★ | 설명 |
|---|---|---|---|
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | Python | +1,704 | 프로세스·폴더 구조를 **ICM 워크스페이스**로 재설계해 주는 **에이전트 스킬(Agent Skill)**. 12/7에도 하루 ~2.8k로 1위. |
| [magnitudedev/magnitude](https://github.com/magnitudedev/magnitude) | Rust | +1,416 | 머신을 프로파일링해 모델을 추천·튜닝하는 **로컬 추론 엔진**. GPU/RAM/SSD에 걸친 **엑스퍼트 스트리밍(Expert Streaming)** 으로 VRAM보다 큰 모델 구동. llama.cpp 대비 최대 ~2배 주장 ⚠️ |
| [thesysdev/openui](https://github.com/thesysdev/openui) | TypeScript | +1,182 | **생성형 UI 오픈 표준**. 스트리밍 친화 언어 OpenUI Lang이 JSON 대비 최대 67% 토큰 절감 주장. MIT. |
| [BitterSecurity/Decepticon](https://github.com/BitterSecurity/Decepticon) | Python | +713 | 레드팀용 **자율 해킹 에이전트(Autonomous Hacking Agent)**. AI 보안 이슈와 맞물려 관심 증가. |
| [jesdga95/basalt](https://github.com/jesdga95/basalt) | C++ | +616 | NVIDIA **Blackwell**[발음: /ˈblækwɛl/ 블랙웰] 최적화 로컬 추론 엔진. |
| [jackwener/OpenCLI](https://github.com/jackwener/OpenCLI) | JS | +576 | 웹사이트를 에이전트용 **CLI**로 바꾸고 로그인된 Chrome을 자동화. |
| [unslothai/unsloth](https://github.com/unslothai/unsloth) | Python | +464 | LLM·확산 모델 로컬 학습/실행 UI. |
| [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | TS | +400 | 코딩 에이전트에 Chrome DevTools를 **MCP**[발음: 엠-씨-피]로 연결. |
| [andrewyng/openworker](https://github.com/andrewyng/openworker) | Python | +241 | Andrew Ng의 로컬 퍼스트 **AI 동료(AI Coworker)** 데스크톱 앱 + Rust/TS **Harness SDK**. DeepLearning.AI 단기 강좌 "Agent Harness Engineering"과 연계. |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | TS | +222 | 멀티 에이전트 **스웜(Swarm)**[발음: /swɔːrm/ 스웜] 하네스. |

**읽는 법** — 상위권 10개 중 7개가 "에이전트를 감싸는 도구"(스킬·하네스·MCP·CLI 브리지)이거나 "로컬에서 모델을 돌리는 엔진"이다. 모델 자체보다 **주변 인프라**에 개발자 관심이 쏠리는 흐름이 지속.

출처: [GitHub Trending](https://github.com/trending?since=daily), [OpenWorker 소개 (DEV)](https://dev.to/arshtechpro/openworker-andrew-ngs-local-first-ai-coworker-explained-for-developers-3hc9), [Agent Harness Engineering 강좌](https://www.deeplearning.ai/short-courses/agent-harness-engineering/), [OpenUI README](https://raw.githubusercontent.com/thesysdev/openui/HEAD/README.md), [Magnitude 요약 (ai-tldr)](https://ai-tldr.dev/releases/magnitudedev-magnitude/), [agents-radar 12/06 다이제스트](https://github.com/kouweizhu/agents-radar/issues/1252)

---

## 3. 주목할 기술·프레임워크

1. **Qwen4-35B-A3B** [발음: /tʃwɛn/ 츠웬(취엔)] — 알리바바 Qwen4 계열 **첫 오픈 웨이트** 모델(12/4). 텍스트·이미지·비디오 입력 **네이티브 멀티모달 MoE**, 컨텍스트 **약 100만 토큰**, Apache-2.0. BF16/FP8/GGUF 제공, transformers·llama.cpp·vLLM·SGLang·MLX에서 Day-0 지원. 활성 파라미터는 3B vs 3.8B로 보도가 엇갈림 ⚠️
   → [TechNode](https://technode.com/2026/12/04/alibaba-opens-qwen4-35b-a3b-with-multimodal-input-and-million-token-context/), [MarkTechPost](https://www.marktechpost.com/2026/12/04/alibaba-qwen4-35b-a3b-open-weight-moe-1m-context/), [The New Stack](https://thenewstack.io/alibaba-qwen4-open-weights/)
2. **기타 오픈 모델** — Ai2 **Molmo 3**(4B/8B 오픈 VLM, 데이터·코드까지 공개), **MolmoWeb 2**(4B/9B/27B 시각 웹 에이전트), InfiX-V1(209B/14B 활성 MoE), Z.AI GLM-5.4(12/2) 등. → [LLM Gateway 타임라인](https://llmgateway.io/timeline), [nocode.mba 트래커](https://www.nocode.mba/ai-release-tracker/2026/12)
3. **Lean 4 대규모 자동 형식화** [발음: /liːn/ 린] — DeepMind가 블로그 없이 GitHub에 "Formal Papers" 공개(12/2~4): 논문 약 2.5만~2.8만 편을 Lean 4로 형식화, 공용 라이브러리 **PaperLib** 포함, 모든 증명은 `sorry` 없이 커널 검증. 다만 "정리 진술 자체의 오역은 증명 검사로 못 잡는다"는 경고도 함께. 약 4%(1,109편)의 "Refuted Key Results" 표기는 *원 논문 오류 주장이 아님*.
   → [officechai](https://officechai.com/ai/google-deepmind-releases-ai-generated-lean-formalizations-of-nearly-28000-math-and-computer-science-papers/), [dealroom](https://dealroom.co/news/179197-deepmind-quietly-releases-25-000-ai-formalised-maths-papers-in-lean-4/)
4. **로컬 추론 엔진 세대교체** — Magnitude(Rust, 자체 GPU 커널 + 오토튜너), basalt(Blackwell 특화). "llama.cpp/Ollama 다음"을 노리는 엔진들이 동시다발로 부상. 앞으로 벤치마크 재현성 확인이 관건.
5. **생성형 UI 표준 경쟁** — OpenUI(Thesys)가 "오픈 표준"을 표방. 기존 JSON 스키마 기반 방식 대비 토큰 효율·스트리밍을 강조. 본 블로그의 [OpenIntelligentUI 서베이](../2026-10-23-open-intelligent-ui/)와 이어 볼 만함.

---

## 4. 지난 24~72시간 주요 뉴스

### 🔐 AI가 찾아낸 암호 약점 → 비트코인 급락, PQC 전환 가속
- OpenAI·Anthropic이 **미공개 모델 테스트 중 인터넷 암호의 약점을 발견**했다는 **공동 성명**(12/5). NIST 포스트 양자 표준에는 영향 없고 "즉각적 위협 아님"이라 밝혔으나 구체 알고리즘·방법은 비공개.
- 미 정부에 사전 보고 → **NSA가 12/2 PQC 전환 촉구** 시 이를 근거로 언급. 두 회사는 자사 시스템을 2027년 상반기~중반까지 PQC로 이전 예정.
- 비트코인은 12/3 **2년 내 최저치** 보도. 비트코인은 **타원곡선 암호(Elliptic Curve Cryptography, ECC)**[발음: /ɪˈlɪptɪk ˈkɜːrv/ 일립틱 커-브] 기반이며 PQC 전환 제안 **BIP-360**은 아직 초안. Coinbase 암호 책임자는 "공포 조장"이라 반박, 이더리움 재단은 미공개 모델 접근을 요청.
- → [Decrypt](https://decrypt.co/384652/ai-found-cryptography-weaknesses-not-an-immediate-threat-say-anthropic-and-openai), [BeInCrypto](https://beincrypto.com/openai-anthropic-encryption-flaws-bitcoin-exposed/), [CryptoSlate](https://cryptoslate.com/bitcoins-next-confidence-boost-could-come-from-ai-companies-revealing-which-attacks-failed/), [Bloomberg Gov](https://news.bgov.com/crypto/cryptos-crisis-of-faith-deepens-as-ai-threatens-to-crack-code)

### 🧩 ARC Prize 2026: ARC-AGI-2 그랜드 프라이즈 수여
- **ARC-AGI-2**[발음: 아크 에이-지-아이 투] 프라이빗 셋 **91.25%**로 그랜드 프라이즈 수상(12/4 발표, 2차 보도 기준 Fields Model 팀) ⚠️. 전년 1위 24.03%에서 폭증, 85% 기준선 통과 팀만 4곳. ARC-AGI-2의 공식 Kaggle 대회는 올해가 마지막이고, **ARC-AGI-3** 그랜드 프라이즈는 미수상.
- → [ARC Prize 2026](https://arcprize.org/competitions/2026), [Complete AI Training](https://completeaitraining.com/news/arc-agi-benchmarks-saturate-as-ai-systems-gain-symbolic/)

### 🍎 애플, "AI 에이전트 앱스토어" 검토 (Bloomberg·Gurman, 12/6)
- 앱 설치 시 **동반 에이전트(Companion Agent)** 를 함께 설치하는 iMessage 확장식 모델 논의. 에이전트가 앱을 우회해 앱스토어 수익(약 200억 달러 규모 언급)을 잠식하는 것을 막으려는 의도로 해석. 2027년 봄부터 에이전트 통합 심사 접수 계획 보도, 애플 미확인.
- → [iClarified](https://www.iclarified.com/104130/apple-considers-an-app-store-for-ai-agents-gurman), [PhoneArena](https://www.phonearena.com/news/apple-discusses-an-app-store-for-ai-agents-as-the-safest-path-past-siri-on-iphone-18-pro_id185388), [Tom's Guide](https://www.tomsguide.com/ai/apple-may-be-building-an-ai-app-store-and-it-could-change-the-iphone-forever)

### 🎓 NeurIPS 2026 진행 중 (12/6–12, 시드니 + 애틀랜타·파리 허브)
- 에이전트 키워드가 워크숍을 장악: **실환경 에이전트의 안전·보안**, **자기 진화 에이전트**, **피지컬 AI용 월드 모델(World Models)**, "더 나은 모델 ≠ 더 나은 에이전트"를 주장하는 엑스포 토크 등. 공식 리캡은 폐막 후 예상.
- → [NeurIPS 2026 워크숍 목록](https://neurips.cc/virtual/2026/events/workshop), [Google at NeurIPS 2026](https://research.google/conferences-and-events/google-at-neurips-2026-sydney/), [Salesforce at NeurIPS 2026](https://www.salesforce.com/ai-research/neurips-2026/)

### 📰 단신 (2차 보도, 교차 검증 미완 ⚠️)
- Anthropic CEO, **AI 일시 중지(AI Pause)** 는 중국 포함 "글로벌"일 때만 지지 — [Fox News](https://foxnews.com/live-news/ai-tech-race-boom-innovation-us-china-december-7)
- YouTube, **완전 AI 생성 음악**의 구독 수익 배분 축소(금지는 아님)
- 중국 연계 해커가 미 정부망 침투에 AI 도구 활용 정황, 미·대만의 대중 AI 서버 불법 반출 공동 조사
- "AI 직원" 스타트업 Viktor, 1억 달러 투자 유치
- → 종합: [digestai W50](https://digestai.news/week/2026-W50), [AI.info Daily 12/07](https://ai.info/daily/2026-12-07), [AgenticFeeder 12/07](https://agenticfeeder.com/archive/2026-12-07/headlines/)

---

## 5. 이번 주 관전 포인트

- **PQC**: AI 랩들이 "어떤 시스템이 공격을 버텼는지" 공개할지, 비트코인 BIP-360 논의 속도.
- **하네스 표준화**: OpenWorker Harness SDK·ruflo·ECC 등 하네스 계층이 사실상 새 프레임워크 시장으로 — 본 블로그 [Harness² 해부](../2026-11-30-harness-squared/)와 연결.
- **로컬 추론 벤치마크 재현**: Magnitude·basalt의 "2배" 주장 검증 여부.
- **NeurIPS 폐막(12/12)** 후 베스트 페이퍼·에이전트 메모리/에이전틱 RL 논문 리캡.

> 수집 한계: 일부 뉴스 사이트(theneuron.ai, thecodew.com)는 이 세션의 네트워크 정책상 접근 불가해 검색 요약만 반영했다.
