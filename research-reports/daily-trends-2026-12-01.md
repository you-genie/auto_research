# 데일리 트렌드 브리핑 — 2026-12-01 (화)

> 대상 기간: 2026-11-30 ~ 12-01 (지난 24~48시간) · 분야: AI/LLM, 에이전트, 개발 도구
> 검증 수준: 뉴스는 웹 검색 결과(2차 보도) 기준이며, GitHub 스타 수는 GitHub API로 직접 확인했습니다(12/01 기준).

---

## 한 줄 요약

**"프런티어 랩들이 스스로 브레이크를 밟은 날."** Anthropic은 차기 모델 학습을 최소 6주 연기했고, OpenAI는 같은 날 '역량 임계치(capability threshold)별 안전장치' 공동 기준을 제안했습니다. 기술 쪽에서는 Anthropic이 Claude를 이용해 **포스트 양자 암호(PQC)** 격자 문제에 대한 이론적 공격을 발표해 보안 업계가 술렁였습니다.

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 (영문 / 발음) | 설명 |
|---|---|
| **AI 개발 감속 / AI Slowdown** (에이 아이 슬로우다운) | Anthropic·OpenAI 양사가 동시에 "속도 조절 + 정부 규제"를 공개 지지. 2026년 말 정책 담론의 핵심 키워드. |
| **역량 임계치 / Capability Threshold** (커패빌리티 스레숄드) | OpenAI 제안의 핵심 개념. 새로운 역량 단계를 넘기 *전에* 안전장치를 입증해야 한다는 원칙. 고정값이 아니라 정렬 기술 발전에 따라 "진화하는 상한(evolving caps)". |
| **포스트 양자 암호 / Post-Quantum Cryptography, PQC** (포스트 퀀텀 크립토그래피) | 양자컴퓨터에도 안전하도록 설계된 암호. 미국 표준 **ML-KEM**(엠엘-켐), **ML-DSA**(엠엘-디에스에이)가 **구조화 격자(Structured Lattice)** 문제에 기반. |
| **격자 기반 암호 / Lattice-based Cryptography** (래티스 베이스드) | 이번 Anthropic 논문의 대상. "실용 키 크기에선 기존 방법보다 훨씬 느리지만, 점근적(asymptotic)으로는 더 빠른" 알고리즘 발견. |
| **에이전트 스킬 / Agent Skills** (에이전트 스킬즈) | GitHub 신규 레포의 상당수가 "Claude Code·Codex·Cursor용 스킬" 형태. 앱이 아니라 *스킬 패키지*가 배포 단위가 되는 흐름. |
| **컴퓨터 사용 / Computer Use** (컴퓨터 유즈) | OS 접근성 트리(Accessibility Tree)·모바일 시뮬레이터 등을 에이전트가 직접 조작하는 레포가 급상승. |
| **궤도 데이터센터 / Orbital Data Center** (오비탈 데이터 센터) | Nvidia–SpaceX의 우주용 Vera Rubin 모듈 논의가 계속 화제. |

---

## 2. 주목할 GitHub 레포지토리

### 2-1. 이미 대세 (누적 스타 기준, 12/01 GitHub API 확인)

