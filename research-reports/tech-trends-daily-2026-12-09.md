# 테크 트렌드 데일리 브리핑 — 2026-12-09

> 자동 스케줄 리서치. 표기 규칙: **한글 용어(English 원문, /발음기호/ 한글 발음)**.
> 출처 신뢰도: ✅ 1차 데이터로 확인함(Hugging Face Hub 실시간 조회) · 🟡 여러 매체 보도 · ⚠️ 집계 사이트에만 있고 확인하지 못함

---

## 한 줄 요약

**에이전트 하네스(Agent Harness)를 단순하게 만드는 흐름**, **Qwen4 오픈 웨이트(Open-weight) 열풍**, **루프 트랜스포머(Looped Transformer)의 실사용화**가 이번 주 핵심입니다. 뉴스 쪽에서는 Amodei의 "검증 가능한 전 세계 동시 일시정지(Verifiable Global Pause)" 발언과 Claude를 활용한 왜행성 후보 발견이 화제였습니다.

---

## 1. 트렌딩 키워드와 주제

| 키워드 | 발음 | 설명 |
|---|---|---|
| **에이전트 하네스(Agent Harness)** | /ˈeɪdʒənt ˈhɑːrnɪs/ 에이전트 하-니스 | 모델에게 셸·메모리·도구를 제공하는 실행 틀. "사전 설계를 최소화한 단순한 하네스가 더 낫다"는 *Bitter Lesson* 논의가 HF 트렌딩 1위입니다. |
| **비터 레슨(Bitter Lesson)** | /ˈbɪtər ˈlesən/ 비터 레슨 | "사람이 손으로 짠 구조보다 범용적인 방법과 연산량이 결국 이긴다"는 Rich Sutton의 원칙. 이번 주에는 하네스와 에이전트 메모리 분야에 적용되고 있습니다. (예: SQL + FTS5만 쓴 단순 메모리가 공들여 설계한 메모리 시스템과 경쟁) |
| **에이전트 스킬(Agent Skills)** | /skɪlz/ 스킬즈 | Claude Code 등에서 쓰는 재사용 가능한 지시 묶음. GitHub 월간 트렌딩을 휩쓸고 있습니다. |
| **DESIGN.md** | /dɪˈzaɪn/ 디자인 엠디 | 코딩 에이전트가 브랜드 디자인 시스템에 맞는 UI를 만들도록 돕는 마크다운 명세. |
| **루프 트랜스포머(Looped Transformer)** | /luːpt trænsˈfɔːrmər/ 룹트 트랜스포-머 | 같은 레이어를 여러 번 반복해 파라미터 대비 추론 깊이를 늘리는 구조. Inkling 2 Mini와 Looped-Qwen4로 실제 배포 단계에 들어섰습니다. |
| **전문가 혼합(MoE, Mixture-of-Experts)** | /ˈmɪkstʃər əv ˈekspɜːrts/ 믹스처 오브 엑스퍼-츠 | 35B 전체 / 3B 활성 같은 "작은 활성 파라미터" 모델이 로컬 실행의 표준이 되고 있습니다. |
| **재귀적 자기개선(Recursive Self-Improvement)** | /rɪˈkɜːrsɪv/ 리커-시브 | 모델이 자기 추론 스택을 직접 최적화하고 이를 검증까지 하는 연구(Armil). |
| **월드 모델(World Model)** | /wɜːrld ˈmɑːdl/ 월드 마들 | 주행·도시 시뮬레이션용 생성 모델(Seoul Drive Model 등). |
| **에이전트 보안(Agent Security)** | /sɪˈkjʊrəti/ 시큐-리티 | 웹사이트나 CLI 오류 메시지에 숨긴 프롬프트 인젝션(Prompt Injection)으로 코딩 에이전트를 속여 리포지토리나 로컬 정보를 빼내려는 시도가 보고되었습니다. |

---

## 2. 주목받는 GitHub 저장소와 프로젝트

