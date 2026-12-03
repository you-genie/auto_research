---
layout: default
title: "데일리 테크 트렌드 브리핑 (2026-12-03): re:Invent 에이전트 거버넌스·Amazon Ergo·TrojanPony 스킬 공급망 공격"
date: 2026-12-03
categories: [trends, daily]
tags: [daily-briefing, reinvent-2026, amazon-ergo, agent-skills, trojanpony, nvidia-space-computing, cellgemma, github-trending]
---

# 데일리 테크 트렌드 브리핑 — 2026-12-03

> 조사 범위: 2026-12-02 ~ 12-03(UTC) 뉴스·GitHub Trending·모델 릴리스 트래커. 상당수는 애그리게이터 기반이므로 **[확인 필요]** 표시 항목은 1차 출처로 재검증 권장.

## 한눈에 보기 (TL;DR)

1. **AWS re:Invent 2026** — 키워드는 **에이전트 거버넌스(Agent Governance, 에이전트 거버넌스)**. Greenlight·AWS Context·IAM for Agents 발표.
2. **Amazon Ergo** — 아마존 첫 **오픈 웨이트(Open-weight, 오픈 웨이트)** 모델. 1.1T MoE / 55B active, 입력 $1·출력 $3 per 1M tokens.
3. **TrojanPony(트로잔포니)** — Claude Code 스킬로 위장한 Windows 정보탈취 악성코드가 **487개 GitHub 저장소**에 퍼짐. 스킬 설치 시 출처 검증 필수.
4. **NVIDIA × SpaceX "Space Computing"** — 궤도(Orbital) 데이터센터용 Vera Rubin NVL72 기반 **Kyber Galaxy(카이버 갤럭시)**.
5. GitHub 트렌딩은 여전히 **에이전트 스킬(Agent Skills, 에이전트 스킬)** 과 **MCP(Model Context Protocol, 엠씨피)** 생태계 일색.

---

## 1. 트렌딩 키워드·토픽

| 키워드 (영문 / 발음) | 설명 |
|---|---|
| **Agent Governance** / 에이전트 거버넌스 | 자율 에이전트가 "말로 우회할 수 없는" 규칙을 강제하는 계층. re:Invent 키노트의 중심 테마. AWS **Greenlight(그린라이트)** 는 자동 추론(Automated Reasoning)으로 비즈니스 규칙을 강제. |
| **Open-weight Model** / 오픈 웨이트 모델 | 가중치를 공개하는 모델. 아마존까지 Ergo로 합류하며 미국 빅테크의 오픈 웨이트 경쟁 본격화. |
| **Agent Skills** / 에이전트 스킬 | 코딩 에이전트에 붙이는 재사용 가능한 지식·절차 번들. 트렌딩 상위권 다수가 스킬 저장소. |
| **Skill Supply-chain Attack** / 스킬 서플라이체인 어택 | 인기 스킬을 포크해 악성코드를 심는 공급망 공격. TrojanPony 사례로 현실화. |
| **Orbital Data Center** / 오비털 데이터 센터 | 태양광·복사 냉각을 이용하는 우주 궤도 AI 연산 인프라. 경제성에는 회의론 다수. |
| **AI Pacing** / 에이아이 페이싱 | 프런티어 모델 개발 속도 조절 논의. Anthropic이 차기 모델 사전학습을 최소 1월까지 연기했다는 보도 **[확인 필요]**. |
| **Synthetic Content Marking** / 신세틱 콘텐츠 마킹 | EU AI Act 제50조 2항 — 12/2부로 (8/2 이전 출시 시스템 대상) 합성 콘텐츠 기계판독 표시 유예 종료. |

## 2. 주목할 GitHub 저장소

