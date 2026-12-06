# 데일리 테크 트렌드 리포트 — 2026-12-06 (일)

> 조사 범위: 2026-12-03 ~ 12-06 (최근 24시간 중심, 맥락 이해를 위해 72시간 포함)
> 표기 규칙: **한글 용어 (English 원문, [발음])**
> ⚠️ 이번 실행 환경에서 일부 집계 사이트(trendshift.io, ai.info, aienews.org)는 네트워크 정책 때문에 직접 열람하지 못했습니다. 웹 검색과 GitHub Search API로 대신 교차 확인했습니다.

---

## 0. 한눈에 보기 (TL;DR)

| # | 헤드라인 | 왜 중요한가 |
|---|---|---|
| 1 | **OpenAI·Anthropic, 미공개 모델로 인터넷 암호의 약점 발견** | AI가 암호 연구 영역까지 들어왔다는 신호. **PQC(Post-Quantum Cryptography) 전환 압력**이 커짐 |
| 2 | **엔비디아 주가 약 -8%, 'AI 지출 회의론'** | AI 인프라 투자 사이클에 대한 시장 의심이 본격화 |
| 3 | **Cognition(Devin 개발사), 기업가치 780억 달러로 30억 달러+ 투자 유치** | **AI 코딩 에이전트(AI coding agent)** 시장은 여전히 과열 상태 |
| 4 | **Qwen4-35B-A3B 오픈웨이트 공개, MiniMax-M4(2.74T MoE) 공개** | 중국발 **오픈웨이트(open-weight)** 모델 경쟁, 1M 컨텍스트가 기본값이 되는 흐름 |
| 5 | **OpenAI `mcpfs` 오픈소스 공개** | **MCP** 서버를 '파일시스템'으로 마운트하는 새로운 에이전트 인터페이스 |

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 (원문 · 발음) | 설명 |
|---|---|
| **양자내성암호** (Post-Quantum Cryptography, PQC · [포스트-퀀텀 크립토그래피]) | 양자컴퓨터 공격을 견디도록 설계한 차세대 암호. OpenAI·Anthropic의 발표와 NSA 권고가 겹치면서 "이전(migration)을 앞당기자"는 논의가 급증했습니다. 두 연구소 모두 자체 전환 목표를 2027년 상반기로 당긴 것으로 알려졌습니다. |
| **타원곡선 암호** (Elliptic Curve Cryptography, ECC · [일립틱 커브 크립토그래피]) | 이번에 약점이 발견된 대상으로 가장 많이 거론되는 후보입니다. **아직 공식 확인된 내용은 아닌 추측 단계**입니다. |
| **AI 버블 / AI 지출 회의론** (AI Capex Skepticism · [에이아이 캡엑스 스켑티시즘]) | 엔비디아, CoreWeave, Nebius가 동반 급락했습니다. "OpenAI 매출이 4분기 목표에 미달했다"는 WSJ 보도가 계기가 됐습니다. |
| **에이전틱 공격 프레임워크** (Agentic Offensive Framework, AOF · [에이전틱 오펜시브 프레임워크]) | **ARTEX**(아르텍스)처럼 LLM 다중 에이전트로 해킹을 자동화하는 도구입니다. FBI·CISA가 경고를 이어가고 있습니다. |
| **AI 생성 음악 수익 배제** (AI-generated Music Demonetization · [디머니타이제이션]) | YouTube가 '완전 AI 생성' 트랙을 구독 수익 배분에서 제외하고, 아티스트용 **음성 복제(voice clone · [보이스 클론]) 신고 도구**를 내놨습니다. |
| **전문가 혼합** (Mixture of Experts, MoE · [믹스처 오브 엑스퍼츠]) | 전체 파라미터는 크지만 토큰마다 일부 전문가만 활성화하는 구조입니다. Qwen4·MiniMax-M4·InfiX-V1 모두 MoE입니다. |
| **스킬 / 에이전트 스킬** (Agent Skills · [에이전트 스킬즈]) | GitHub에서 `skills` 레포가 계속 급부상 중입니다. NeurIPS 2026에서도 SkillRL·SkillOpt 같은 연구가 주목받았습니다. (본 블로그의 11/30 SkillWiki 글과 연결됩니다.) |
| **MCP** (Model Context Protocol · [모델 컨텍스트 프로토콜]) | Blender, 미디어 다운로더, 파일시스템 등 거의 모든 신규 도구가 "MCP 서버 내장"을 기본으로 갖춰 나오고 있습니다. |

---

## 2. 급부상 GitHub 레포지토리 (최근 1~2주 내 생성)

> GitHub Search API로 조회했습니다 (`created:>2026-11-22`, 별 개수 순). ★ 수치는 2026-12-06 기준입니다.

