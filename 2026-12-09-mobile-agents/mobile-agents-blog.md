---
layout: default
title: "모바일 폰을 조작하는 AI 에이전트 지형도: Playwright for Mobile부터 OEM 폰 에이전트·전화 대행 앱·벤치마크까지 (2026)"
date: 2026-12-09
categories: [research, ai-agents]
tags: [mobile-agent, gui-agent, mobilewright, mobile-mcp, appium, maestro, autoglm, android, ios, androidworld, computer-use]
---

# 모바일 폰을 조작하는 AI 에이전트 지형도

> 📊 **발표자료**: [mobile-agents-presentation.pptx](./mobile-agents-presentation.pptx)

<div class="doc-hero" markdown="1">
**이 글이 답하려는 질문** — 웹에는 Playwright가 있고 그 위에 browser-use, Stagehand 같은 에이전트 계층이 쌓였다. 그렇다면 모바일에는 무엇이 있는가. "폰을 조작하는 AI"라는 한 문장 아래에는 사실 **서로 다른 세 종류의 제품**(전화 통화 대행 앱, 화면 UI를 직접 조작하는 에이전트, 테스트 자동화 도구)이 섞여 있고, 소비자 앱·오픈소스 프레임워크·제조사 OS·빅랩·QA 도구·학술 연구가 각자 다른 층에서 경쟁한다. 이 글은 약 40개 서비스와 프로젝트를 9개 카테고리로 나눠 한 장의 지도로 정리한다.

**3줄 요약**
1. 모바일판 Playwright는 **Mobilewright**(mobile-next, Apache-2.0)다. 같은 팀의 **mobile-mcp**(접근성 트리 기반 MCP 서버)를 기반으로 Playwright식 로케이터·auto-wait API를 얹었다. 다만 저장소 스타 수가 수백 단위로 아직 초기이고, 레거시 표준 **Appium**(스타 약 2.2만)과 **Maestro**(약 1.7만)가 생태계 기준점이다.
2. "자연어로 폰을 모는 에이전트"는 Android에 집중돼 있다. 오픈소스(minitap mobile-use, MobileUse, droidrun, Open-AutoGLM)는 대부분 ADB·접근성 서비스로 화면을 읽고, iOS는 시뮬레이터 위주이거나 실기기 지원이 제한된다. 제조사 계열(Zhipu AutoGLM, Honor YOYO, vivo)은 중국 앱 생태계에 묶여 있다.
3. 벤치마크로 보면 AndroidWorld는 90% 이상 주장이 나올 만큼 포화됐지만, 새 벤치마크(MobileWorld 최고 51.7%, AndroidDaily 최고 62.0%)에서는 점수가 크게 내려간다. **자체 주장 점수를 그대로 비교하면 안 된다.**
</div>