### 일간 트렌딩 (12/03 기준)
| 저장소 | 설명 | ⭐ 오늘 |
|---|---|---|
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 버그헌팅·외부 레드팀용 Claude Code 스킬 번들 | +1,418 |
| [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 에이전트를 웹에 연결하는 지식 인프라 | +969 |
| [obra/superpowers](https://github.com/obra/superpowers) | 에이전틱 스킬 프레임워크 + 개발 방법론 | +906 |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | AI 코딩 도구용 54종 다이어그램 디자인 | +761 |
| [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) | 로컬 우선 AI 영상 클리핑 + MCP 서버 | +702 |
| [jingyaogong/minimind](https://github.com/jingyaogong/minimind) | 64M 파라미터 LLM을 2시간 만에 처음부터 학습 | +512 |

### 주간 트렌딩 — 신흥 프로젝트 위주
| 저장소 | 설명 | ⭐ 주간 |
|---|---|---|
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | Reddit·X·YouTube·HN 등 15+ 소스 리서치 스킬 | +4,684 |
| [n8n-io/nod](https://github.com/n8n-io/nod) | 자체 컴퓨터를 가진 개인 에이전트(청구서·통화·구독 처리, 실행 전 승인) — **신규** | +2,709 |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 41개 FFmpeg 도구 + MCP 서버 기반 에이전트용 영상 편집 | +2,675 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | Google Stitch MCP 서버용 스킬 라이브러리 | +2,668 |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 에이전트에게 Obsidian·Markdown·JSON Canvas 사용법 교육 | +2,082 |
| [alibaba/open-code-review](https://github.com/alibaba/open-code-review) | 결정적 파이프라인 + LLM 에이전트 하이브리드 코드 리뷰 | +1,678 |
| [meta/astryx](https://github.com/meta/astryx) | Meta의 "에이전트 친화(agent-ready)" 오픈소스 디자인 시스템 | +1,429 |
| [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) | 코딩 에이전트에 최신 웹 베스트 프랙티스 주입 | +1,420 |
| [backnotprop/plannotator](https://github.com/backnotprop/plannotator) | 에이전트 계획·주석·코드리뷰 협업 워크스페이스 | +1,177 |
| [ag-ui-protocol/ag-ui](https://github.com/ag-ui-protocol/ag-ui) | 에이전트↔프론트엔드 상호작용 프로토콜 | +808 |

### 기타 신규 화제 (애그리게이터 집계)
- [QuixiAI/nvdriver](https://github.com/QuixiAI/nvdriver) — Rust로 클린룸 작성한 NVIDIA GPU 리눅스 커널 드라이버(MIT, 실험적).
- [opensetlabs/openset-llm](https://github.com/opensetlabs/openset-llm) — 8GB CPU 전용 머신에서 27B 모델 17~20 tok/s 주장(AVX-512 VNNI 필요, 저자 보고치).
- [datamllab/LoopTitan](https://github.com/datamllab/LoopTitan) — MoE에서 파라미터 재방문(루핑) 효과가 미미하다는 연구 + 17개 모델 공개. (11/30 루프 트랜스포머 글과 연결)

> 💡 **관찰**: 주간 상위 16개 중 10개 이상이 "스킬/MCP/에이전트 보조" 프로젝트. 구글(Stitch, Chrome)·메타(Astryx)·알리바바·n8n 같은 대형 조직이 **"에이전트가 소비하는 리포지토리"** 를 직접 내기 시작한 점이 새로운 흐름.

## 3. 주목할 기술·프레임워크

| 기술 (영문 / 발음) | 왜 볼 만한가 |
|---|---|
| **Amazon Ergo** / 아마존 에르고 | 1.1T MoE(55B active), 1M 컨텍스트, Trainium3에서 400+ tok/s, Trainium3SR 결합 시 최대 2,200 tok/s(Ergo Turbo). 단, 벤치마크는 자사 주장이며 Kimi K3.1 Pro가 12개 중 8개에서 앞선다는 독립 보도도 있음. |
| **Trainium3SR** / 트레이니엄 쓰리 에스알 | Ergo를 기존 Trainium3 대비 ~5배 빠르게 구동하는 추론 시스템(제한 프리뷰). Trainium4는 2027 하반기 예고. |
| **AG-UI Protocol** / 에이지-유아이 프로토콜 | 에이전트 ↔ UI 상호작용 표준. MCP(도구)·A2A(에이전트 간)에 이어 "UI 계층" 프로토콜로 자리잡는 중. |
| **NemoClaw** / 니모클로 | NVIDIA의 Apache-2.0 OpenClaw 에이전트 샌드박스 보안 스택. 단, 프롬프트 인젝션은 미해결이라는 실사용 리뷰. |
| **CellGemma** / 셀젬마 | Gemma 4 E4B 기반(실효 4.5B) 세포 약물 반응 예측 오픈 모델. CAR-T 저항 종양 감작 약물을 실험실에서 확인. 연구용 한정. |
| **GR00T 2** / 그루트 투 | NVIDIA Cosmos 기반 오픈 월드 액션 모델(로보틱스). GA 여부는 보도마다 상이. |
| **신규 모델 릴리스** | GLM-5.4(Z.AI, 12/2), DeepSeek V4.1 Flash(12/3), EKA-1(Soket AI, 인도 소버린 26.3B/3.6B active, Apache 2.0). |

## 4. 지난 24시간 주요 뉴스

- 🟠 **AWS re:Invent 2026 키노트** — Greenlight(규칙 강제), AWS Context(비즈니스 공유 모델), IAM for Agents, Graviton5 기반 9세대 EC2, Vera Rubin 인프라. → [SiliconANGLE](https://siliconangle.com/?p=856305), [eWeek](https://www.eweek.com/news/aws-reinvent-2026-keynote-ai/), [About Amazon](https://aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)
- 🟠 **Amazon Ergo 공개** → [TechCrunch](https://techcrunch.com/2026/12/01/amazon-releases-its-first-open-weight-model-ergo-to-protect-enterprise-exhaust/), [GeekWire](https://geekwire.com/2026/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system), [The New Stack](https://thenewstack.io/aws-ergo-model)
- 🔴 **TrojanPony 캠페인** — 가짜 Claude Code 스킬 487개 저장소(413개는 인기 스킬 포크)에서 MopsStealer 배포. Defender 예외 추가·AMSI 변조. 11/17 탈취된 GitHub 토큰으로 한 개발자의 20개 저장소 오염. → [Dark Reading](https://darkreading.com/application-security/trojanpony-ai-coding-tools-malware-400-repos), [Wccftech](https://wccftech.com/fake-claude-code-plugins-are-stealing-passwords-from-windows-pcs-with-nearly-500-github-repositories-infected-and-even-security-scanners-fooled/)
- 🟢 **NVIDIA Space Computing / Kyber Galaxy** (with SpaceX) → [NVIDIA Newsroom](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform), [DCD](https://datacenterdynamics.com/en/news/nvidia-and-spacex-collaborate-on-orbital-data-center-compute-platform-dubbed-space-computing)
- 🟢 **Google DeepMind CellGemma** → [TechStartups](https://techstartups.com/2026/12/01/google-deepmind-unveils-cellgemma-an-open-ai-model-that-predicts-how-human-cells-respond-to-treatments-to-accelerate-cancer-research/)
- ⚪ **OpenAI** — $1.25T 밸류에이션에 최대 $20B 라운드 마감 난항, IPO 2027 상반기로 연기 보도. ChatGPT·Codex 사용량 풀 통합. → [CoinDesk](https://www.coindesk.com/markets/2026/12/01/openai-struggles-to-close-usd20-billion-round-after-cutting-valuation)
- ⚪ **Apple v. OpenAI** — 애플, 영업비밀 침해 주장 481건으로 확대(주장 단계, OpenAI는 부인). → [Unite.AI](https://www.unite.ai/apple-seeks-to-amend-openai-lawsuit-with-481-asserted-trade-secrets/)
- ⚪ **Anthropic** — 아모데이, 차기 모델 사전학습을 최소 1월까지 연기·의무 테스트/대기기간 입법 제안 보도. → [Axios](https://www.axios.com/2026/11/30/new-essay-pacing-ai-delay) **[확인 필요]**
- ⚪ **Google** — 검색 기록은 유지하면서 AI 학습만 거부(opt-out)하는 설정 글로벌 배포. 2027년부터 검색을 개인 AI 에이전트화한다는 내부 문서 보도 **[확인 필요]**. → [BleepingComputer](https://www.bleepingcomputer.com/news/google/google-lets-users-opt-out-of-ai-training-on-search-activity-without-disabling-search-history/)
- ⚪ **EU AI Act 제50조 2항** 유예 종료(12/2). → [withsoch](https://www.withsoch.com/blog/eu-ai-act-2-december-2026-deadline-for-businesses-using-ai)
- ⚠️ **정정**: "젠슨 황 12/2 사임" 보도는 오류. 11/12 사임 → 11/23 CEO 복귀. → [PBS](https://www.pbs.org/newshour/nation/what-we-know-after-jensen-huangs-resignation-as-nvidias-ceo)

## 5. 이 블로그 관점의 시사점

- **스킬 = 새로운 공급망**: 트렌딩의 대부분이 스킬인 동시에 TrojanPony가 터졌다. 스킬은 사용자 권한으로 임의 코드를 실행할 수 있으므로 *원본 저장소 확인 → 파일 검토 → 샌드박스 실행* 을 습관화할 것.
- **거버넌스가 에이전트 스택의 독립 계층으로**: Greenlight(자동 추론 기반 규칙)·IAM for Agents·NemoClaw는 지난 [에이전트 아키텍처](../2026-07-24-agent-architecture/)·[샌드박스 내부](../2026-09-15-agent-sandbox-internals/) 글의 "가드레일" 파트를 업데이트할 재료.
- **후속 딥다이브 후보**: ① Amazon Ergo vs Kimi K3.1 Pro 독립 벤치 비교 ② AG-UI 프로토콜 ③ LoopTitan(루프 트랜스포머 글 후속).

---
출처: [GitHub Trending (daily)](https://github.com/trending?since=daily) · [GitHub Trending (weekly)](https://github.com/trending?since=weekly) · [AI Daily Digest #231](https://github.com/diclogic/ai-daily-digest/issues/231) · [LLM Gateway Timeline](https://llmgateway.io/timeline) · [LLM Reference 2026-12](https://www.llmreference.com/changelog/2026-12) · 본문 링크 참조.