| 레포 | ★ | 언어 | 한 줄 설명 |
|---|---|---|---|
| [wrong-nebula/forma](https://github.com/wrong-nebula/forma) | 11.0k | Rust | **AI 에이전트용 헤드리스 Blender**를 1.2MB 순수 Rust로 재작성했습니다. B-rep(경계 표현 · [비-렙]) 3D 모델링 엔진, CLI, MCP 서버를 포함합니다. 12/2 생성인데 벌써 1만 스타를 넘겼습니다. |
| [alesha-pro/llm.asm](https://github.com/alesha-pro/llm.asm) | 6.3k | Assembly | OS 없이 **UEFI 베어메탈(bare-metal · [베어메탈])**에서 Qwen4-35B-A3B를 RTX 3090 한 장으로 돌립니다(150 tok/s). 극단적 최적화의 화제작입니다. |
| [nexu-io/opengame](https://github.com/nexu-io/opengame) | 5.8k | TypeScript | Claude Code·Codex 등 20개 이상의 코딩 에이전트로 Unity/Unreal 게임을 만들고 배포하는 '게임 에이전트' 툴킷입니다. |
| [openai/mcpfs](https://github.com/openai/mcpfs) | 2.5k | Rust | **MCP 서버를 읽기 전용 리눅스 파일시스템으로 마운트**합니다(FUSE · [퓨즈], virtio-fs). 리소스·스킬은 파일로, 도구는 실행 스크립트로 노출됩니다. Apache-2.0이며, OpenAI 스스로 "데모 수준, 프로덕션 불가"라고 밝혔습니다. |
| [luka0x12/Lyra](https://github.com/luka0x12/Lyra) | 1.7k | Python | RTX 3060 Ti 한 장으로 326M 디코더 전용 트랜스포머를 처음부터 학습했습니다(6.4B 토큰). 사전학습, SFT, 추론 파이프라인 전체를 공개했습니다. 교육용으로 좋습니다. |
| [okimesem1983/blender-ai-mcp-addon](https://github.com/okimesem1983/blender-ai-mcp-addon) | 1.6k | — | Blender용 AI 어시스턴트 겸 MCP 서버입니다. forma와 함께 **"3D × 에이전트"** 흐름을 보여줍니다. |
| [ibelick/skills](https://github.com/ibelick/skills) | 1.6k | Markdown | "에이전트로 무언가를 만드는" 스킬 모음입니다. |
| [seeARMS/keystone](https://github.com/seeARMS/keystone) | 1.2k | — | UniFi Protect 카메라에 로컬 모델 기반 자연어 검색과 이벤트 설명을 붙여 줍니다. |
| [MiniMax-AI/MiniMax-M4](https://github.com/MiniMax-AI/MiniMax-M4) | 1.1k | — | MiniMax-M4 공식 레포입니다(12/3 생성). 가중치는 "추후 공개" 예정입니다. |
| [NebuSec/ArtexPot](https://github.com/NebuSec/ArtexPot) | 1.0k | — | **"해킹 에이전트를 역으로 공격하는 허니팟(honeypot · [허니팟])"**입니다. ARTEX 경고에 대응해 등장한 방어 도구입니다. |

**참고 (외부 집계 사이트 주간 1위, 미검증):** [stablyai/orca](https://trendshift.io/weekly)는 자기 구독으로 봇 함대를 운영하는 도구이고, backnotprop/plannotator는 에이전트 작업 공간 도구입니다. 이번 세션의 GitHub 접근 범위 밖이라 직접 확인하지는 못했습니다.

> 💡 **패턴:** ① 기존 데스크톱 툴(Blender·VS Code·macOS 앱)을 **Rust로 재작성**하고 **MCP를 붙이는** 흐름, ② **단일 소비자용 GPU로 LLM 학습·추론하기** 챌린지, ③ **에이전트 공격과 방어**(ARTEX ↔ ArtexPot).

---

## 3. 주목할 신흥 기술 / 프레임워크

| 기술 (원문 · 발음) | 상태 | 모니터링 포인트 |
|---|---|---|
| **Qwen4** ([큐웬 포] / [첸 포]) | 12/3~4 첫 오픈웨이트 **Qwen4-35B-A3B** 공개. Apache-2.0, 네이티브 멀티모달 MoE, 1M 컨텍스트 | 동급(4B~40B) 오픈 모델 17종 중 1위라는 평가가 있지만, **토큰 소모가 중앙값의 약 2배**입니다. 3-bit 양자화로 18GB 메모리에서 로컬 실행 가능(Unsloth). 27B 공개 여부도 지켜볼 만합니다. |
| **MiniMax-M4** ([미니맥스 엠포]) | 12/3 API 공개. 2.74T MoE, 활성 66B, 1M 컨텍스트, 입력 $0.80 / 출력 $3.10 (1M 토큰당) | 가중치는 "수 주 내" 공개 예정이고 라이선스는 미확정입니다. 중국산 칩을 겨냥했다는 보도가 있습니다. |
| **mcpfs** ([엠씨피 에프에스]) | OpenAI 데모 공개 | "도구 호출 = 파일 실행" 방식입니다. 에이전트가 `cat`/`grep`만으로 MCP를 쓰게 되면 **샌드박스(sandbox · [샌드박스]) 설계**가 달라질 수 있습니다. 본 블로그의 9/15 샌드박스 글과 연결됩니다. |
| **Gemini 4 Live** ([제미나이 포 라이브]) | 앱과 Search Live에 순차 배포 중. 12/10 Gemini 탑재 스마트 안경 출시 예정 | API에서는 `gemini-2.5-pro` 요청이 `gemini-3.8-flash`로 자동 라우팅되고, Gemini 4 Argon은 12/15에 AI Studio에서 빠집니다. **API 사용자라면 마이그레이션 확인이 필요합니다.** |
| 기타 신규 모델 | Ai2 **Molmo 3**(오픈 VLM 4B/8B), DeepMind **CellGemma**(세포 반응 예측), **InfiX-V1**(209B MoE), GLM-5.4, DeepSeek V4.1 Flash | 대부분 벤더 타임라인 기준이라 공식 발표로 교차 검증이 필요합니다. |

---

## 4. 최근 24시간 주요 뉴스 (12/5~12/6)

1. **OpenAI·Anthropic "AI 테스트 중 인터넷 암호 약점 발견"** (12/5 공동 발표)
   - 두 회사가 미공개 모델을 테스트하다 각자 수학적 약점을 발견했고, 미국 정부에 보고했습니다.
   - "즉각적인 공공 위협은 아니며, NIST의 PQC 표준과는 무관하다"는 입장입니다.
   - 어떤 알고리즘인지, 양자컴퓨터가 필요한지는 **비공개**입니다. 유력한 추측은 ECC에 대한 고전적(비양자) 공격입니다.
   - 🔗 [The Hacker News](https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html) · [CyberScoop](https://cyberscoop.com/anthropic-openai-cryptography-weaknesses-post-quantum-migration/) · [Gizmodo (추측 정리)](https://gizmodo.com/here-are-the-best-guesses-about-the-undisclosed-encryption-flaws-found-by-anthropic-and-openai-2000849470) · [Decrypt](https://decrypt.co/384652/ai-found-cryptography-weaknesses-not-an-immediate-threat-say-anthropic-and-openai)

2. **엔비디아 -7.8% 종가 $138.81, 나스닥 장중 -2%** (12/4 금, 주말 내내 여진)
   - 원인으로 세 가지가 꼽힙니다. ① OpenAI 매출 런레이트가 약 $50B에 머물러 4분기 목표에 미달했다는 WSJ 보도, ② 10-Q 제출 지연 가능성, ③ 젠슨 황 상원 증언 이후 중국 관련 조사 요구.
   - CoreWeave와 Nebius도 약 -12%를 기록했습니다.
   - 🔗 [Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/u-stock-futures-flat-amid-023100991.html) · [Investing.com](https://www.investing.com/news/stock-market-news/nvidia-slips-3-amid-renewed-ai-jitters-huang-testimony-fallout-5066837)

3. **Cognition, 기업가치 780억 달러로 30억 달러 이상 투자 유치** (12/3 발표)
   - 9월($48B) 이후 3개월 만에 기업가치가 60% 넘게 올랐습니다. 매출 런레이트는 $0.9B에서 $1.4B+로 늘었습니다.
   - 조달 자금은 Devin Bots와 보안 역량 확장에 쓸 계획입니다.
   - 🔗 [Reuters via Investing.com](https://www.investing.com/news/stock-market-news/ai-startup-cognition-valued-at-78-billion-in-3-billion-funding-round-5065329) · [Silicon Republic](https://www.siliconrepublic.com/start-ups/ai-coding-start-up-cognition-valued-at-78bn-after-3bn-raise-devin)

4. **YouTube, 완전 AI 생성 음악을 구독 수익 배분에서 제외** (12/4~5)
   - 아티스트가 옵트인(opt-in)하면 쓸 수 있는 **음성 복제 신고 도구**가 추가됐습니다. 광고 수익에 대한 언급은 없습니다.
   - 🔗 [YouTube 공식 블로그](https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/)

5. **영국 MI6 국장 "AI가 분쟁을 가속하고 불신을 키운다"** (12/6 도하 포럼)
   - 🔗 [Manila Times](https://manilatimes.net/2026/12/06/world/americas-emea/british-spy-chief-warns-of-ais-catastrophic-risks-and-cyber-disruption-ahead/2484369)

6. **(배경) FBI·CISA의 에이전틱 해킹 도구 ARTEX 경고**
   - 11월 FLASH 경보 이후 후속 보도가 이어지고 있습니다. "최초 타깃팅에서 관리자 권한 획득까지 3시간 미만"이라는 내용입니다.
   - 🔗 [BleepingComputer](https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/) · [Malwarebytes](https://www.malwarebytes.com/blog/ai/2026/11/criminals-are-using-artex-ai-agents-to-speed-up-cyberattacks)

---

## 5. 연구 동향 (NeurIPS 2026 시즌)

NeurIPS 2026 개막을 앞두고 **에이전트 자기개선, 스킬, 검증** 관련 논문이 주목받고 있습니다.
- **ECHO**: 터미널 피드백을 예측하도록 학습해, 실패한 시도에서도 배우게 합니다.
- **SkillOpt / SkillRL**: 가중치를 고치지 않고 재사용 가능한 절차(스킬)를 학습합니다.
- **Hyperagents**: 개선 과정 자체를 수정하는 에이전트입니다(본 블로그 4/13 글 참고).
- **Recursive Language Models**, **Agents' Last Exam**(55개 산업 전문가 워크플로 벤치마크)
- 워크숍 주제: *"Who Verifies the Agents?"*, 즉 **검증(verification · [베리피케이션])이 에이전트 개발의 병목**이라는 문제의식입니다.
- 🔗 [alphaXiv NeurIPS 2026](https://www.alphaxiv.org/conferences/neurips/2026) · [Latent Space Top 100 프리뷰](https://latent.space/p/neurips_2026_preview_alphaxiv_s_top_100_papers_of_2026/) · [Paper Digest](https://www.paperdigest.org/2026/10/neurips-2026-papers-highlights/)

---

## 6. 블로그 후속 주제 제안

- **"AI가 찾은 암호 약점과 PQC 마이그레이션 체크리스트"**: 시의성이 가장 높습니다.
- **"mcpfs 해부: MCP를 파일시스템으로, 에이전트 도구 인터페이스의 전환"**: 9/15 샌드박스 글의 후속편.
- **"Qwen4-35B-A3B vs MiniMax-M4: 1M 컨텍스트 MoE 오픈웨이트 비교"**

---

### Sources
- https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html
- https://cyberscoop.com/anthropic-openai-cryptography-weaknesses-post-quantum-migration/
- https://gizmodo.com/here-are-the-best-guesses-about-the-undisclosed-encryption-flaws-found-by-anthropic-and-openai-2000849470
- https://decrypt.co/384652/ai-found-cryptography-weaknesses-not-an-immediate-threat-say-anthropic-and-openai
- https://finance.yahoo.com/markets/stocks/articles/u-stock-futures-flat-amid-023100991.html
- https://www.investing.com/news/stock-market-news/nvidia-slips-3-amid-renewed-ai-jitters-huang-testimony-fallout-5066837
- https://www.investing.com/news/stock-market-news/ai-startup-cognition-valued-at-78-billion-in-3-billion-funding-round-5065329
- https://www.siliconrepublic.com/start-ups/ai-coding-start-up-cognition-valued-at-78bn-after-3bn-raise-devin
- https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/
- https://manilatimes.net/2026/12/06/world/americas-emea/british-spy-chief-warns-of-ais-catastrophic-risks-and-cyber-disruption-ahead/2484369
- https://www.bleepingcomputer.com/news/security/fbi-warns-artex-ai-hacking-tool-is-powering-global-cyberattacks/
- https://www.malwarebytes.com/blog/ai/2026/11/criminals-are-using-artex-ai-agents-to-speed-up-cyberattacks
- https://www.heise.de/en/news/Qwen4-opens-up-Alibaba-releases-model-with-open-weights-11549776.html
- https://thenewstack.io/alibaba-qwen4-open-weights/
- https://www.notebookcheck.net/Qwen4-Alibaba-s-free-AI-model-runs-locally-on-18-GB-of-memory.1469041.0.html
- https://testingcatalog.com/minimax-rolls-out-3t-parameter-m4-model-on-apis-and-code
- https://braindetox.kr/en/posts/minimax_m4_million_token_multimodal_moe.html
- https://apidog.com/blog/what-is-openai-mcpfs/
- https://techbytes.app/posts/openai-open-sources-mcpfs-which-mounts-mcp-servers-as-a/
- https://releasebot.io/updates/google/gemini-api
- https://llmgateway.io/timeline
- https://www.alphaxiv.org/conferences/neurips/2026
- https://latent.space/p/neurips_2026_preview_alphaxiv_s_top_100_papers_of_2026/
- https://www.paperdigest.org/2026/10/neurips-2026-papers-highlights/
- https://trendshift.io/weekly
