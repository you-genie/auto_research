# 데일리 테크 트렌드 – 2026-12-22

> 기준 시각: 2026-12-22 20:00 UTC (한국 시각 12-23 05:00). 관심 분야는 이 레포의 주제(AI 에이전트, 모델, 개발 도구)로 잡았습니다.
> 표기: **[1차]** 공식 페이지·저장소를 직접 확인, **[보도]** 검색 결과로 본 언론 보도(원문 미열람). 성능 수치는 별도 표시가 없으면 개발사 자체 발표입니다.

## 오늘의 핵심 3가지

1. **Anthropic이 Claude Opus 5.6과 Sonnet 5.6을 출시했습니다(12-21).** 가격은 그대로이고, Opus 5.6에서는 LLM 사전학습(pretraining) 연구 요청이 차단됩니다.
2. **OpenAI가 같은 날 GPT-6.2 Cyber와 GPT-Ada를 공개했습니다.** 둘 다 선별된 고객만 쓸 수 있습니다.
3. **미국 하원이 AI 칩 수출통제 법안을 331 대 0으로 통과시켰습니다(12-21).** 대통령 서명 여부는 아직 불확실합니다.

## 1. 트렌딩 키워드

| 키워드 | 발음 | 뜻과 주목 이유 |
|---|---|---|
| **Computer-use agent** (컴퓨터 사용 에이전트) | /kəmˈpjuːtər juːs ˈeɪdʒənt/ 컴퓨터 유스 에이전트 | 화면을 보고 클릭·입력하는 AI. OpenAI Skydive(12-14) 이후 오픈소스 대안이 쏟아지고 있습니다 |
| **Harness** (하네스) | /ˈhɑːrnɪs/ 하니스 | 모델을 에이전트로 움직이게 하는 프롬프트·도구·메모리 등 주변 시스템. 재귀적 개선, 형식 검증으로 연구가 넓어지는 중입니다 |
| **Gated access** (제한적 접근) | /ˈɡeɪtɪd ˈækses/ 게이티드 액세스 | 고성능 모델을 승인된 고객에게만 여는 방식. GPT-Ada, GPT-6.2 Cyber가 해당됩니다 |
| **Pretraining** (사전학습) | /ˌpriːˈtreɪnɪŋ/ 프리트레이닝 | LLM의 기초 학습 단계. Anthropic의 연구 차단 정책으로 논쟁거리가 됐습니다 |
| **Formal verification** (형식 검증) | /ˈfɔːrməl ˌverɪfɪˈkeɪʃən/ 포멀 베리피케이션 | 코드가 명세대로 동작함을 수학적으로 증명하는 기법. Rattle, vHarness가 사례입니다 |
| **Agent-to-agent** (에이전트 간 통신) | /ˈeɪdʒənt tə ˈeɪdʒənt/ 에이전트 투 에이전트 | 서로 다른 사람의 AI끼리 협의하는 방식. Meta Muse Network가 소비자용으로 내놓았습니다 |

## 2. 주목할 GitHub 저장소

별(star) 수는 12-22 조회 기준입니다.