<div class="toc" markdown="1">
<span class="toc-title">목차</span>
1. [왜 지금 모바일 에이전트인가](#sec1)
2. ["폰을 조작한다"의 세 가지 의미](#sec2)
3. [전체 지형도](#sec3)
4. [카테고리별 대표 서비스](#sec4)
5. [Playwright류 심층: mobile-next 계열과 관찰 방식 비교](#sec5)
6. [벤치마크로 보는 성숙도](#sec6)
7. [무엇을 고를 것인가](#sec7)
8. [한계와 검증 노트](#sec8)
9. [참고문헌](#sec9)
10. [학습 퀴즈](#sec10)
</div>

---

## 1. 왜 지금 모바일 에이전트인가 {#sec1}

### 1.1 웹에서 모바일로 번진 계보

웹에서는 저수준 브라우저 제어(Playwright) 위에 LLM이 판단하는 에이전트 계층이 올라가는 구조가 자리 잡았다. 모바일도 같은 순서를 밟고 있다. 먼저 학술 연구(AppAgent, Mobile-Agent)가 "스크린샷을 보고 탭한다"는 가능성을 보였고, 이후 빅랩의 computer use와 중국 제조사의 폰 에이전트가 제품화했으며, 2026년에는 개발자 도구(Mobilewright, mobile-mcp)와 소비자 앱(전화 대행)이 동시에 쏟아졌다.

```mermaid
timeline
    title 모바일·GUI 에이전트 주요 이정표
    2023-12 : AppAgent 논문 (arXiv 2312.13771)
    2024-01 : Mobile-Agent v1 (스크린샷 비전 기반)
    2024-05 : AndroidWorld 벤치마크 (116 태스크)
    2024-06 : Mobile-Agent-v2 (3 에이전트 구조)
    2024-10 : Anthropic computer use (10-22) : Honor MagicOS 9 / YOYO (10-23)
    2025-01 : OpenAI Operator
    2025-07 : Operator가 ChatGPT agent로 통합 (07-17)
    2025-08 : Mobile-Agent-v3 / GUI-Owl (08-20)
    2025-12 : Zhipu AutoGLM 오픈소스 (12-08~09) : MobileWorld · MobiBench
    2026-05 : Project Mariner 종료 (05-04) : AndroidDaily
    2026-09 : Gemini Call for Me 베타 (09-24)
    2026-12 : QA.tech AI Mobile Testing (Product Hunt)
```

타임라인의 날짜는 공식 자료로 확인된 것과 보도 기준을 섞어 표시했다. 확인 수준은 8절의 표에 따로 정리했다.

### 1.2 Android는 열려 있고 iOS는 닫혀 있다

모바일 에이전트가 웹보다 어려운 이유는 접근 경로가 OS 정책에 좌우되기 때문이다. 이번에 확인한 공개 저장소들의 지원 범위를 보면 차이가 분명하다.

| 프로젝트 | Android | iOS | 비고 |
| :--- | :--- | :--- | :--- |
| mobile-mcp | 에뮬레이터 + 실기기(adb) | 시뮬레이터 + 실기기(USB, 신뢰 설정) | [\[3\]](#ref3){:.cite} |
| Mobilewright | 지원 | 지원(macOS + Xcode 필요) | [\[2\]](#ref2){:.cite} |
| minitap mobile-use | 실기기 + 에뮬레이터 | **시뮬레이터만**, 실기기 미지원 | [\[6\]](#ref6){:.cite} |
| Maestro | 에뮬레이터 + 실기기 | 시뮬레이터, "실기기는 아직 미지원" | [\[4\]](#ref4){:.cite} |
| Open-AutoGLM | ADB로 제어 | 해당 없음(HarmonyOS는 HDC로 지원) | [\[10\]](#ref10){:.cite} |

Android는 ADB와 접근성 서비스라는 공식 통로가 있어 서드파티가 화면을 읽고 조작할 수 있다. 반면 iOS는 실기기 제어가 USB 연결과 개발자 도구 경로에 의존하고, 앱 안에서 다른 앱을 조작하는 서드파티 에이전트는 확인된 사례가 없다. 이 마지막 판단은 이번에 조사한 저장소와 제품들에서 iOS 화면 조작 에이전트가 발견되지 않았다는 관찰이며, Apple의 정책 문서를 직접 검증한 결론은 아니다.

---

## 2. "폰을 조작한다"의 세 가지 의미 {#sec2}

지형도를 그리기 전에 용어부터 나눠야 한다. 사용자가 요청한 목록에는 성격이 전혀 다른 제품이 섞여 있다.

```mermaid
flowchart TB
  Q["'폰을 조작하는 AI'"]
  A["<b>A. 전화(통화) 대행</b><br/>AI가 업체에 전화를 걸어<br/>예약·문의를 처리<br/>폰의 화면은 건드리지 않음"]
  B["<b>B. 화면 UI 조작 에이전트</b><br/>탭·스와이프·입력으로<br/>앱을 직접 사용<br/>(GUI agent)"]
  C["<b>C. 테스트 자동화</b><br/>사람이 짠 시나리오를<br/>결정적으로 재현<br/>(+ AI 보조)"]
  Q --> A
  Q --> B
  Q --> C
  A --> A1["Pickle · Pally · Callio<br/>Instinct · Assindo · ClawCall<br/>Carly · Arlo · Gemini Call for Me"]
  B --> B1["오픈소스 · OEM · 빅랩 · 학술"]
  C --> C1["Appium · Maestro · Mobilewright<br/>QA.tech · Drizz · MobileBoost 등"]
  classDef a fill:#fff4e6,stroke:#d9822b,color:#7a3e00;
  classDef b fill:#eef4fb,stroke:#4a7fb5,color:#1F4E79;
  classDef c fill:#f3f8ee,stroke:#6a9a4a,color:#2f5a1a;
  class A,A1 a;
  class B,B1 b;
  class C,C1 c;
```

- **A. 전화 대행**은 "phone"이 전화기가 아니라 **전화 통화**를 뜻한다. 에이전트가 음성으로 사람과 말하고, 폰 UI는 조작하지 않는다.
- **B. 화면 UI 조작**이 학술에서 GUI agent라 부르는 영역이다. Playwright와 가장 직접적으로 대응하는 층이다.
- **C. 테스트 자동화**는 Playwright의 본래 용도다. 모바일에서는 Appium, Maestro가 이 자리를 차지하고, Mobilewright가 Playwright 스타일로 도전한다.

B와 C는 기술(접근성 트리, 스크린샷, 로케이터)을 공유하며, 같은 프로젝트가 양쪽에 걸치는 경우가 많다. Mobilewright는 테스트 프레임워크이면서 에이전트용 CLI·MCP 서버를 함께 제공하고 [\[2\]](#ref2){:.cite}, droidrun/mobilerun은 "모바일 앱 테스트, QA, AI 에이전트 실행"을 한 프로젝트의 목적으로 내건다. [\[9\]](#ref9){:.cite}

---

## 3. 전체 지형도 {#sec3}

```mermaid
mindmap
  root((모바일 에이전트<br/>지형도))
    1 전화 대행 앱
      Pickle
      Pally
      Callio
      Instinct
      Assindo
      ClawCall
      Carly / Arlo
      Gemini Call for Me
    2 Playwright류 프레임워크
      Mobilewright
      mobile-mcp
      Maestro
      Appium
      Playwright 자체
    3 오픈소스 LLM 폰 에이전트
      minitap mobile-use
      MadeAgents MobileUse
      droidrun / mobilerun
      Open-AutoGLM
      app-use
    4 OEM 폰 에이전트
      Zhipu AutoGLM
      Honor YOYO
      vivo PhoneGPT / Jovi
    5 빅랩
      Anthropic computer use
      Claude in Chrome / Cowork
      OpenAI Operator
      Google Project Mariner
    6 QA 테스팅 에이전트
      QA.tech
      MobileBoost
      Drizz
      Testsigma
      KaneAI
    7 웹 비교군
      browser-use
      Stagehand
      Skyvern
      Browserbase
    8 학술 원류
      Mobile-Agent
      AppAgent
    9 벤치마크
      AndroidWorld
      MobileWorld
      MobiBench
      AndroidDaily
      MobileBench-OL
      A3
```

아래 표는 이번에 다룬 모든 항목을 한 줄씩 요약한다. 마지막 열은 이번 조사에서 공식 소스(저장소, 공식 블로그, arXiv)로 직접 확인했는지를 나타낸다.

| # | 카테고리 | 서비스 | 형태 | 핵심 한 줄 | 확인 |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | 전화 대행 | Pickle | iOS/Android 앱 | 개인 에이전트, 친구의 에이전트와 대화, 막히면 직접 전화 | 2차 |
| 2 | 전화 대행 | Pally | 문자(iMessage/RCS)·전화 | 예약·견적·대기를 대신 처리 | 2차 |
| 3 | 전화 대행 | Callio | 앱 | Google Maps 업체에 전화 후 요약·트랜스크립트 | 2차 |
| 4 | 전화 대행 | Instinct | 문자·전화, 초대제 | 컨시어지(전화) 기능 추가 | 2차 |
| 5 | 전화 대행 | Assindo | 앱 | 수신 응대 + 발신 컨시어지 | 스토어 |
| 6 | 전화 대행 | ClawCall | MCP 커넥터·ChatGPT 플러그인 | 에이전트에 미국 전화 발신 능력 부여 | 2차 |
| 7 | 전화 대행 | Carly | 문자·전화 | 비즈니스 지향 어시스턴트 | 벤더 |
| 8 | 전화 대행 | Arlo | iMessage·Slack·Teams | 식당에 전화하고 결과를 문자로 회신 | 벤더 |
| 9 | 전화 대행 | Gemini Call for Me | Pixel 11 베타 | OS 내장, 미국 한정 | 보도 |
| 10 | Playwright류 | Mobilewright | OSS, Apache-2.0 | Playwright 스타일 모바일 API | 저장소 |
| 11 | Playwright류 | mobile-mcp | OSS MCP, Apache-2.0 | 접근성 트리 기반 MCP 서버 | 저장소 |
| 12 | Playwright류 | Maestro | OSS, Apache-2.0 | YAML 플로우 + 공식 MCP | 저장소 |
| 13 | Playwright류 | Appium | OSS, Apache-2.0 | WebDriver 기반 레거시 표준 | 저장소 |
| 14 | Playwright류 | Playwright(참고) | OSS | 모바일은 Chrome/WebView만 실험적 | 공식 문서 |
| 15 | OSS 에이전트 | minitap mobile-use | OSS, Apache-2.0 | 자연어 Android/iOS(시뮬레이터) | 저장소 |
| 16 | OSS 에이전트 | MadeAgents MobileUse | OSS, MIT | 계층적 reflection, ADB | 저장소+논문 |
| 17 | OSS 에이전트 | droidrun/mobilerun | OSS, MIT | 접근성 서비스 Portal, 멀티 LLM | 저장소 |
| 18 | OSS 에이전트 | Open-AutoGLM | OSS, Apache-2.0 | 9B VLM + ADB 루프 | 저장소 |
| 19 | OSS 에이전트 | app-use | PyPI | 경량 앱 제어 프레임워크 | **미확인** |
| 20 | OEM | Zhipu AutoGLM | 앱·모델 | 50+ 중국 앱, 로컬+클라우드 | 보도 |
| 21 | OEM | Honor YOYO | MagicOS 9.0 | 실행형(LAM) 어시스턴트, 중국 한정 | 보도 |
| 22 | OEM | vivo PhoneGPT/Jovi | OriginOS | BlueLM + Harness 계층 | 보도 |
| 23 | 빅랩 | Anthropic computer use | API(베타, 2024-10-22) | 범용 화면 조작 모델 | 공식 |
| 24 | 빅랩 | Claude in Chrome / Cowork | 브라우저 확장·앱 | 모바일은 원격 조종용 | 공식 |
| 25 | 빅랩 | OpenAI Operator | 2025-01 출시 | ChatGPT agent에 통합 | 공식 |
| 26 | 빅랩 | Google Project Mariner | 연구 프로토타입 | 2026-05-04 종료, Gemini Agent로 이관 | 보도 |
| 27 | QA | QA.tech AI Mobile Testing | SaaS | 자율 모바일 테스트 | 2차 |
| 28 | QA | MobileBoost (GPT Driver) | SaaS | 네이티브 iOS/Android E2E 에이전트 | 2차 |
| 29 | QA | Drizz | SaaS | 비전 AI, 영어로 테스트 작성 | 2차 |
| 30 | QA | Testsigma (Atto) | SaaS | 유지보수 자동화 에이전트 | 벤더 |
| 31 | QA | KaneAI (LambdaTest) | SaaS | 자연어 테스트 + CLI | 벤더 |
| 32 | 웹 비교 | browser-use | OSS, MIT | 최다 스타 웹 에이전트 | 저장소 |
| 33 | 웹 비교 | Stagehand | OSS, MIT | act/observe/extract | 저장소 |
| 34 | 웹 비교 | Skyvern | OSS, AGPL-3.0 | 비전 우선, Playwright 확장 | 저장소 |
| 35 | 웹 비교 | Browserbase | 클라우드 | Stagehand 제작사 | 부분 |
| 36 | 학술 | Mobile-Agent (v1~v3) | OSS, MIT | 비전 기반 → 3 에이전트 → GUI-Owl | 저장소+논문 |
| 37 | 학술 | AppAgent (+AppAgentX) | OSS, MIT | 탐색·데모로 문서 생성 | 저장소 |

여기에 벤치마크 6종(AndroidWorld, MobileWorld, MobiBench, AndroidDaily, MobileBench-OL, A3)을 더해 **서비스·프로젝트 37개 + 핵심 벤치마크 6개**를 다룬다. 구버전 벤치마크(AndroidArena, MobileAgentBench, AndroidLab, LlamaTouch)는 이름만 확인했고 이번에 검증하지 않았다.

---

## 4. 카테고리별 대표 서비스 {#sec4}

### 4.1 소비자용 전화 대행·개인 비서 앱

이 카테고리는 폰 화면을 조작하지 않는다. 대신 **음성 통화**라는, 웹에는 없는 채널을 에이전트에 열어 준다. 공통 패턴은 "문자나 앱으로 요청 → 에이전트가 업체에 전화 → ARS 메뉴·대기 처리 → 요약과 트랜스크립트 회신"이다.

```mermaid
sequenceDiagram
  participant U as 사용자
  participant A as 전화 대행 에이전트
  participant B as 업체(사람/ARS)
  U->>A: "이번 주 토요일 7시 4인 예약해줘" (문자/앱)
  A->>U: 질문할 내용 미리보기 (일부 앱은 승인 후 발신)
  U->>A: 승인
  A->>B: AI임을 밝히고 통화 시작
  B-->>A: ARS 메뉴 · 대기 · 응답
  A->>A: 메뉴 통과, 대기 처리
  A-->>U: 결과 요약 + 트랜스크립트
```

| 서비스 | 접근 방식 | 확인된 특징 | 가격·제한 (출처 간 상충 있음) |
| :--- | :--- | :--- | :--- |
| **Pickle** | iPhone·Android 앱 | 에이전트끼리 대화(agent-to-agent), 온라인으로 안 되면 직접 전화, 일일 통화 제한 [\[26\]](#ref26){:.cite} | 리뷰는 월 $20~$200 요금제, 다른 기사는 월 $8.99 프리미엄을 언급해 **불일치** [\[27\]](#ref27){:.cite} |
| **Pally** | iMessage/RCS 또는 전화 | 식당 예약, 견적 확인, 대기 시간을 대신 처리 [\[29\]](#ref29){:.cite} | 가격 미확인 |
| **Callio** | 앱 | 미국 내 Google Maps 업체에 발신, 영어·스페인어·중국어로 요청 접수, 발신 전 승인 단계, 요약·트랜스크립트 회신 [\[28\]](#ref28){:.cite} | 가격 미확인. 수신 응대 앱 Call.io와 다른 제품 |
| **Instinct** | 문자·전화 | 초대제 개인 에이전트, 9월 16일 Concierge(전화) 기능 발표 [\[30\]](#ref30){:.cite} | 대기자 명단 |
| **Assindo** | iOS·Android·웹 | AI 리셉셔니스트(수신)와 컨시어지(발신) [\[31\]](#ref31){:.cite} | 무료 플랜에 수신 월 5분, 유료 월 $9.99라는 요청 메모는 **미확인** |
| **ClawCall** | MCP 커넥터, ChatGPT 플러그인 | 에이전트가 미국 번호로 발신, 메뉴·대기 처리, 결과·트랜스크립트 반환 [\[32\]](#ref32){:.cite} | 무료 체험 후 월 $4.99~$8.99로 출처마다 다름. 커버리지도 US 또는 US+Canada로 상충 |
| **Carly** | 문자·전화 | 비즈니스 지향, 가입 시 상담 필요 [\[33\]](#ref33){:.cite} | 벤더 블로그 기준 월 $35부터 |
| **Arlo** | iMessage·Slack·Teams | 식당 전화, 대기 후 결과 문자 [\[33\]](#ref33){:.cite} | 벤더 블로그 기준 |
| **Gemini Call for Me** | Pixel 11 전화 앱 | 2026-09-24 베타. Gemini Live 음성으로 통화하고 Direct My Call, Hold for Me와 연동. 실시간 트랜스크립트, 사용자 개입 가능, 미국 번호만, 응급 번호 불가, 일일 제한 [\[23\]](#ref23){:.cite}[\[24\]](#ref24){:.cite} | 미국 18세 이상, Google AI 유료 구독, Phone 공개 베타 필요 [\[25\]](#ref25){:.cite} |

<div class="callout callout-warn" markdown="1">
**소싱 노트.** 이 카테고리의 대부분은 앱 스토어 설명, 디렉터리 사이트, 경쟁 업체 블로그가 근거다. 특히 가격은 출처마다 다르므로 표의 숫자를 구매 판단에 쓰지 말고 각 공식 페이지에서 확인해야 한다.
</div>

### 4.2 Playwright류 모바일 UI 자동화 프레임워크

사용자가 떠올린 "Playwright 같은 애들"이 이 카테고리다. 먼저 **Playwright 자체는 모바일 네이티브 앱을 제어하지 못한다.** 공식 문서가 설명하는 Android 지원은 실험적이며 Chrome for Android와 Android WebView에 한정된다. [\[1\]](#ref1){:.cite}

| 도구 | 접근 방식 | 라이선스 | 스타 수 | 특징 |
| :--- | :--- | :--- | :--- | :--- |
| **Mobilewright** | `getByRole`, `getByText`, `getByLabel`, `getByTestId` 로케이터, auto-wait·재시도 assertion | Apache-2.0 | 약 535 | Inspector·Codegen·HTML 리포트, 에이전트용 CLI와 MCP 서버, 릴리스 탭은 비어 있음 [\[2\]](#ref2){:.cite} |
| **mobile-mcp** | 접근성 트리 우선, 필요시 스크린샷+좌표 | Apache-2.0 | 약 11.2k | 시뮬레이터·에뮬레이터·실기기, 다수 에이전트 클라이언트 연동, 화면 녹화·크래시 로그 도구 [\[3\]](#ref3){:.cite} |
| **Maestro** | 선언적 YAML 플로우(`tapOn`, `assertVisible`) | Apache-2.0 | 약 16.7k | `maestro mcp`로 공식 MCP 내장, Studio는 비오픈소스, Cloud는 유료 [\[4\]](#ref4){:.cite} |
| **Appium** | W3C WebDriver, UiAutomator2·XCUITest 드라이버 | Apache-2.0 | 약 22.3k | 생태계 최대, 네이티브·하이브리드·모바일 웹 전환 [\[5\]](#ref5){:.cite} |

요청 메모에 있던 서드파티 `maestro-mcp` 래퍼(luxury-labs, 32 tools)는 이번에 검증하지 못했다. 공식 Maestro가 CLI에 MCP를 내장했으므로 래퍼가 꼭 필요한지는 따로 확인이 필요하다.

### 4.3 LLM이 자연어로 폰을 모는 오픈소스 에이전트

| 프로젝트 | 제어 경로 | 라이선스 | 스타 수 | 성능 주장 (모두 자체 보고) |
| :--- | :--- | :--- | :--- | :--- |
| **minitap-ai/mobile-use** | Android 실기기·에뮬레이터, iOS 시뮬레이터 | Apache-2.0 (README 기준) | 약 3.5k | AndroidWorld 100% 완료를 "최초"라고 주장, 논문 arXiv 2602.07787 [\[6\]](#ref6){:.cite} |
| **MadeAgents/MobileUse** | USB + ADB, 계층적 reflection, 능동 탐색, 멀티 에이전트 | MIT | 확인 안 함 | 2025-09-10 공지로 AndroidWorld 75%(스크린샷 전용 중 1위 주장). 논문 arXiv 2507.16853, NeurIPS 2025 채택 [\[7\]](#ref7){:.cite}[\[8\]](#ref8){:.cite} |
| **droidrun/mobilerun** | Android는 Portal 앱(접근성 서비스), iOS는 USB 또는 시뮬레이터 Portal. 매니저-실행자 `--reasoning` 모드 | MIT | 약 10.2k | README 배지 91.4%, 관련 mobile-harness는 AndroidWorld 100%, iOSWorld 98.34% 주장. Python 3.11~3.13 [\[9\]](#ref9){:.cite} |
| **Open-AutoGLM** | 스크린샷 → VLM 좌표 출력 → ADB 실행 루프. HarmonyOS는 HDC | Apache-2.0 | 약 26.7k | AutoGLM-Phone-9B(중국어)·Multilingual 모델 공개, 50+ 중국 Android 앱·60+ HarmonyOS 앱 지원 [\[10\]](#ref10){:.cite} |
| **app-use** | PyPI 경량 앱 제어 프레임워크 | 미확인 | 미확인 | PyPI 페이지가 로드되지 않아 **검증 실패** |

<div class="callout callout-key" markdown="1">
**라이선스 불일치 메모.** minitap mobile-use는 현재 README가 Apache-2.0이고 크레딧 표기를 요청한다. 요청 메모에 있던 "구 PyPI MIT" 표기는 이번에 확인하지 못했다. 쓰려는 버전의 LICENSE 파일을 직접 확인해야 한다.
</div>

### 4.4 OEM·온디바이스 상용 폰 에이전트

```mermaid
flowchart LR
  subgraph T["서드파티 방식 (앱이 OS 밖에서 조작)"]
    AG["Zhipu AutoGLM<br/>50+ 중국 앱 · 로컬+클라우드"]
  end
  subgraph S["시스템 통합 방식 (OS가 에이전트를 내장)"]
    HY["Honor YOYO<br/>MagicOS 9.0 · LAM"]
    VV["vivo Jovi + Harness<br/>OriginOS 7"]
  end
  T -. 앱 생태계 의존 .-> X["중국 슈퍼앱<br/>WeChat · Taobao · Meituan"]
  S -. 제조사 API 연동 .-> X
```

- **Zhipu AutoGLM**: 코어 모델과 phone-use 프레임워크, 데모, Android 어댑터를 2025-12-09 보도 기준으로 오픈소스화했다. WeChat, Taobao, Douyin, Meituan 등 50개 이상 고빈도 중국 앱의 핵심 워크플로를 지원하고, 화면 내용을 읽어 탭·스와이프·입력을 시뮬레이션하며 로컬·클라우드 배포가 모두 가능하다. [\[11\]](#ref11){:.cite} 최초 발표일(요청 메모의 2024-10-25)과 상용 앱이 접근성 서비스를 쓴다는 점은 이번에 확인하지 못했다. 오픈소스 쪽은 ADB 제어임이 확인된다. [\[10\]](#ref10){:.cite}
- **Honor YOYO**: 2024-10-23 MagicOS 9.0 발표 때 "행동을 실행하는" Large Action Model로 소개됐고(커피 주문 예시), 중국 한정이었다. [\[13\]](#ref13){:.cite} 요청 메모의 날짜(10-24)와 "프리인스톨" 표현은 이 기사에서 확인되지 않아 날짜는 10-23으로 정정한다.
- **vivo**: PhoneGPT는 BlueLM 기반 모바일 지능형 에이전트로, 초기 시연은 식당 검색 후 AI가 전화로 예약하는 흐름이었다. [\[14\]](#ref14){:.cite} 2026년의 OriginOS 7에서는 Jovi 에이전트가 휴대폰·PC에 걸친 다단계 작업을 처리하고, LLM이 의도를 해석하면 Harness 계층이 시스템 기능을 호출하는 구조로 보도됐다. 40개 기종에 순차 적용된다. [\[15\]](#ref15){:.cite}

### 4.5 빅랩의 computer use와 폰

| 제품 | 시점 | 상태 | 메모 |
| :--- | :--- | :--- | :--- |
| **Anthropic computer use** | 2024-10-22 공개 베타 | 이후 제품군으로 확장 | 개발자 API로 마우스·키보드를 모사. 당시 Anthropic은 느리고 오류가 많다고 스스로 평가했다 [\[16\]](#ref16){:.cite} |
| **Claude in Chrome → Cowork** | 2026 | Chrome 사이드 패널이 Cowork 세션으로 확장 | 브라우저 작업(클릭·입력·폼)을 기존 로그인으로 수행. 다른 Chromium 브라우저·모바일은 미지원 [\[17\]](#ref17){:.cite} |
| **Claude Cowork 모바일** | 2026-07-07 | iOS·Android·웹 베타 | 폰에서 데스크톱 작업을 **감독·지시**하는 용도. 폰 자체를 조작하는 것이 아님 [\[18\]](#ref18){:.cite} |
| **OpenAI Operator** | 2025-01 소개 | **ChatGPT agent에 통합**(2025-07-17), 독립 사이트는 "수 주 내" 종료 예고 | 종료일 8월 31일은 2차 출처뿐이라 미확인 [\[19\]](#ref19){:.cite}[\[20\]](#ref20){:.cite} |
| **Google Project Mariner** | 2024-12 발표(요청 메모) | **2026-05-04 서비스 종료**, 기술은 Gemini Agent·API로 이관 | 공식 공지는 랜딩 페이지 문구이고 상세는 보도 기반 [\[21\]](#ref21){:.cite}[\[22\]](#ref22){:.cite} |

한 가지 중요한 점은 빅랩의 에이전트가 **웹 브라우저와 데스크톱**에서 먼저 제품화됐고, 폰 화면 조작은 Google의 OS 내장 기능(Call for Me)과 제조사 쪽이 앞서 있다는 사실이다. Anthropic의 모바일 앱은 에이전트의 조종석 역할이다.

### 4.6 모바일 QA 테스팅 상용 에이전트

| 서비스 | 접근 방식 | 확인된 내용 |
| :--- | :--- | :--- |
| **QA.tech AI Mobile Testing** | 자율 테스트 에이전트 | Product Hunt에 "AI Mobile Testing" 페이지가 있고 공동창업자가 고객 요구로 만들었다고 소개. 요청 메모의 2026-12-04 런칭일은 확인하지 못했다 [\[34\]](#ref34){:.cite} |
| **MobileBoost (GPT Driver)** | 네이티브 iOS·Android E2E 테스트의 생성·유지·실행 자동화 | 벤더 비교 글은 "깊고 좁게" 네이티브에 집중한다고 묘사. Duolingo 수동 회귀 70% 절감 사례는 검증 불가 [\[36\]](#ref36){:.cite} |
| **Drizz** | 비전 AI가 화면을 보고 영어로 쓴 테스트를 실기기에서 실행 | 2025-07 시드 270만 달러로 출범. 요청 메모의 "XCUITest/Espresso 생성"은 확인하지 못했다 [\[35\]](#ref35){:.cite} |
| **Testsigma (Atto)** | 모바일 UI 변경에 적응하는 에이전트 | 유지보수 90% 절감은 **벤더 마케팅 수치** [\[37\]](#ref37){:.cite} |
| **KaneAI (LambdaTest)** | 자연어로 테스트를 계획·작성·실행·유지, Kane CLI | 10,000+ 실기기 커버리지는 마케팅 주장 [\[36\]](#ref36){:.cite} |

요청 메모에 있던 Minitap은 4.3의 mobile-use를 만든 회사이므로 별도 항목으로 세지 않았다. 독립적인 벤치마크나 head-to-head 비교는 이번 조사에서 발견되지 않았다.

### 4.7 웹 브라우저 에이전트 — Playwright 생태계의 아날로그

모바일 지형을 읽는 기준점으로 웹을 짚어 둔다. 정정이 하나 있다. browser-use는 Playwright 위에서 동작한다고 알려졌지만, 현재 README는 모델이 영속 REPL에서 Python을 쓰고 **원시 Chrome DevTools Protocol(CDP)**로 Chrome을 제어한다고 설명한다. [\[38\]](#ref38){:.cite}

| 프로젝트 | 라이선스 | 스타 수 | 위치 |
| :--- | :--- | :--- | :--- |
| **browser-use** | MIT | 약 123k | CDP 기반 웹 에이전트, 클라우드는 브라우저 시간당 $0.06 [\[38\]](#ref38){:.cite} |
| **Stagehand** (Browserbase) | MIT | 약 26.3k | `act`·`observe`·`extract` 프리미티브, Playwright식 API [\[39\]](#ref39){:.cite} |
| **Skyvern** | AGPL-3.0 | 약 23.6k | 비전 LLM 우선, "Playwright 확장"을 표방, 워크플로 체이닝 [\[40\]](#ref40){:.cite} |
| **Browserbase** | 클라우드 서비스 | — | Stagehand 제작사. 클라우드 계층의 세부는 이번에 별도 확인하지 않음 |

Playwright 자체는 에이전트가 아니라 저수준 레이어이며, 웹에서는 이 위(또는 CDP)에 에이전트가 올라간다. 모바일의 대응 구조가 5절의 주제다.

### 4.8 학술 원류

| 계보 | 핵심 | 근거 |
| :--- | :--- | :--- |
| **Mobile-Agent v1** | 스크린샷 기반 단일 에이전트, ICLR 2024 워크숍, arXiv 2401.16158 | [\[41\]](#ref41){:.cite} |
| **Mobile-Agent-v2** | 계획·결정·반영 3 에이전트, 단일 에이전트 대비 태스크 완료 30% 이상 향상을 초록에서 주장, NeurIPS 2024 | [\[42\]](#ref42){:.cite} |
| **Mobile-Agent-v3 / GUI-Owl** | 2025-08-20 공개, 멀티플랫폼 멀티 에이전트(계획·진행 관리·반영·메모리). GUI-Owl-1.5는 2026-02-14, Qwen3-VL 기반 2B~235B | [\[41\]](#ref41){:.cite} |
| **AppAgent** | 탭·스와이프만의 단순 행동 공간, 자율 탐색과 사람 시연으로 요소 문서를 생성해 배포 단계에서 활용, CHI 2025, 후속작 AppAgentX(2025-03-05) | [\[43\]](#ref43){:.cite} |

AppAgent 저장소 페이지는 XML 파싱이 아니라 요소에 숫자 태그를 붙인 화면을 보여 주는 방식으로 서술한다. "AppAgent v2" 논문은 이번에 직접 확인하지 못했다.

---

## 5. Playwright류 심층: mobile-next 계열과 관찰 방식 비교 {#sec5}

### 5.1 같은 팀이 만든 두 층

Mobilewright의 MCP 서버는 Mobile MCP를 기반으로 한다고 README가 밝힌다. [\[2\]](#ref2){:.cite} 즉 mobile-next 팀은 "에이전트가 쓰는 저수준 도구 층(mobile-mcp)"과 "사람이 코드로 쓰는 테스트 층(Mobilewright)"을 같은 접근성 트리 관찰 위에서 운영한다.

```mermaid
flowchart TB
  subgraph UP["사용 층"]
    H["개발자: TypeScript 테스트<br/>screen.getByRole('button').tap()"]
    AG["코딩 에이전트<br/>Claude Code · Codex · Gemini CLI · Cursor 등"]
  end
  subgraph MW["Mobilewright"]
    L["로케이터 + auto-wait/retry"]
    CLI["CLI: 접근성 스냅샷 + 요소 ref<br/>동작 후 대응 코드 출력"]
    MCPs["MCP 서버 (Mobile MCP 기반)"]
  end
  subgraph MM["mobile-mcp"]
    TL["도구: list elements · tap · swipe · type<br/>launch app · screenshot · logs"]
  end
  subgraph DEV["디바이스"]
    D1["iOS 시뮬레이터 / 실기기(USB)"]
    D2["Android 에뮬레이터 / 실기기(adb)"]
  end
  H --> L
  AG --> CLI
  AG --> MCPs
  L --> TL
  CLI --> TL
  MCPs --> TL
  TL --> D1
  TL --> D2
```

README가 제시하는 에이전트 워크플로는 이렇다. CLI가 접근성 스냅샷을 요소 참조와 함께 반환하고, 에이전트가 동작을 수행하면 대응하는 Mobilewright 코드를 출력한다. 거기에 `mobilewright-write-tests` 스킬이 앱 흐름을 테스트로 변환한다. [\[2\]](#ref2){:.cite} 요컨대 **에이전트가 탐색하며 만든 흐름을 결정적 테스트 코드로 굳히는** 경로다. 이는 "LLM이 매번 판단하는 에이전트"와 "고정된 스크립트"의 중간 지점이다.

### 5.2 관찰 방식 세 가지 비교

모바일 에이전트의 성격은 화면을 어떻게 읽느냐로 갈린다.

| 방식 | 대표 | 장점 | 약점 |
| :--- | :--- | :--- | :--- |
| **접근성 트리 우선** | mobile-mcp, Mobilewright, Maestro, droidrun의 UI 트리 | 토큰 효율, 결정적 요소 지정, 비전 모델 불필요 | 접근성 정보가 부실한 앱·게임·커스텀 뷰에서 요소 누락 |
| **스크린샷 + VLM 좌표** | Open-AutoGLM, Mobile-Agent v1, AppAgent | 어떤 앱이든 화면만 있으면 동작 | 해상도·모델 의존, 비용과 지연, 좌표 오류 |
| **하이브리드** | droidrun(UI 트리+스크린샷+비전 모드), mobile-mcp(트리 우선, 스크린샷 대체) | 앞의 둘의 약점을 상호 보완 | 구현 복잡도 |

```mermaid
flowchart LR
  S["화면 상태"] --> Q{"접근성 트리에<br/>요소가 충분한가?"}
  Q -- "예" --> T["트리 기반 조작<br/>(로케이터, 요소 ref)"]
  Q -- "아니오" --> V["스크린샷 + VLM<br/>좌표 탭"]
  T --> R["결과 관찰"]
  V --> R
  R --> N["다음 스텝 / 종료"]
```

droidrun은 Android에서 접근성 서비스를 쓰는 Portal 앱으로 UI 트리를 얻고, 비전 모드·스크린샷 전용 모드·매니저-실행자 추론 모드를 선택하게 한다. [\[9\]](#ref9){:.cite} Open-AutoGLM은 반대로 스크린샷을 VLM이 해석해 좌표를 내고 ADB가 실행하는 순수 비전 루프다. [\[10\]](#ref10){:.cite}

### 5.3 Playwright와의 대응표

| 웹 | 모바일 대응 | 비고 |
| :--- | :--- | :--- |
| Playwright(저수준 + 테스트 러너) | Mobilewright, 레거시는 Appium | Mobilewright는 초기 단계(스타 약 535, 릴리스 없음) |
| Playwright MCP류 | mobile-mcp, Maestro MCP | 접근성 스냅샷을 에이전트에 제공 |
| browser-use, Stagehand | minitap mobile-use, droidrun | 자연어 → 다단계 실행 |
| Browserbase(클라우드 브라우저) | Mobilerun Cloud, Maestro Cloud, mobile-mcp의 클라우드 디바이스 도구 | 디바이스 팜 계층 |
| WebArena 계열 벤치마크 | AndroidWorld, MobileWorld | 6절 |

---

## 6. 벤치마크로 보는 성숙도 {#sec6}

```mermaid
flowchart LR
  AW["AndroidWorld (2024-05)<br/>116 태스크 · 20 앱<br/>90%+ 포화"] --> MW["MobileWorld (2025-12)<br/>201 태스크 · 20 앱<br/>다중 앱 62.2%"]
  AW --> AD["AndroidDaily (2026-05)<br/>350 태스크 · 94 앱<br/>실제 폐쇄형 앱"]
  AW --> OL["MobileBench-OL (2026-01)<br/>1,080 태스크 · 중국 앱 80개"]
  AW --> A3["A3 (2025-01)<br/>100 태스크 · 온라인 앱 20개"]
  AW --> MB["MobiBench (2025-12)<br/>오프라인 · 모듈 분해"]
```

| 벤치마크 | 성격 | 규모 | 보고된 수준 | 근거 |
| :--- | :--- | :--- | :--- | :--- |
| **AndroidWorld** | 에뮬레이터 속 프로그래밍 평가 | 116 태스크, 앱 20개. 최초 논문의 최고 베이스라인 30.6% | 최근 에이전트가 90% 초과(MobileWorld 논문 서술) | [\[44\]](#ref44){:.cite} |
| **MobileWorld** | 장기·다중 앱, 에이전트-사용자 상호작용, MCP 결합 | 201 태스크, 20 앱, 평균 27.8 스텝(AndroidWorld 14.3), 다중 앱 62.2% | 최고 에이전트 프레임워크 51.7%, 최고 end-to-end 모델 20.9% | [\[45\]](#ref45){:.cite} |
| **MobiBench** | 오프라인, 다중 경로 허용, 모듈 단위 평가 | — | 사람 평가와 94.72% 일치 | [\[46\]](#ref46){:.cite} |
| **AndroidDaily** | 실제 폐쇄형 앱의 검증 가능한 일상 태스크 | 350 태스크, 94 앱 | 최고 모델 62.0%, 평가기 GRADE의 사람 일치율 87.37%. 언어는 초록에 명시되지 않음 | [\[47\]](#ref47){:.cite} |
| **MobileBench-OL** | 중국어 온라인, 노이즈 강건성 포함 | 1,080 태스크, 앱 80개, 5개 하위셋 | 에이전트 12종 평가, "개선 여지 상당" | [\[48\]](#ref48){:.cite} |
| **A3** | 실제 온라인 앱, essential-state 절차 평가 | 100 태스크, 앱 20개 | MLLM을 보상 모델로 사용 | [\[49\]](#ref49){:.cite} |

해석은 단순하다. 정적이고 제어된 에뮬레이터 환경(AndroidWorld)은 정복에 가까워졌지만, **실제 앱·다중 앱·장기 과제**로 옮기면 성공률이 절반 안팎으로 떨어진다. 그래서 4.3의 "AndroidWorld 100%" 같은 자체 주장은 "에뮬레이터 벤치마크에서의 상한"으로 읽어야 하며, 실제 서비스 앱에서의 신뢰도를 보증하지 않는다. 구버전(AndroidArena, MobileAgentBench, AndroidLab, LlamaTouch)은 이번에 검증하지 않았다.

---

## 7. 무엇을 고를 것인가 {#sec7}

```mermaid
flowchart TD
  S["무엇이 필요한가?"] --> U{"누가 쓰나?"}
  U -- "일반 소비자" --> C1{"전화가 필요한가?"}
  C1 -- "예" --> P1["Pickle · Pally · Callio<br/>Gemini Call for Me(Pixel 11, 미국)"]
  C1 -- "아니오(앱 조작)" --> P2["Honor·vivo·Zhipu 등 중국 OEM<br/>(해당 기기·지역 한정)"]
  U -- "개발자" --> D1{"결정적 재현이 중요한가?"}
  D1 -- "예(CI·회귀)" --> P3["Mobilewright · Maestro · Appium"]
  D1 -- "아니오(탐색·자율)" --> D2{"코딩 에이전트에 붙일 건가?"}
  D2 -- "예" --> P4["mobile-mcp · Maestro MCP"]
  D2 -- "아니오(자체 에이전트)" --> P5["minitap mobile-use · droidrun<br/>MobileUse · Open-AutoGLM"]
  U -- "QA 조직" --> P6["QA.tech · MobileBoost · Drizz<br/>Testsigma · KaneAI + 기존 Appium/Maestro"]
  U -- "연구자" --> P7["Mobile-Agent · AppAgent<br/>+ MobileWorld · AndroidDaily"]
```

| 상황 | 추천 출발점 | 이유 |
| :--- | :--- | :--- |
| 기존 Appium 스위트가 있고 AI를 보조로 쓰고 싶다 | Appium 유지 + MCP/AI 계층 시험 | 생태계 최대. 교체 비용이 가장 낮음 |
| 새 프로젝트에서 Playwright 경험을 재활용하고 싶다 | Mobilewright | 로케이터·auto-wait 모델이 동일. 단 초기 단계라 안정성 검증 필요 |
| 코딩 에이전트가 앱을 직접 눌러 보며 개발·디버깅하게 하고 싶다 | mobile-mcp | 접근성 트리 기반, 주요 에이전트 클라이언트와 연동 |
| 자연어 목표를 던지고 앱 안에서 알아서 풀게 하고 싶다 | mobile-use, droidrun, MobileUse | Android 중심. 성능 수치는 자체 보고 |
| 중국 앱 자동화 연구 | Open-AutoGLM | 중국 앱 50개 이상과 전용 9B 모델 |
| iOS 실기기에서 완전 자율 에이전트 | 현재 선택지가 제한적 | 확인된 도구들이 시뮬레이터 또는 USB·Portal 경로에 의존 |

---

## 8. 한계와 검증 노트 {#sec8}

요청 메모의 주장 중 이번 조사에서 **수정하거나 보류한 것**을 모았다.

| 항목 | 요청 메모 | 확인 결과 |
| :--- | :--- | :--- |
| browser-use | Playwright 위, 스타 108~121k | 현재 README는 원시 CDP 기반으로 서술, 스타 약 123k |
| Honor YOYO 발표일 | 2024-10-24 | 9to5Google 기사 기준 2024-10-23 |
| AutoGLM 최초 발표일 | 2024-10-25 | 직접 확인 실패. 오픈소스화는 2025-12-08~09 |
| AutoGLM 접근성 서비스 방식 | 서드파티·접근성 서비스 | 오픈소스는 ADB 제어로 확인. 상용 앱 방식은 미확인 |
| Operator 종료일 | 2025-08-31 | OpenAI는 "수 주 내"만 명시, 7월 17일 통합 공지. 8월 31일은 2차 출처 |
| Project Mariner 종료 | 2026-05 | 2026-05-04로 보도, 공식은 랜딩 페이지 문구 |
| QA.tech 런칭일 | 2026-12-04 | Product Hunt 페이지는 확인, 날짜는 미확인 |
| Drizz | 네이티브 XCUITest/Espresso 생성 | 비전 AI·영어 테스트 작성만 확인 |
| Assindo 가격 | 월 $9.99 | 유료 가격 미확인, 무료 플랜은 수신 월 5분 |
| Pickle 가격 | 월 약 $8.99 | $20~$200 요금제 리뷰와 상충 |
| MobileUse 점수 | 75%(2025.9) | 2025-09-10 공지로 확인, 자체 보고 |
| Mobile-Agent v2 | +30% | 초록의 주장으로 확인(논문 자체 비교) |
| Mobile-Agent v3 | GUI-Owl 모델 | 2025-08-20, arXiv 2508.15144 |
| AppAgent XML | XML 좌표 추출 | 저장소 페이지에서는 확인 안 됨 |
| app-use | 경량 프레임워크 | PyPI 페이지 로드 실패로 미확인 |
| ClawCall | 미국 번호 전화 | 존재 확인, 커버리지·가격은 출처 간 상충 |
| AndroidDaily | 영/중 | 초록에 언어 명시 없음 |

세 가지 구조적 한계도 있다.

1. **자체 보고 수치.** 4.3의 AndroidWorld 점수(75%, 91.4%, 100%)는 각 프로젝트가 직접 밝힌 값이며 같은 조건으로 비교된 것이 아니다.
2. **빠른 변동.** 스타 수, 가격, 베타 조건은 2026-12-09 기준이며 몇 주 안에 바뀔 수 있다. Mobilewright처럼 릴리스 탭이 비어 있는 프로젝트는 특히 그렇다.
3. **안전성.** 에이전트가 실제 앱(결제, 메시지)을 조작하므로 권한 범위와 확인 단계가 중요하다. Open-AutoGLM은 민감 작업 확인과 로그인·CAPTCHA 시 사용자 인계 단계를 두며 연구·학습 목적임을 명시한다. [\[10\]](#ref10){:.cite}

---

## 9. 참고문헌 {#sec9}

> 본문의 `[N]`을 누르면 해당 항목으로 이동한다. 모든 페이지는 2026-12-09에 열람했다. 설명이 "2차"인 항목은 공식 소스가 아닌 보도·디렉터리·벤더 블로그다.

**Playwright류 프레임워크**

<span id="ref1"></span>**[1]** Playwright — class Android (실험적 Android 지원) · [https://playwright.dev/docs/api/class-android](https://playwright.dev/docs/api/class-android)

<span id="ref2"></span>**[2]** mobile-next/mobilewright — GitHub · [https://github.com/mobile-next/mobilewright](https://github.com/mobile-next/mobilewright)

<span id="ref3"></span>**[3]** mobile-next/mobile-mcp — GitHub · [https://github.com/mobile-next/mobile-mcp](https://github.com/mobile-next/mobile-mcp)

<span id="ref4"></span>**[4]** mobile-dev-inc/Maestro — GitHub · [https://github.com/mobile-dev-inc/Maestro](https://github.com/mobile-dev-inc/Maestro)

<span id="ref5"></span>**[5]** appium/appium — GitHub · [https://github.com/appium/appium](https://github.com/appium/appium)

**오픈소스 LLM 폰 에이전트**

<span id="ref6"></span>**[6]** minitap-ai/mobile-use — GitHub · [https://github.com/minitap-ai/mobile-use](https://github.com/minitap-ai/mobile-use)

<span id="ref7"></span>**[7]** MadeAgents/mobile-use — GitHub · [https://github.com/MadeAgents/mobile-use](https://github.com/MadeAgents/mobile-use)

<span id="ref8"></span>**[8]** MobileUse: A Hierarchical Reflection-Driven GUI Agent for Autonomous Mobile Operation — arXiv:2507.16853 (저장소 README에서 인용) · [https://arxiv.org/abs/2507.16853](https://arxiv.org/abs/2507.16853)

<span id="ref9"></span>**[9]** droidrun/droidrun (mobilerun) — GitHub · [https://github.com/droidrun/droidrun](https://github.com/droidrun/droidrun)

<span id="ref10"></span>**[10]** zai-org/Open-AutoGLM — GitHub · [https://github.com/zai-org/Open-AutoGLM](https://github.com/zai-org/Open-AutoGLM)

**OEM 폰 에이전트**

<span id="ref11"></span>**[11]** Zhipu AI open-sources AutoGLM, an AI agent model capable of full phone operation — TechNode (2025-12-09, 2차) · [https://technode.com/2025/12/09/zhipu-ai-open-sources-autoglm-an-ai-agent-model-capable-of-full-phone-operation/](https://technode.com/2025/12/09/zhipu-ai-open-sources-autoglm-an-ai-agent-model-capable-of-full-phone-operation/)

<span id="ref12"></span>**[12]** China's Z.ai open-sources AI agent tool for phones after ByteDance privacy backlash — SCMP (검색 결과 노출분만 확인, 2차) · [https://www.scmp.com/tech/tech-trends/article/3335746/chinas-zai-open-sources-ai-agent-tool-phones-after-bytedance-privacy-backlash](https://www.scmp.com/tech/tech-trends/article/3335746/chinas-zai-open-sources-ai-agent-tool-phones-after-bytedance-privacy-backlash)

<span id="ref13"></span>**[13]** Honor announces MagicOS 9 — 9to5Google (2024-10-23) · [https://9to5google.com/2024/10/23/honor-announces-magicos-9/](https://9to5google.com/2024/10/23/honor-announces-magicos-9/)

<span id="ref14"></span>**[14]** vivo Releases A New AI Strategy, "PhoneGPT" Debuts — Pandaily (2차) · [https://pandaily.com/?p=166909](https://pandaily.com/?p=166909)

<span id="ref15"></span>**[15]** Vivo's OriginOS 7 Brings Android 17 and an AI Agent to 40 Phones — TalkAndroid (2026, 2차) · [https://www.talkandroid.com/532713-vivo-originos-7-android-17-rollout/](https://www.talkandroid.com/532713-vivo-originos-7-android-17-rollout/)

**빅랩**

<span id="ref16"></span>**[16]** Introducing computer use, a new Claude 3.5 Sonnet, and Claude 3.5 Haiku — Anthropic (2024-10-22) · [https://www.anthropic.com/news/3-5-models-and-computer-use](https://www.anthropic.com/news/3-5-models-and-computer-use)

<span id="ref17"></span>**[17]** The Claude in Chrome side panel is now Claude Cowork — Anthropic · [https://claude.com/blog/cowork-chrome-side-panel](https://claude.com/blog/cowork-chrome-side-panel)

<span id="ref18"></span>**[18]** Claude Cowork is coming to mobile and web — Anthropic (2026-07) · [https://claude.com/blog/cowork-web-mobile](https://claude.com/blog/cowork-web-mobile)

<span id="ref19"></span>**[19]** Introducing Operator — OpenAI (2025-01) · [https://openai.com/index/introducing-operator/](https://openai.com/index/introducing-operator/)

<span id="ref20"></span>**[20]** Introducing ChatGPT agent — OpenAI (2025-07) · [https://openai.com/index/introducing-chatgpt-agent/](https://openai.com/index/introducing-chatgpt-agent/)

<span id="ref21"></span>**[21]** Google shuts down Project Mariner — Android Authority (2026-05, 2차) · [https://androidauthority.com/google-project-mariner-shutdown-3664323/](https://androidauthority.com/google-project-mariner-shutdown-3664323/)

<span id="ref22"></span>**[22]** Project Mariner is dead, but Google's browser-controlling AI plans are not — TechSpot (2026-05, 2차) · [https://www.techspot.com/news/112334-project-mariner-dead-but-google-browser-controlling-ai-plans-are-not.html](https://www.techspot.com/news/112334-project-mariner-dead-but-google-browser-controlling-ai-plans-are-not.html)

**소비자 전화 대행 앱**

<span id="ref23"></span>**[23]** Google tests letting Gemini make phone calls, initially for US Pixel owners — TechCrunch (2026-09-24) · [https://techcrunch.com/2026/09/24/google-tests-letting-gemini-make-phone-calls-initially-for-us-pixel-owners/](https://techcrunch.com/2026/09/24/google-tests-letting-gemini-make-phone-calls-initially-for-us-pixel-owners/)

<span id="ref24"></span>**[24]** Pixel 11 Gemini "Call for Me" — Android Authority (2026-09) · [https://www.androidauthority.com/google-pixel-11-gemini-call-for-me-3714744/](https://www.androidauthority.com/google-pixel-11-gemini-call-for-me-3714744/)

<span id="ref25"></span>**[25]** Gemini Apps Help — Call for Me — Google 고객센터 · [https://support.google.com/gemini/answer/18336420](https://support.google.com/gemini/answer/18336420)

<span id="ref26"></span>**[26]** Pickle's personal AI app connects users through agent-to-agent chat — RuntimeWire (2차) · [https://runtimewire.com/article/pickle-personal-ai-agent-social-app](https://runtimewire.com/article/pickle-personal-ai-agent-social-app)

<span id="ref27"></span>**[27]** Pickle AI review — Carly 블로그 (벤더, 2026-11-12 확인 주장) · [https://www.usecarly.com/blog/pickle-ai/](https://www.usecarly.com/blog/pickle-ai/)

<span id="ref28"></span>**[28]** Callio — There's An AI For That 디렉터리 (2차) · [https://theresanaiforthat.com/ai/callio/](https://theresanaiforthat.com/ai/callio/)

<span id="ref29"></span>**[29]** Pally — Complete AI Training 디렉터리 (2차) · [https://completeaitraining.com/ai-tools/pally/](https://completeaitraining.com/ai-tools/pally/)

<span id="ref30"></span>**[30]** Instinct adds AI concierge calling and friend-coordination features — Digg (2차) · [https://digg.com/tech/5x64aqdj](https://digg.com/tech/5x64aqdj)

<span id="ref31"></span>**[31]** Assindo — Apple App Store · [https://apps.apple.com/app/id6737142183](https://apps.apple.com/app/id6737142183)

<span id="ref32"></span>**[32]** ClawCall — Toolradar (2차) · [https://toolradar.com/tools/clawcall](https://toolradar.com/tools/clawcall)

<span id="ref33"></span>**[33]** Best AI assistants for phone calls — Carly 블로그 (벤더) · [https://www.usecarly.com/blog/best-ai-assistants-for-phone-calls/](https://www.usecarly.com/blog/best-ai-assistants-for-phone-calls/)

**QA 테스팅**

<span id="ref34"></span>**[34]** AI Mobile Testing by QA.tech — Product Hunt · [https://www.producthunt.com/posts/ai-mobile-testing-by-qa-tech](https://www.producthunt.com/posts/ai-mobile-testing-by-qa-tech)

<span id="ref35"></span>**[35]** Drizz launches with $2.7M for vision-based testing of mobile apps — SiliconANGLE (2025-07-28) · [https://siliconangle.com/2025/07/28/drizz-launches-2-7m-provide-vision-based-testing-ai-mobile-apps/](https://siliconangle.com/2025/07/28/drizz-launches-2-7m-provide-vision-based-testing-ai-mobile-apps/)

<span id="ref36"></span>**[36]** MobileBoost GPT Driver alternative — TestMu AI(LambdaTest) 비교 페이지 (경쟁사 작성, 벤더) · [https://www.testmuai.com/mobileboost-gpt-driver-alternative/](https://www.testmuai.com/mobileboost-gpt-driver-alternative/)

<span id="ref37"></span>**[37]** Testsigma Agentic Test Automation Tool (벤더) · [https://testsigma.com/mobile-testing/automated-mobile-app-testing-tool](https://testsigma.com/mobile-testing/automated-mobile-app-testing-tool)

**웹 에이전트 비교군**

<span id="ref38"></span>**[38]** browser-use/browser-use — GitHub · [https://github.com/browser-use/browser-use](https://github.com/browser-use/browser-use)

<span id="ref39"></span>**[39]** browserbase/stagehand — GitHub · [https://github.com/browserbase/stagehand](https://github.com/browserbase/stagehand)

<span id="ref40"></span>**[40]** Skyvern-AI/skyvern — GitHub · [https://github.com/Skyvern-AI/skyvern](https://github.com/Skyvern-AI/skyvern)

**학술 원류와 벤치마크**

<span id="ref41"></span>**[41]** X-PLUG/MobileAgent — GitHub · [https://github.com/X-PLUG/MobileAgent](https://github.com/X-PLUG/MobileAgent)

<span id="ref42"></span>**[42]** Mobile-Agent-v2: Mobile Device Operation Assistant with Effective Navigation via Multi-Agent Collaboration — arXiv:2406.01014 · [https://arxiv.org/abs/2406.01014](https://arxiv.org/abs/2406.01014)

<span id="ref43"></span>**[43]** TencentQQGYLab/AppAgent — GitHub (arXiv:2312.13771) · [https://github.com/TencentQQGYLab/AppAgent](https://github.com/TencentQQGYLab/AppAgent)

<span id="ref44"></span>**[44]** AndroidWorld: A Dynamic Benchmarking Environment for Autonomous Agents — arXiv:2405.14573 · [https://arxiv.org/abs/2405.14573](https://arxiv.org/abs/2405.14573)

<span id="ref45"></span>**[45]** MobileWorld: Benchmarking Autonomous Mobile Agents in Agent-User Interactive and MCP-Augmented Environments — arXiv:2512.19432 · [https://arxiv.org/abs/2512.19432](https://arxiv.org/abs/2512.19432)

<span id="ref46"></span>**[46]** MobiBench: Multi-Branch, Modular Benchmark for Mobile GUI Agents — arXiv:2512.12634 · [https://arxiv.org/abs/2512.12634](https://arxiv.org/abs/2512.12634)

<span id="ref47"></span>**[47]** AndroidDaily: A Verifiable Benchmark for Mobile GUI Agents on Real-World Closed-Source Applications — arXiv:2605.27761 · [https://arxiv.org/abs/2605.27761](https://arxiv.org/abs/2605.27761)

<span id="ref48"></span>**[48]** MobileBench-OL: A Comprehensive Chinese Benchmark for Evaluating Mobile GUI Agents in Real-World Environment — arXiv:2601.20335 · [https://arxiv.org/abs/2601.20335](https://arxiv.org/abs/2601.20335)

<span id="ref49"></span>**[49]** A3: Android Agent Arena for Mobile GUI Agents with Essential-State Procedural Evaluation — arXiv:2501.01149 · [https://arxiv.org/abs/2501.01149](https://arxiv.org/abs/2501.01149)

---

## 10. 학습 퀴즈 {#sec10}

**Q1.** "폰을 조작하는 AI"라는 말에 섞여 있는 세 종류의 제품은 무엇이며, Pickle·Pally는 어디에 속하는가?

<details markdown="1"><summary>정답</summary>

**전화 통화 대행, 화면 UI 조작 에이전트(GUI agent), 테스트 자동화다. Pickle·Pally는 전화 통화 대행에 속한다.** 이들은 업체에 음성으로 전화를 걸어 예약·문의를 처리하며 폰의 화면을 탭하지 않는다. Playwright에 대응하는 것은 화면 조작과 테스트 자동화 쪽이다(2절).
</details>

**Q2.** (OX) Playwright는 Android 네이티브 앱을 공식적으로 안정 지원한다.

<details markdown="1"><summary>정답</summary>

**X.** 공식 문서의 Android 지원은 실험적이며 Chrome for Android와 WebView에 한정된다. 네이티브 앱 자동화는 Appium, Maestro, Mobilewright 같은 도구의 영역이다(4.2절).
</details>

**Q3.** Mobilewright와 mobile-mcp는 어떤 관계이며, 둘이 공유하는 관찰 방식은?

<details markdown="1"><summary>정답</summary>

**Mobilewright의 MCP 서버가 Mobile MCP를 기반으로 하며, 둘 다 접근성 트리를 중심으로 화면을 읽는다.** mobile-mcp는 에이전트가 쓰는 도구 층, Mobilewright는 로케이터와 auto-wait을 갖춘 사람용 테스트 층이다. 에이전트가 탐색한 흐름을 테스트 코드로 굳히는 경로도 제공한다(5.1절).
</details>

**Q4.** 접근성 트리 방식과 스크린샷+VLM 방식 중, 접근성 정보가 부실한 게임 앱에 더 적합한 것은 무엇이고 그 대가는?

<details markdown="1"><summary>정답</summary>

**스크린샷+VLM 좌표 방식이다.** 화면만 있으면 동작하지만 모델 의존성, 비용·지연, 좌표 오류가 따른다. 실무에서는 트리를 우선하고 부족할 때 스크린샷으로 넘어가는 하이브리드가 흔하다(5.2절).
</details>

**Q5.** minitap mobile-use가 AndroidWorld 100%를 달성했다고 주장한다. 이 숫자를 어떻게 읽어야 하는가?

<details markdown="1"><summary>정답</summary>

**프로젝트의 자체 보고이며 에뮬레이터 벤치마크에서의 수치로 읽어야 한다.** AndroidWorld는 90% 이상이 나올 정도로 포화됐고, 더 어려운 MobileWorld에서는 최고 프레임워크가 51.7%, AndroidDaily에서는 최고 모델이 62.0%였다. 실제 앱 신뢰도는 별도로 검증해야 한다(4.3, 6절).
</details>

**Q6.** Project Mariner와 OpenAI Operator의 공통된 말로(末路)는?

<details markdown="1"><summary>정답</summary>

**독립 제품이 종료되고 상위 에이전트 제품에 통합됐다.** Operator는 2025-07-17 ChatGPT agent로 통합되었고, Mariner는 2026-05-04 종료되어 기술이 Gemini Agent로 이관됐다. 다만 Operator의 8월 31일 종료일은 2차 출처뿐이다(4.5절).
</details>

**Q7.** Android 위주의 오픈소스 에이전트가 많은 이유를 이번 조사 자료로 설명하라.

<details markdown="1"><summary>정답</summary>

**ADB와 접근성 서비스라는 서드파티가 쓸 수 있는 통로가 있기 때문이다.** Open-AutoGLM은 ADB, droidrun은 접근성 서비스 Portal 앱을 쓴다. 반면 minitap mobile-use는 iOS 실기기를 지원하지 않고 Maestro도 iOS 실기기를 아직 지원하지 않는다고 밝힌다(1.2절).
</details>

**Q8.** 기존 Appium 스위트가 있는 팀이 AI를 도입하려 한다. 어떤 순서로 접근하는 것이 합리적인가?

<details markdown="1"><summary>정답</summary>

**Appium을 유지한 채 MCP·AI 계층을 보조로 시험하고, Playwright 스타일을 원하면 Mobilewright를 새 프로젝트에서 먼저 써 본다.** Appium은 생태계가 가장 크고 교체 비용이 높으며, Mobilewright는 스타 약 535에 릴리스 탭이 비어 있는 초기 프로젝트다. 점진적으로 병행하며 안정성을 검증하는 편이 안전하다(7절).
</details>

---

> 📚 **기준일**: 스타 수, 가격, 베타 조건은 2026-12-09 기준이며 자주 바뀐다. 확인되지 않은 항목은 8절의 표에 따로 표시했다.
