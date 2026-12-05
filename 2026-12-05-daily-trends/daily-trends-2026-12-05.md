---
layout: default
title: "데일리 트렌드 리포트 — 2026-12-05 (Amazon Ergo · Qwen4 · Freehand 하네스 · NeurIPS 2026)"
date: 2026-12-05
categories: [trends, daily]
tags: [daily-trends, ergo, qwen4, freehand, agent-harness, agent-memory, neurips-2026, github-trending]
---

# 데일리 트렌드 리포트 — 2026-12-05

> 자동 실행 리포트. 표기 규칙: **한글 용어(English 원문, 발음 [영어 발음])**. 출처 다수가 애그리게이터(aggregator)이므로, 1차 출처로 확인되지 않은 항목은 ⚠️로 표시함.

## 한 줄 요약
이번 주의 키워드는 **"오픈 웨이트(Open-weight) 대형 MoE의 귀환"** 과 **"하네스(Harness)는 덜 결정할수록 강하다"** 이다. Amazon이 1.1T 오픈 모델 **Ergo**로 오픈 모델 경쟁에 뛰어들었고, Hugging Face 트렌딩 1위는 **Qwen4-35B-A3B**, 논문 트렌딩 1위는 Microsoft의 **Freehand** 하네스다.

---

## 1. 트렌딩 키워드 & 토픽

| 키워드 | 발음 | 요약 |
|---|---|---|
| **에이전트 하네스 (Agent Harness)** | [에이전트 하-니스] | 모델을 감싸는 실행 틀(프롬프트·도구·메모리·압축 정책). "프리셋을 줄여라"는 Freehand 논문이 HF 논문 트렌딩 1위. |
| **오픈 웨이트 (Open-weight)** | [오픈 웨잇] | Amazon Ergo(1.1T MoE), Qwen4 등 대형 오픈 모델이 동시에 쏟아짐. 미국 빅테크도 오픈 모델 경쟁 본격 참여. |
| **전문가 혼합 (Mixture-of-Experts, MoE)** | [믹스처 오브 엑스퍼츠, 엠오이] | 총 파라미터는 크게, 활성 파라미터는 작게. Ergo 1.1T/55B 활성, Qwen4 35B/3B 활성. |
| **에이전트 메모리 (Agent Memory)** | [에이전트 메머리] | claude-mem, mem0, ECC 등 세션 간 기억 레이어가 GitHub 상위권 독점. |
| **컨텍스트 압축 (Context Compression)** | [컨텍스트 컴프레션] | headroom 같은 도구 출력/RAG 청크 압축 도구가 급부상. |
| **에이전트 보안·거버넌스 (Agent Security & Governance)** | [에이전트 시큐리티 앤 거버넌스] | Akamai Agent Security 출시, 에이전트 보안 스타트업 Zenity 인수설(⚠️ 약 $700M). |
| **로봇 사용 에이전트 (Robot-Use Agent, RUA)** | [로봇 유즈 에이전트] | LLM이 엔드이펙터(end-effector) 명령을 직접 내는 Neso(4B/27B) 공개. |

---

## 2. 떠오르는 GitHub 저장소 / 프로젝트