| 저장소 | 별 | 설명 |
|---|---|---|
| [NVIDIA/NOCA](https://github.com/NVIDIA/NOCA) | 8,252 (오늘 +2,494) | 격리된 컴퓨터에서 에이전트를 돌리고 도구 승인 과정을 점검하는 연구용 도구. v0.0.1은 12-16, 시험판 v0.0.2는 12-22 공개 |
| [google/GNM](https://github.com/google/GNM) (발음은 genome, /ˈdʒiːnoʊm/ 지놈) | 8,092 (오늘 +2,300) | 3D 인체 파라메트릭 모델. 12-21에 전신 모델 GNM Body 프리뷰 추가. Apache 2.0 |
| [anthropics/rattle](https://github.com/anthropics/rattle) (/ˈrætl/ 래틀) | 약 31,400 | Rust와 비슷한 검증용 언어. **연구 프리뷰이며 유지보수와 보안 감사가 없어 실무 사용은 금물** |
| [jonathanmuller/NoModem](https://github.com/jonathanmuller/NoModem) | 약 10,500 | 5달러짜리 ESP32-S3의 Wi-Fi 무선부를 LTE 단말로 쓰는 프로젝트. 면허 주파수로 송신하므로 국내 전파 규제 확인이 필요합니다 |
| [walidboulanouar/freefall](https://github.com/walidboulanouar/freefall) | 약 40,000 | Skydive의 오픈소스 대안. 화면과 음성을 모델로 보내므로 권한 설정에 주의하세요 |
| [openhackai/OpenHack](https://github.com/openhackai/OpenHack) | 4,821 (오늘 +1,088) | 소스 코드와 웹 앱을 점검하는 로컬 AI 보안 스캐너. 허가받은 대상에만 사용 |
| [warpdotdev/open-factory-spec](https://github.com/warpdotdev/open-factory-spec) | 약 1,800 | 에이전트 개발 체계(software factory)를 Markdown과 YAML로 정의하는 공개 명세 |
| [google-research/harness2](https://github.com/google-research/harness2) | 32,225 (오늘 +516) | 하네스를 스스로 개선하는 프레임워크. [기존 해부 글](../2026-11-30-harness-squared/) 참고 |

## 3. 지켜볼 기술과 모델

**오픈 웨이트 모델 (open-weight, /ˈoʊpən weɪt/ 오픈 웨이트), Hugging Face 트렌딩 [1차]**

- [Mistral NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview): 현재 트렌딩 1위. 더 큰 [Flash 422B](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)도 함께 올라 있습니다.
- [Meta Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B): 트렌딩 2위.
- [DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214): 트렌딩 3위. 에이전트 작업을 강화한 업데이트로 소개됩니다.
- [NVIDIA Nemotron-Labs-Cascade-3-30B-A3B](https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B): 12-22에 갱신돼 트렌딩에 진입했습니다.

**논문 (초록·요약만 확인)**

- [Self-Managing Agent Teams](https://huggingface.co/papers/2612.34628) (추천 173, 최신 일간 목록에서 최다): 역할을 스스로 나누는 에이전트 팀이 관리자 주도형 팀보다 나았다는 결과입니다.
- [CyberPlayground](https://huggingface.co/papers/2612.18102) (추천 151): 저장소 단위로 취약점 탐지 능력을 재는 벤치마크입니다.
- [Freehand](https://huggingface.co/papers/2612.02442) (추천 118): 미리 정한 규칙을 줄인 단순한 하네스가 더 낫고, 모델이 강할수록 차이가 커진다고 주장합니다.
- [INTELLECT-4](https://huggingface.co/papers/2612.35428): 장기 에이전트 작업을 겨냥한 284B MoE 모델입니다.

## 4. 주요 뉴스 (대부분 12-21~22)

**AI 모델**

- **Claude Opus 5.6 / Sonnet 5.6** [1차]: 100만 토큰당 입력/출력 가격은 Opus $4/$20, Sonnet $2/$10. 무료 이용자의 기본 모델은 Sonnet 5.6입니다. FrontierCode 2.0 Main 점수는 57.6%와 52.1%. [발표문](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
- **LLM 사전학습 연구 차단** [1차]: 데이터, 토크나이저, 아키텍처, 옵티마이저, 스케일링 연구가 대상입니다. Opus 5.6에만 적용되고, 걸린 요청은 Opus 5.5로 넘어갑니다. 회사는 영향받는 세션을 0.1% 미만으로 추정합니다. [정책](https://www.anthropic.com/news/expanding-safeguards-ai-research)
  - 반발로 Anthropic만 사용을 금지하는 [MITNC 라이선스](https://github.com/the-shop/mitnc)가 나와 나흘 만에 별 약 21,700개를 모았습니다.
- **Anthropic의 14일 대기 실험** [1차]: 새 최상위 모델을 14일간 성능 연구에 쓰지 않는 제도를 시험했습니다. [글](https://www.anthropic.com/news/piloting-a-speed-limit)
- **GPT-6.2 Cyber / GPT-Ada** [보도]: Cyber는 승인제 보안 프로그램으로, GPT-Ada는 신규 프로그램 Voyager로 제공됩니다. [CNBC](https://www.cnbc.com/2026/12/21/anthropic-claude-opus-sonnet-5-6-models.html), [Fortune](https://fortune.com/2026/12/21/openai-debuts-gpt-6-2-cyber-and-gpt-ada-bringing-its-model-release-count-to-over-50-for-the-year/)

**제품과 플랫폼**

- **Meta Muse Network** [보도]: 친구끼리 각자의 AI 에이전트를 연결해 일정을 조율합니다. 양쪽 승인이 필요합니다. [The Next Web](https://thenextweb.com/news/meta-muse-network-agents-coordinate-plans)
- **Google의 글 삭제** [보도]: AI 답변 때문에 출처를 클릭하는 사람이 "far fewer"(훨씬 적다)라고 쓴 Google Cloud 글이 12-20에 내려갔습니다. Google은 편집 실수라고 해명했습니다. [Press Gazette](https://pressgazette.co.uk/news/google-says-editorial-lapse-led-to-blog-stating-far-fewer-clickthroughs-because-of-ai/)

**정책**

- **Export Controls Modernization Act of 2026** [보도]: 상원에 이어 하원도 통과했습니다. Nvidia Blackwell 같은 첨단 칩의 중국행을 막고 의회의 감독권을 강화합니다. [Quartz](https://qz.com/house-passes-ai-chip-export-controls-trump-122126), [ABC News](https://abcnews.com/Politics/house-vote-senate-passed-chip-export-control-package/story?id=139093252)

**국내**

- **SK하이닉스** [보도]: 미국 실리콘밸리에 고객사 AI 칩과 자사 메모리를 함께 검증하는 테스트베드를 짓습니다. [아시아경제](https://view.asiae.co.kr/article/2026122220332625374)
- **삼성전자·SK하이닉스** [보도]: 12월 공시 기준 반도체 장비 발주가 3,623억 원입니다. [스타뉴스](https://www.starnewskorea.com/business-life/2026/12/22/2026122210460874210)

**보안 (지난주, 패치 확인 권장)**

- **CISA KEV** [보도]: 실제 공격에 쓰인 취약점 목록에 [12-16에 22건](https://www.cisa.gov/news-events/alerts/2026/12/16/cisa-adds-22-known-exploited-vulnerabilities-catalog)(Cisco ASA/FTD, FortiWeb, F5 BIG-IP, Veeam, SAP NetWeaver 등), [12-18에 10건](https://www.cisa.gov/news-events/alerts/2026/12/18/cisa-adds-10-known-exploited-vulnerabilities-catalog)(주로 Mitel MiCollab)이 추가됐습니다. 12-21~22 추가분은 찾지 못했습니다.

## 조사 한계

- Hacker News, CISA, 일부 뉴스 사이트는 이 세션의 네트워크 설정에서 막혀 직접 열지 못했습니다.
- 별 수는 관심도일 뿐 품질이나 안전성의 증거가 아닙니다. 홍보성으로 보이는 급상승 저장소는 뺐습니다.
- 저장소 코드는 실행하거나 검증하지 않았습니다.