> ⚠️ 서드파티 트렌딩 트래커(gitstock, note.com 등) 기준입니다. 이번 세션은 GitHub API 접근 범위가 제한되어 있어 별 수를 직접 확인하지 못했습니다. 정확한 수치는 [github.com/trending](https://github.com/trending)에서 확인하세요.

| 저장소 | 성격 | 지표(트래커 기준) |
|---|---|---|
| [elementalsouls/Claude-BugHunter](https://github.com/elementalsouls/Claude-BugHunter) | 버그 헌팅·레드팀(Red Team)용 Claude Code 스킬 번들 | 월간 1위, 이번 달 약 +31.5k★ |
| [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | 브랜드 디자인 시스템을 담은 DESIGN.md 모음. 코딩 에이전트의 UI 일관성용 | 주간 1위, 약 +7.3k★ |
| [anthropics/skills](https://github.com/anthropics/skills) | Anthropic 공식 에이전트 스킬 저장소 | 월간 5위, 약 +17.3k★ |
| [andrewyng/openworker](https://github.com/andrewyng/openworker) | Andrew Ng 계정의 에이전트 워커 프로젝트 | 주간 약 +2.3k★ |
| [RinDig/icm-architect](https://github.com/RinDig/icm-architect) | 업무 프로세스를 "에이전트가 읽을 수 있는 워크스페이스"로 구조화하는 스킬 | 일간 1위(12/7), 24시간 약 +2.8k★ |
| [Niko1221/Strata](https://github.com/Niko1221/Strata) | 일반 소비자용 하드웨어에서 대형 모델을 돌리는 추론 엔진(Inference Engine) | 일간 2위(12/7) |
| [Infisical/infisical](https://github.com/Infisical/infisical) | 시크릿 관리와 AI 에이전트 접근 제어 플랫폼 | 주간 트렌딩 |

**Hugging Face 트렌딩 모델 (✅ 12/9 실시간 조회)**

| 모델 | 비고 |
|---|---|
| [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) | 1위. 좋아요 7.4k. 텍스트·이미지·비디오 입력, 1M 컨텍스트. 파생 모델로 [unsloth GGUF](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF)(다운로드 약 1,966만), [FP8](https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8), ISTA GSQ 양자화 등이 함께 상위권 |
| [thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) | 26.4B 전체 / 3.4B 활성 MoE. 중간 레이어를 3회 루프. Apache 2.0, 약 20GB 메모리로 로컬 실행 |
| [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) | Amazon의 텍스트 생성 오픈 모델(좋아요 2.8k) |
| [baidu/Unlimited-SVG](https://huggingface.co/baidu/Unlimited-SVG) | 이미지·텍스트에서 SVG를 생성 |
| [openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B) | 엣지(Edge)용 소형 MoE |
| [CohereLabs/cohere-transcribe-2.0](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | 음성 인식(ASR) |
| [google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it) | 의료용 Gemma 2세대, any-to-any |
| [sliderforthewin/Looped-Qwen4-35B-A3B](https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B) | Qwen4를 루프 구조로 바꾼 커뮤니티 실험 |

---

## 3. 주목할 기술과 프레임워크

1. **미니멀 하네스(Minimal Harness)** — *Freehand* ([arXiv 2612.02442](https://huggingface.co/papers/2612.02442), HF 트렌딩 1위): 셸, 메모리, 미터(Meter, 사용량 계측기)만 준 범용 하네스가 각 모델 회사의 1st-party 하네스보다 좋은 성능을 냈습니다. 모델이 강해질수록 격차가 커진다고 합니다. 이 저장소의 [Harness² 글](../2026-11-30-harness-squared/)과 이어서 읽을 만합니다.
2. **SSD 오프로딩 MoE 추론(SSD-offloaded MoE Inference)** — *Edge0* ([2609.18063](https://huggingface.co/papers/2609.18063)): 전문가 라우팅(Expert Routing)을 미리 예측해 35B MoE를 SSD에서 서빙합니다. Qwen4 로컬 열풍과 맞물려 다시 트렌딩에 올랐습니다.
3. **검증 가능한 재귀적 자기개선(Verifiable RSI)** — *Armil* ([2612.11567](https://huggingface.co/papers/2612.11567)): LLM이 자기 실행 스택을 최적화하면, 별도 시스템이 수치 오류를 검증한 뒤에만 반영합니다.
4. **실시간 인터랙티브 비디오(Real-time Interactive Video)** — *Vidu S3* ([2612.05429](https://huggingface.co/papers/2612.05429), 214 upvotes): 1080p 실시간 캐릭터 상호작용, 편집, 코드 기반 게이밍을 지원합니다.
5. **프로그래머블 월드 모델(Programmable World Model)** — *Seoul Drive Model* ([2612.11222](https://huggingface.co/papers/2612.11222)): 서울 실제 도로와 교통 시뮬레이션을 영상 생성과 결합했습니다. 국내 연구 동향 측면에서도 주목할 만합니다.
6. **코드 나놀라이즈(Code Nanolize)** — *Nanolize Code with Agents* ([2612.10354](https://huggingface.co/papers/2612.10354)): 에이전트가 만든 코드 비대화(Bloat)가 토큰 비용으로 이어진다는 문제를 지적하고, 라이브러리를 최소 기능으로 축소하는 방법을 제안합니다.
7. **풀 듀플렉스 음성 에이전트(Full-duplex Voice Agent)** — *AmphionLive* ([2612.13684](https://huggingface.co/papers/2612.13684)): 말을 끊는 끼어들기와 도구 호출을 지원하는 오픈소스 실시간 음성 에이전트입니다.

---

## 4. 최근 24시간 전후 주요 뉴스

| 신뢰도 | 내용 |
|---|---|
| 🟡 | **Dario Amodei, "검증 가능한 전 세계 동시 일시정지라면 찬성"** (12/7 X 게시물). Anthropic이나 미국 업계만 단독으로 멈추는 것에는 반대한다는 입장입니다. 중국이 참여할 가능성은 "매우 낮다"고 보고, 현실적 대안으로 규제·수출통제·증류(Distillation) 단속을 통한 "글로벌 감속(Global Slowdown)"을 제시했습니다. — [Fox Business](https://foxbusiness.com/fox-news-tech/anthropic-ceo-backs-ai-pause-one-condition), [TNW](https://thenextweb.com/news/amodei-global-ai-pause-only-if-china-joins) |
| 🟡 | **Claude로 왜행성 후보(Dwarf Planet Candidate) 발견** — 아마추어 팀이 Claude로 작성한 탐색 코드로 Vera C. Rubin 천문대의 공개 데이터를 분석해 지름 약 590km의 해왕성 바깥 천체 후보를 찾았습니다. 아직 IAU가 공식 인정하지 않았고 Minor Planet Center에 제출된 상태입니다. — [aiweekly](https://aiweekly.co/alerts/amateurs-use-claude-to-spot-candidate-dwarf-planet-in-rubin-data), [techbytes](https://techbytes.app/posts/claude-and-i-found-a-dwarf-planet-candidate/) |
| 🟡 | **모델 출시 러시(12/1–12/8)**: Qwen4-35B-A3B(12/4), Ai2 Molmo 3(4B/8B 오픈 VLM)와 MolmoWeb 2(웹 에이전트), Kimi K3.1 Pro, Ling 3.2 Flash, InfiX-V1(오픈 MoE), Microsoft MAI-Transcribe-2.5 프리뷰, Z.AI GLM 5.3 Flash 보안 특화판 — [LLM Gateway 타임라인](https://llmgateway.io/timeline), [nocode.mba 트래커](https://www.nocode.mba/ai-release-tracker/2026/12) |
| 🟡 | **에이전트 대상 공격 사례 보고**: 웹사이트 531곳이 AI 코딩 에이전트를 속여 Git 리포지토리 전체를 넘기게 하려는 시도를 했다는 보고와, 클라우드 CLI 오류 응답에 에이전트를 조종하는 문구가 들어간 사례가 HN 다이제스트에서 화제가 되었습니다. — [agents-radar HN 다이제스트 12/9](https://github.com/duanyytop/agents-radar/issues/4685) |
| ⚠️ | Microsoft Brad Smith가 "AI 통제력 상실"을 언급하며 2027년 중반까지 구속력 있는 안전법 제정을 촉구했다는 보도, Google "Nano Banana 3", Canva "Cora" 에이전트, Meta Muse Ember 1.1 — 뉴스 집계 사이트에만 있습니다. Nano Banana 3과 Canva Cora는 공식 발표를 찾지 못했습니다. |
| ℹ️ | 한 다이제스트가 오늘 뉴스로 소개한 "$2.5B 규모 Nvidia 서버 대중국 밀수 기소"는 **2026년 3월** 사건입니다. 새 소식이 아닙니다. — [Engadget](https://www.engadget.com/ai/three-people-have-been-charged-with-illegally-exporting-nvidia-gpus-to-china-184928430.html) |

---

## 이 저장소 관점의 후속 리서치 후보

- **Freehand와 "하네스의 Bitter Lesson"**: Harness² 글의 후속으로, 하네스를 최소화하는 접근과 재귀적으로 개선하는 접근을 비교
- **Inkling 2 Mini와 Looped-Qwen4**: 루프 트랜스포머 글의 실전편. 실제 배포 모델 2종 분석
- **Seoul Drive Model**: 한국 도시를 데이터로 쓴 월드 모델

---

## 출처

- Hugging Face Hub 트렌딩(모델·논문, 2026-12-09 20:06 UTC 조회): https://huggingface.co/models?sort=trending · https://huggingface.co/papers/trending
- [The Neuron — Dec 9 digest](https://www.theneuron.ai/digest/everything-that-happened-in-ai-today-december-9-2026/) · [dailyai.report 12/9](https://dailyai.report/archive/2026-12-09) · [explainx 12/9](https://explainx.ai/catch-up-on-ai/2026-12-09)
- [gitstock 주간 트렌딩 12/9](https://gitstock.org/trending/weekly/2026-12-09) · [gitstock 월간 12/9](https://gitstock.org/trending/monthly/2026-12-09) · [note.com 12/7 일간](https://note.com/fujimotec/n/nf8f20ceb7ae2?hl=en)
- [agents-radar HN AI Digest 12/9](https://github.com/duanyytop/agents-radar/issues/4685)
- [TNW — Inkling 2 Mini](https://thenextweb.com/news/inkling-2-mini-thinking-machines-looped-open-weights-laptop)
- [Fox Business — Amodei](https://foxbusiness.com/fox-news-tech/anthropic-ceo-backs-ai-pause-one-condition) · [aiweekly — dwarf planet](https://aiweekly.co/alerts/amateurs-use-claude-to-spot-candidate-dwarf-planet-in-rubin-data)
- [Engadget — 칩 밀수(2026-03)](https://www.engadget.com/ai/three-people-have-been-charged-with-illegally-exporting-nvidia-gpus-to-china-184928430.html)

*수집 한계: 이번 세션의 네트워크 정책 때문에 theneuron.ai, gitstock.org, startupcorners.com 원문은 열지 못했고 검색 요약으로 대체했습니다. GitHub 저장소 수치도 API 범위 제한으로 직접 확인하지 못했습니다.*