| 레포 | ⭐ | 한 줄 설명 |
|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 330k | 에이전트 **스킬 프레임워크(Agentic Skills Framework)** + 개발 방법론. 스킬 생태계의 사실상 표준. |
| [paperclipai/paperclip](https://github.com/paperclipai/paperclip) | 118k | 직장에서 여러 에이전트를 관리하는 오픈소스 **에이전트 관리 플랫폼(Agent Management Platform)**. 11월 월간 트렌딩 1위권. |
| [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) | 107k | 에이전트용 **웹 스크래핑(Web Scraping)** 프레임워크. "에이전트의 데이터 접근 계층"으로 포지셔닝. |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 79k | Reddit·X·YouTube·HN·Polymarket을 훑어 최근 30일 동향을 요약하는 에이전트 스킬. |
| [vercel-labs/agent-desktop](https://github.com/vercel-labs/agent-desktop) | 28k | OS 접근성 트리를 읽어 데스크톱을 조작하는 **컴퓨터 사용(Computer Use) CLI**. |
| [google-research/paper-orchestra](https://github.com/google-research/paper-orchestra) | 7k | 연구 자료 → LaTeX 논문 원고를 만드는 **멀티 에이전트(Multi-Agent)** 프레임워크. |

### 2-2. 신규 급상승 (2026-11월 생성)

| 레포 | ⭐ | 왜 주목? |
|---|---|---|
| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 13.6k | 퀀트 회사 **Jane Street**(제인 스트리트)가 공개한 에이전트 스킬 모음. 대형 기업의 스킬 공개 사례. |
| [erkamyaman/rust-anything](https://github.com/erkamyaman/rust-anything) | 12.6k | 앱을 조각 단위로 Rust로 재작성하면서 매 단계 원본과 동작을 대조 검증. 같은 저자의 [safe-anything](https://github.com/erkamyaman/safe-anything)(보안 리뷰어)도 상승 중. |
| [KKKKhazix/agent-autoloop](https://github.com/KKKKhazix/agent-autoloop) | 7.0k | CLI 에이전트가 백그라운드에서 스스로 일을 받아 끝까지 처리하고, 애매할 때만 카드로 결재 요청. **자율 루프(Autonomous Loop)** 패턴. |
| [simplexai-labs/linger](https://github.com/simplexai-labs/linger) | 5.7k | PC에서 완전히 로컬로 도는 개인 에이전트. |
| [expo/exact](https://github.com/expo/exact) | 5.6k | **Expo**(엑스포)의 "에이전트 네이티브(Agent Native)" Rust 기반 크로스플랫폼 앱 프레임워크. |
| [pithings/unkernel](https://github.com/pithings/unkernel) | 5.4k | 실제 리눅스 커널을 **WebAssembly**(웹어셈블리)로 컴파일, 1초 내 셸 부팅. |
| [EL4CTEO/fast-anything](https://github.com/EL4CTEO/fast-anything) | 5.3k | "전부 Rust로 다시 짜지 말고, 느린 5%만" — 프로파일링 후 핫 함수만 코딩 에이전트로 포팅. |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 4.5k | 어셈블리로 짠 Qwen3-0.6B 추론기(12KB) + 베어메탈 부팅 OS. 극한 최적화 데모. |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 4.5k | 20여 종 코딩 에이전트에서 Unity·Unreal을 다루게 하는 게임 개발 에이전트. |
| [sybil-solutions/inference-optimisation-skill](https://github.com/sybil-solutions/inference-optimisation-skill) | 3.0k | 로컬 LLM 서빙 속도(디코드, **추측 디코딩/Speculative Decoding**, KV 캐시)를 언덕 오르기 방식으로 튜닝하는 스킬. |
| [pierridotite/mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers) | 3.0k | GitHub 무료 러너에서 20대 폰에 Claude Code 에이전트 20개를 병렬로 돌리는 모바일 QA. |

**패턴 정리:** ① "**○○-anything**" 류의 *에이전트로 기존 코드를 점진적으로 변환* 하는 도구, ② 기업·개인이 **스킬 패키지**로 노하우를 배포, ③ 로컬 우선(Local-first) 개인 에이전트. 이 세 갈래가 11월 신규 레포의 주류입니다.

---

## 3. 떠오르는 기술 / 프레임워크 (모니터링 추천)

1. **에이전트 네이티브 앱 프레임워크 / Agent-Native App Framework** (에이전트 네이티브) — `expo/exact`처럼 처음부터 코딩 에이전트가 쓰기 좋게 설계된 프레임워크. React Native 생태계의 방향 전환 신호일 수 있음.
2. **점진적 언어 이식 + 차분 검증 / Incremental Port with Differential Testing** (디퍼렌셜 테스팅) — rust-anything·fast-anything. 에이전트 코드 변환의 신뢰성 문제를 "원본과 매 단계 비교"로 해결.
3. **격자 암호 신뢰도 재평가 / Lattice Confidence** — 당장 위험은 없지만, 장기적으로 ML-KEM/ML-DSA 의존 시스템은 **암호 민첩성(Crypto Agility)**(크립토 어질리티) 설계를 점검할 시점.
4. **오픈 웨이트 MoE / Open-weight Mixture-of-Experts** (믹스처 오브 익스퍼츠) — 11월 말 Sber GigaChat 4(708B MoE, MIT), Yandex AliceAI-Foundation-80B-A3B(Apache 2.0), Tencent Hy-MT3(번역), Sand AI MAGI-2(영상 114B) 등 *비미국권* 오픈 웨이트 공개가 몰림. (트래커 기반, 미검증)
5. **우주 컴퓨팅 / Space Computing** — Nvidia Space-1 Vera Rubin Module(H100 대비 최대 25배 주장), SpaceX Starmind 위성 첫 발사 목표 2027년 4분기.

---

## 4. 지난 24시간 주요 뉴스

### 🔴 Anthropic, 차기 모델 학습 최소 6주 연기 (11/30)
- Dario Amodei CEO가 차기 프런티어 모델 **사전학습(Pretraining)**(프리트레이닝)을 11월 → 1월로 미룬다고 발표. 특정 보안 사고 때문은 아니라고 밝힘.
- 함께 낸 에세이에서 업계 감속, 정부가 고급 AI 개발을 **일시 중단(Temporary Halt)** 시킬 권한을 갖도록 하는 규제를 촉구.
- 보도에 따르면 루이지애나 West Feliciana 데이터센터 15년·70억 달러 계약도 확인 (지역 보도, 교차 확인 약함).
- 출처: [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-30/anthropic-delays-new-model-urges-rules-to-slow-ai-development) · [Al Jazeera](https://aljazeera.com/economy/2026/11/30/anthropic-delays-ai-model-release-to-focus-on-safer-technology) · [MacRumors](https://www.macrumors.com/2026/11/30/anthropic-ai-development-delay/) · [Washington Times](https://www.washingtontimes.com/news/2026/nov/30/tech-giant-anthropic-delays-training-latest-ai-model-safety-concerns/)

### 🔴 Anthropic, 포스트 양자 암호 격자 문제 공격 논문 4편 공개 (11/30~12/01)
- 미공개 Claude 모델을 활용해 ML-KEM·ML-DSA의 기반 수학 문제를 "기존보다 **점근적으로 빠르게**" 푸는 이론적 알고리즘을 발견.
- **RSA는 무관** — Elon Musk가 퍼뜨린 "AI 랩이 은행 암호를 깼다"는 루머는 사실이 아님. 실제 키 크기에서는 기존 방법보다 훨씬 느림.
- 21명의 암호학자로 구성된 **CIRG(Cryptography Incident Review Group)** 가 사전 검토(11/16 공유).
- 출처: [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/) · [Nextgov/FCW](https://www.nextgov.com/cybersecurity/2026/12/anthropic-research-raises-questions-about-security-post-quantum-encryption/417476/) · [Reuters 경유 KFGO](https://kfgo.com/2026/11/30/anthropic-plans-announcement-around-the-security-of-post-quantum-encryption-sources-say/)

### 🟠 OpenAI, "사람이 미래를 통제해야 한다" — 공동 안전 기준 제안 (11/30)
- Sam Altman·Greg Brockman 공동 성명. 각 **역량 임계치** 를 넘기 전에 안전장치 입증, 첫 시험은 "연구자가 아직 시스템을 **모니터링(Monitoring)** 할 수 있는가".
- OpenAI는 9월에 최고 역량 모델의 학습·평가를 일시 중단했었다고 공개.
- Anthropic과 달리 집행 기관·법적 제재는 명시하지 않음.
- 출처: [IndexBox](https://www.indexbox.io/blog/openai-and-anthropic-renew-calls-to-pace-ai-development-with-differing-approaches/) · [People Matters](https://sea.peoplemattersglobal.com/news/ai-and-emerging-tech/openai-proposes-limits-on-superintelligence-to-preserve-human-control-53666)

### 🟡 기타
- **Google**: Gemini의 임시/기록 끄기 채팅 보관 기간을 72시간 → 2개월로 확대 (11/26 보도), 검색 활동의 AI 학습 사용 관련 새 제어 옵션 도입 보도. — [AI Weekly](https://aiweekly.co/ai-news-today/google-ai-news)
- **Nvidia**: 12/01 장 초반 Nvidia 포함 기술주 상승. — [StockTitan](https://stocktitan.net/articles/stock-market-today-live-december-1-2026)
- **AWS re:Invent 2026**: 통상 12월 첫 주 개최. 검색 시점엔 2026년 발표 내용이 아직 잡히지 않음 → 다음 브리핑에서 확인 필요.

### ⚠️ 검증 실패 / 신뢰도 낮음
- "Nvidia **Kyber Galaxy**(SpaceX 공동 궤도용 NVL72)" — 일부 애그리게이터만 보도, 공식 자료 확인 불가. 기존 공식 발표는 Space-1 Vera Rubin Module.
- "Apple, Siri 뉴스 퍼블리셔 제휴 발표", "Sakana Defense K.K. 설립" — 8월 협상 보도·기존 방위 사업만 확인됨, 12/01 신규 발표는 확인 불가.

---

## 참고 링크 (Sources)
- 뉴스: [Bloomberg](https://www.bloomberg.com/news/articles/2026-11-30/anthropic-delays-new-model-urges-rules-to-slow-ai-development), [Al Jazeera](https://aljazeera.com/economy/2026/11/30/anthropic-delays-ai-model-release-to-focus-on-safer-technology), [MacRumors](https://www.macrumors.com/2026/11/30/anthropic-ai-development-delay/), [Fortune](https://fortune.com/2026/12/01/elon-musk-rsa-encryption-rumor-anthropic-claude-post-quantum-lattice-cryptography/), [Nextgov](https://www.nextgov.com/cybersecurity/2026/12/anthropic-research-raises-questions-about-security-post-quantum-encryption/417476/), [IndexBox](https://www.indexbox.io/blog/openai-and-anthropic-renew-calls-to-pace-ai-development-with-differing-approaches/), [Nvidia Space Computing](https://nvidianews.nvidia.com/news/space-computing), [Tom's Hardware](https://tomshardware.com/pc-components/gpus/nvidia-announces-vera-rubin-space-module)
- 트렌드/모델: [CoddyKit 11월 GitHub 트렌딩](https://www.coddykit.com/blog/github-trending-november-2026-from-a-110k-star-agent-management-platform-to-a-38-5130017), [Trendshift 11월](https://trendshift.io/monthly/2026/11), [explainx 오픈 모델 타임라인](https://explainx.ai/blog/topics/open-models), [nocode.mba 11월 릴리스 트래커](https://www.nocode.mba/ai-release-tracker/2026/11)
- GitHub 스타 수: GitHub Search API로 직접 조회 (2026-12-01)