| 저장소 | 스타(약) | 한 줄 설명 |
|---|---|---|
| [microsoft/FreeHand](https://github.com/microsoft/FreeHand) | 2.2k (신규) | "셸(shell)+자체 메모리+미터(meter)만 주고 나머지는 모델이 결정" 하는 범용 하네스. Codex·Claude Code·Gemini CLI 1st-party 하네스를 11개 설정 모두에서 평균 +5.1점, 비용 −49%. |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 316k | Claude Code·Codex·Cursor용 스킬·메모리·보안 레이어 하네스. |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 122k | 코딩 에이전트용 세션 간 영속 메모리(persistent memory). 월간 트렌딩 상위. |
| [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | 117k | API 비용 없이 Twitter·Reddit·YouTube·GitHub를 CLI로 탐색하는 에이전트. |
| [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) | 82k | 도구 출력·RAG 청크를 LLM 투입 전에 압축. |
| [codewhale-hq/Codewhale](https://github.com/codewhale-hq/Codewhale) | 41k | Rust 기반 코딩 에이전트. 멀티에이전트 플릿(fleet)·MCP·OS 샌드박스. "Rust 에이전트 인프라 스택"의 대표주자. |
| [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) | — | AI 에이전트용 브라우저 자동화 CLI. |
| [TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents) | 125k | 멀티에이전트 금융 트레이딩 프레임워크. 원 논문(2412.20138)도 HF 논문 트렌딩 2위로 재부상. |

출처: [agents-radar 2026-12-05](https://github.com/duanyytop/agents-radar/issues/4608), [gitstock 월간 스냅샷 12-04](https://gitstock.org/trending/monthly/2026-12-04) (자동 생성 집계이므로 스타 수는 근사치)

---

## 3. 주목할 기술 / 프레임워크

- **Amazon Ergo** [에르고] — 1.1T 파라미터 MoE(토큰당 55B 활성), 1M 토큰 컨텍스트, 소프트웨어 엔지니어링·에이전트 작업 특화. Bedrock(입력 $1/출력 $3 per 1M 토큰 보도) + [Hugging Face 무료 공개](https://huggingface.co/Amazon-FMR/Ergo). 함께 발표된 **Trainium3 SR** [트레이니엄 쓰리 에스알] 시스템에서 구동. Amazon 자체 벤치마크 기준 미국 오픈 모델 코딩 1위, DeepSWE에선 Kimi K3.1 Pro(77.9)에 이은 2위(74.2). → [GeekWire](https://geekwire.com/2026/amazon-shifts-ai-strategy-with-new-open-weights-ergo-model-and-faster-trainium3sr-system), [Neowin](https://neowin.net/news/amazon-releases-ergo-its-first-open-weight-ai-model-with-over-1t-parameters), [Constellation Research](https://www.constellationr.com/insights/news/aws-enters-open-model-game-launch-ergo)
- **Qwen4-35B-A3B** [퀜 포] — HF 모델 트렌딩 1위(좋아요 5k+, 12-04 업데이트). 35B 총/3B 활성 MoE, 이미지-텍스트 입력. unsloth GGUF는 이미 다운로드 740만 회. 웹 기사 대부분은 아직 "유출(leak)" 단계 보도라 공식 블로그 확인 필요. → [HF: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- **Thinking Machines Inkling-2-Mini** [잉클링] — 트렌딩 상위 멀티모달 소형 모델(다운로드 33만+). → [HF](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- **Ternary Bonsai 2.5 27B** [터너리 본사이] — 3진(ternary) 양자화 27B, GGUF 다운로드 110만+. 엣지 추론 경량화 흐름. → [HF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- **문서 파싱 VLM** — IBM [granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b), [PaddleOCR-VL-1.8](https://huggingface.co/papers/2612.04209) 동시 등장. 문서 이해(document AI) 소형 모델 경쟁.
- **도메인 특화 Gemma** — Google [cellgemma-e4b](https://huggingface.co/google/cellgemma-e4b)(세포 생물학), [medgemma-2-26B-A4B](https://huggingface.co/google/medgemma-2-26B-A4B-it)(의료).

### 주목 논문 (HF Papers 트렌딩)
| 논문 | 핵심 |
|---|---|
| [Freehand: The Bitter Lesson Comes to Agent Harnesses (2612.02442)](https://huggingface.co/papers/2612.02442) | **쓴 교훈(Bitter Lesson)** [비터 레슨]이 하네스에도 적용: 약한 모델엔 프리셋이 '목발', 프런티어 모델엔 '우리(cage)'. 182 upvotes로 1위. 이 레포의 [Harness² 글](../2026-11-30-harness-squared/)과 직접 연결되는 후속 주제. |
| [Neso (2612.02557)](https://huggingface.co/papers/2612.02557) | 4B/27B 오픈 로봇 사용 에이전트, RL로 폐루프 조작. |
| [Lumine 2 (2612.02332)](https://huggingface.co/papers/2612.02332) | 픽셀→키보드/마우스로 AAA 게임을 실시간 완주하는 오픈 범용 에이전트. |
| [PrevisWorld (2612.02018)](https://huggingface.co/papers/2612.02018) | 코드 에이전트 + 비디오 모델의 3D 프리비즈(previsualization) 벤치마크. |

---

## 4. 최근 24~72시간 주요 뉴스

- **NeurIPS 2026 개막 (12/6~12, 시드니 + 애틀랜타·파리 허브)** — 채택 논문 9,110편. 커뮤니티 분석상 LLM 에이전트 논문 비중 2.9% → 6.8%, 성장률 상위 10개 토픽 중 6개가 에이전트(테스트·신뢰성·메모리·안전). Google 121편. → [HF 포럼 논문 지도](https://discuss.huggingface.co/t/a-map-of-all-9-110-neurips-2026-papers-qwen3-embedding-umap-datamapplot/190859), [Google at NeurIPS 2026](https://research.google/conferences-and-events/google-at-neurips-2026-sydney/), [NeurIPS Journal Track](https://blog.neurips.cc/2026/10/15/announcing-the-neurips-2026-journal-track/)
- **AWS re:Invent 2026** — Ergo + Trainium3 SR, Amazon Connect "Resolutions"(AI 에이전트가 환불·반품을 직접 처리). → [AI Agents News 주간](https://aiagentstore.ai/ai-agent-news/this-week)
- **Anthropic 차기 모델 사전학습(pre-training) 최소 6주 지연 보도 (12/2)** ⚠️ 단일 트래커 출처. → [opper.ai 릴리스 트래커](https://opper.ai/model-releases)
- **Google Gemini 4 Live / Live Translate (12/2)**, **DeepSeek V4.1 Flash 초고속 변형 (12/3)** ⚠️ 트래커 간 날짜 불일치. → [llmgateway 타임라인](https://llmgateway.io/timeline)
- **에이전트 보안** — Akamai Agent Security 출시, DoorDash가 "자동화 AI 도구"로 해킹당했다는 보도(12/4), 미 법무부(DOJ) 기업 AI 사용 가이던스("일반 규제기관 아님"). → [Rio Rundown 12/04](https://riorundown.substack.com/p/ai-news-dec-04-2026-ai-security-and), [AI Brief 12/5](https://artificiallyintimidating.com/p/ai-brief-december-5-2026)
- **Tor 프로젝트, LLM 코딩 에이전트 기여 가이드라인 공개** — 오픈소스의 에이전트 기여 정책 정비 흐름. → [emergent.sh](https://emergent.sh/news/tor-adds-agent-guidelines-llm-assisted)
- **소송** — 뉴멕시코주, Grok 성적 이미지 관련 xAI 제소(12/4) ⚠️ 다이제스트 단일 출처. → [ai.info Daily](https://ai.info/daily/2026-12-05)

### ⚠️ 확인되지 않아 제외/보류한 항목
- "WSJ: OpenAI 연매출 약 $50B, 목표 대비 20% 미달 → Nvidia −8%" (12/4 다이제스트) — 검색상 동일 수치는 **2026년 10월 FT 보도**와 일치하며, 12월 WSJ 보도는 확인 불가. 재탕/오기 가능성.
- "2nd Circuit, OpenAI DMCA 소송 원고 측 손 들어줌(2-1)" — 3월 구두변론까지만 확인, 판결 보도는 1차 출처로 확인 불가.
- OpenAI 'Dots' 에이전트, Meta Muse Charm($299) — 단일 애그리게이터 출처.

---

## 시사점 (이 레포 관점)
1. **하네스 연구가 메인스트림**: Harness² → Freehand로 이어지는 "하네스 자체를 학습/최소화" 흐름은 후속 딥다이브 후보 1순위.
2. **메모리·압축 레이어가 오픈소스 생태계의 핫스팟**: claude-mem / mem0 / headroom 비교 글 가치 있음.
3. **NeurIPS 2026 주간**: 다음 주 Best Paper·에이전트 트랙 정리 리포트 추천.
