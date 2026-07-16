# Part 5 리서치 노트 — 실전 적용 가이드

> 리서치 시점: 2026년 7월. 이 파트는 다른 파트보다 도구·가격 정보의 변동성이 훨씬 크므로, 책에는 "2026년 중반 기준"이라는 단서를 명시하고 정확한 가격은 독자가 직접 벤더 사이트에서 확인하도록 안내하는 서술 원칙을 적용한다.

## 1. 무료/유료 기술적 SEO 진단 도구

### 구글 서치 콘솔 (Google Search Console, 완전 무료, 구글 공식 도구)
- 완전 무료, 유료 등급 없음. 핵심 기능: 색인 생성 보고서(URL을 정상/경고 있는 정상/오류/제외로 분류), URL 검사 도구(개별 페이지 색인 진단 + 재크롤링 요청), Core Web Vitals 보고서(CrUX 실사용자 데이터 기반, LCP/INP/CLS를 좋음/개선 필요/나쁨으로 분류), 사이트맵 제출, 수동 조치·보안 문제 알림.
- **2026년 신기능**: "생성형 AI 검색 성과" 보고서가 순차 출시 중 — AI Overviews·AI Mode·Discover 내 AI Overviews로부터의 노출수를 기존 검색 실적과 별도로 보여줌. 구글 공식 발표: [Search Central Blog(2026.6.3)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports). 독립 매체 확인: [ppc.land](https://ppc.land/google-finally-gives-search-console-its-own-generative-ai-visibility-reports/), [CMSWire](https://www.cmswire.com/digital-experience/google-adds-ai-visibility-reports-to-search-console/). 일부 사이트부터 순차 적용 중이라 아직 모든 사이트에서 보이지는 않음.
- 참고: [Search Engine Land — 서치 콘솔 가이드](https://searchengineland.com/google-search-console-seo-guide-443942)(독립 매체)

### Screaming Frog SEO Spider
- 무료 버전: URL 500개까지 크롤링, 기간 제한 없음(체험판 아님).
- 유료 라이선스: **사용자당 연 199파운드**(2026년 기준). 무제한 URL 크롤링, 자바스크립트 렌더링, API 연동(GSC·GA·PSI 등) 지원.
- 출처: [Screaming Frog 공식 가격 페이지](https://www.screamingfrog.co.uk/seo-spider/pricing/), [TrustRadius](https://www.trustradius.com/products/screaming-frog-seo-spider/pricing)(독립 집계)

### Ahrefs
- 2026년 요금제(벤더 발표, 변동 가능): Starter 월 $29, Lite 월 $129, Standard 월 $249, Advanced 월 $449, Enterprise 월 $1,499. 연간 결제 시 약 2개월 무료(~16.7% 할인).
- 추가 기능: Content Kit 월 $99, Report Builder 월 $99, Project Boost Pro 프로젝트당 월 $20.
- 출처: [Ahrefs 공식 가격](https://ahrefs.com/pricing), [Ahrefs 블로그(2026)](https://ahrefs.com/blog/ahrefs-pricing/)(벤더), [G2](https://www.g2.com/products/ahrefs/pricing)(독립)
- 참고: Starter 등급은 과거 데이터가 3~6개월로 제한되고 행(row) 제한도 있어, 초보자가 기대하는 "완전한 Ahrefs"와 차이가 있을 수 있음.

### SEMrush
- SEO Classic: Pro 월 $117.33(연간)/$139.95(월간), Guru 월 $208.33~249.95, Business 월 $416.66~499.95.
- **신규 번들 "Semrush One"**: 기존 SEO 툴킷 + AI Visibility 툴킷 결합. Starter 등급 약 월 $199(개별 구매 시 $238.95 대비 할인).
- 계정당 1인 사용 기준, 추가 사용자는 별도 과금. 부가 기능: AI Visibility 월 $99, Local SEO 월 $30, Content Toolkit 월 $60.
- 출처: [Semrush 공식 가격](https://www.semrush.com/pricing/seo-ai-search/)(벤더). 가격 관련 2차 집계 사이트 간 수치 차이가 있어, 정확한 금액은 반드시 semrush.com에서 직접 확인 권장.

### Moz Pro
- 상시 무료 요금제 없음. 7일 무료 체험. 유료: Starter 월 $49($39 연간), Standard 월 $99($79), Medium 월 $179($143), Large 월 $299(~$239 연간).
- **완전 무료 도구**(구독 불필요): MozBar 브라우저 확장, 무료 Domain Authority 체커, Link Explorer(월 10회 제한), MozCast(알고리즘 변동성 추적).
- 출처: [G2 Moz Pro 가격](https://www.g2.com/products/moz-pro/pricing), [Tekpon](https://tekpon.com/software/moz-pro/pricing/)(독립 집계, moz.com에서 재확인 권장)

### 속도/CWV 무료 도구 (4번 항목과 연계)
- **PageSpeed Insights**: 완전 무료 웹 UI. API도 무료, 별도 결제 불필요. **API 키 있으면 하루 25,000건, 없으면 하루 400건** 요청 가능. 요청 1건당 10~30초 소요(실시간 Lighthouse 실행). 출처: [PageSpeed Insights API 공식 문서](https://developers.google.com/speed/docs/insights/v5/get-started)(구글 공식)

## 2. 구조화 데이터 검증 도구

**역사적 사실**: 구글의 옛 **구조화 데이터 테스트 도구(Structured Data Testing Tool, SDTT)**는 2020년부터 지원 축소, 2021년 공식 종료됐다. 후속 도구 두 개로 나뉘었다.

1. **Google Rich Results Test**([search.google.com/test/rich-results](https://search.google.com/test/rich-results)) — 구글 공식, 무료. *구글 검색의 리치 결과 자격 여부*를 구체적으로 검사(일반적인 schema.org 문법 준수 여부와는 다름). 구글이 공식 문서에서 권장하는 출발점.
2. **Schema Markup Validator**([validator.schema.org](https://validator.schema.org)) — 범용 schema.org 문법 검증기. SDTT의 일반 검증 기능 후속으로 schema.org가 직접 발표. 출처: [Schema.org 블로그(2021.5.21)](https://blog.schema.org/2021/05/21/announcing-schema-markup-validator-validator-schema-org-beta/)(1차 자료, schema.org는 구글과 별도인 표준 단체지만 구글 호스팅 인프라 사용). 2026년 기준까지 계속 운영 중인 것으로 확인되나, 2021년 발표 이후의 별도 갱신 공지는 이번 리서치에서 확인하지 못함 — 책 집필 시 재확인 권장.

**2025년 리치 결과 유형 변경**(중간 신뢰도, 다수 2차 자료는 있으나 강한 1차 출처는 미확인): 구글이 2025년 FAQ 리치 결과 노출을 축소하고, How-To 리치 결과를 데스크톱 전용으로 제한했으며, Book Actions·Course Info 등 일부 마크업 유형을 자격에서 제외했다는 보도가 있음. 정확한 목록은 [Google Search Central 구조화 데이터 문서](https://developers.google.com/search/docs/appearance/structured-data)와 [Search Central 변경 로그](https://developers.google.com/search/updates)에서 직접 재확인 필요.

구글 공식 가이드(직접 재확인 권장): [구조화 데이터 일반 가이드라인](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [구조화 데이터 마크업 작동 방식 소개](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)

## 3. AI 인용/GEO 모니터링 도구 (2025~2026)

빠르게 성장 중인, 대부분 벤처 투자를 받은 신생 카테고리. 성숙도별로 구분한다(펀딩·설립 정보는 벤더 발표 또는 언론 보도 기준으로 중간 신뢰도 — 정확한 금액은 재확인 필요).

### 비교적 자리 잡은/자본이 큰 도구

| 도구 | 설립/출시 | 규모 신호 | 가격(2026, 벤더 발표) | 하는 일 |
|---|---|---|---|---|
| **Profound** | 2024년 | 1억 5,500만 달러 투자 유치, 기업가치 약 10억 달러(2026.2 라운드); 포춘 500대 기업 고객; 일일 4억 건 이상 프롬프트 인사이트, 500만 건 이상 인용 처리 | Starter 월 $99(ChatGPT만, 프롬프트 50개, 1석); Growth 월 $399+(Perplexity·Google AI Overviews 추가); Enterprise 별도 협의 | ChatGPT·Perplexity·Google AI Overviews에서의 브랜드 인용을 실제 사용자 대화 데이터 기반(시뮬레이션 아님)으로 추적 |
| **Ahrefs Brand Radar** | Ahrefs 기존 기능에서 확장, 커스텀 프롬프트 추적은 **2026.1.21** 추가 | Ahrefs의 기존 크롤링 인프라 활용(7개 AI 플랫폼 대상 4억 500만 건 이상의 검색 기반 프롬프트) | Ahrefs Lite 이상 요금제에 포함 | Google AI Overviews·AI Mode·ChatGPT·Perplexity·Gemini·Copilot 전반의 브랜드 언급/인용 추적, 유튜브·틱톡·레딧 가시성까지 확장. 방법론: Google PAA(자주 묻는 질문) + 의미 기반 확장으로 수백만 개 질문을 AI 플랫폼에 실행 |
| **Semrush AI Visibility Toolkit / Semrush One** | AI Visibility Toolkit **2025.9** 출시, Semrush One(번들) **2025.10** 출시 | 전 세계 1억 건 이상의 LLM 프롬프트 모니터링(벤더 발표) | AI Visibility 단독 월 $99, Semrush One Starter 번들 약 월 $199 | AI Visibility Score, 감성 분석, ChatGPT·Perplexity·Google AI 기능 대상 인용 격차 탐지 |
| **BrightEdge (AI Catalyst)** | BrightEdge 자체는 2010년 이전부터 존재한 엔터프라이즈 SEO 플랫폼, GEO 모듈은 추가 | 엔터프라이즈 전용, 공개 셀프서비스 가격 없음 | 별도 협의 | 자체 "BrightEdge Generative Parser(BGP)"로 이미지·영상 자산 인용을 포함한 AIO 노출 추적, 대기업 AIO 전략용으로 포지셔닝 |

### 중간 규모/셀프서비스 도구

| 도구 | 설립 | 비고 | 가격(2026, 벤더 발표) |
|---|---|---|---|
| **Otterly.AI** | 2023년, Josef Trauner·Thomas Peham·Klaus-M. Schremser 공동 창업(이전에 Usersnap 매각 경험) | 별도 외부 투자 유치 없이 자체 자금으로 운영(부트스트랩) | Lite 월 $29(프롬프트 15개), Standard 월 $189(100개), Premium 월 $489(400개); Google Gemini/AI Mode는 월 $9~149 애드온 |
| **Peec AI** | 2024년, 베를린 | 출시 1년 내 약 2,900만 달러 투자 유치(보도 기준) | 월 €85 또는 $99(프롬프트 25개, LLM 3종) — 출처마다 수치가 달라 벤더 사이트에서 직접 확인 필요 |
| **Rankscale.ai** | 설립연도 불명확 | 활성 사용자 1,000명 이상(자체 발표), SourceForge 평점 4.8/5 | 엔터프라이즈 중심; ChatGPT·Perplexity·Claude·Gemini·Google AI Overviews 등 17개 이상 엔진 추적 |
| **AthenaHQ** | 전 구글 검색·딥마인드 엔지니어 Andrew Yan·Alan Yao 창업 | 220만 달러 투자 유치, Y Combinator 지원 | 확인되지 않음 |
| **Scrunch AI** | — | AI 크롤러에게만 보이는 "AI 최적화 버전" 웹 콘텐츠를 별도로 구축 | 확인되지 않음 |

출처: [VentureBeat — GEO 도구 10선](https://venturebeat.com/business/10-tools-for-achieving-ai-visibility-as-brands-prioritize-geo)(독립 언론)

**책에서 다룰 때 주의점**: 이 카테고리 전체가 생긴 지 2~3년 미만이며, 여러 벤더의 가격·기능 정보가 벤더 자체 페이지나 "X vs Y" 검색어를 노리는 SEO 콘텐츠 마케팅 성격의 리뷰 사이트에서만 확인된다. 가격은 "예시"로만 제시하고, 정확한 금액은 독자가 직접 벤더 사이트에서 확인하도록 안내할 것. Profound가 약 2년 만에 스타트업에서 기업가치 10억 달러가 된 사례처럼 이 시장은 매우 유동적이다.

### 모니터링 주기 권장 사항(업계 컨센서스, 중간 신뢰도)
여러 GEO 도구 블로그가 공통으로 제시하는 기준: AI Overviews/AI 인용 가시성은 **주간(weekly)** 추적이 기본(전통적 순위보다 AI가 인용하는 출처가 더 빠르게 바뀌기 때문), 신제품 출시나 경쟁이 치열한 분야는 **일간(daily)**, 전략 보고용 트렌드 분석은 **월간(monthly)**. 출처: [Otterly.AI 블로그](https://otterly.ai/blog/how-to-track-monitor-google-ai-overviews/), [Rankability](https://www.rankability.com/blog/best-google-ai-overview-trackers/)(둘 다 GEO 도구 벤더 인접 콘텐츠 — 업계 실무 관행으로 취급, 독립 연구 아님)

## 4. Core Web Vitals / 사이트 속도 측정 도구

### 현재 기준값(2026년, 구글 자체 방법론 — 실사용자 필드 데이터의 75번째 백분위수 기준)

| 지표 | 좋음(Good) | 개선 필요 | 나쁨(Poor) |
|---|---|---|---|
| **LCP**(최대 콘텐츠풀 페인트) | 2.5초 이하 | 2.5~4.0초 | 4.0초 초과 |
| **INP**(다음 페인트까지의 상호작용) | 200ms 이하 | 200~500ms | 500ms 초과 |
| **CLS**(누적 레이아웃 이동) | 0.1 이하 | 0.1~0.25 | 0.25 초과 |

이 기준값은 구글이 오래 발표해온 값과 일치. INP는 **2024년 3월**부터 FID(최초 입력 지연)를 대체해 반응성 지표로 자리 잡음. 검색 결과에서 발견된 메모: 2026년 기준 "사이트의 43%가 여전히 200ms INP 기준을 통과하지 못한다"는 언급이 있으나 원 출처가 이번 세션에서 명확히 확인되지 않아 2차 출처로 취급하고 인용 시 주의. 구글 공식 [web.dev — Core Web Vitals 기준값 정의](https://web.dev/articles/defining-core-web-vitals-thresholds) 페이지에서 최종 재확인 권장.

### 도구 비교
- **PageSpeed Insights**: 무료, 구글 공식(Lighthouse 기반 랩 데이터 + CrUX 실사용자 필드 데이터). 지역 선택 불가. 속도 외에 접근성·기본 온페이지 SEO 이슈도 함께 리포트.
- **Lighthouse**: PSI의 기반이 되는 오픈소스 엔진. 크롬 개발자 도구·로컬·CI 환경에서도 단독 실행 가능.
- **GTmetrix**: 무료 등급 — 월 5회 테스트(3개월 한정), 모니터링 URL 1개(일 단위), 테스트 지역 2곳, Lighthouse 기반 리포트. 유료는 개인용(Micro/Solo/Starter/Growth)·비즈니스용(Champion/Team/Enterprise) 7개 등급, 월 $10.67부터 시작(연간 결제 시 15% 할인). PSI에는 없는 지속 모니터링·알림 기능 추가. 출처: [GTmetrix 공식 가격](https://gtmetrix.com/pricing.html)
- **WebPageTest**: 오픈소스(Polyform Shield 라이선스, 비경쟁 용도 허용), 현재 Catchpoint가 운영. 무료 "Starter" 등급도 전체 지표 + 13개월 테스트 이력 보관 제공. 유료 "Pro"는 월 $18.75(월간)/약 $15(연간)부터 — 대량 테스트, 프리미엄 지역, API 접근, 우선 대기열 제공. TTFB, 렌더링 차단 리소스, 전 세계 40곳 이상 테스트 지역, 실제 안드로이드 기기 테스트 등 심층 진단에 특히 유용. 출처: [webpagetest.org](https://www.webpagetest.org/)
- 참고: GTmetrix와 PSI 모두 Lighthouse 기반이지만 브라우저·Lighthouse 버전, 화면 해상도, 테스트 종료 시점 차이로 점수가 다르게 나올 수 있음. 출처: [GTmetrix 자체 설명](https://gtmetrix.com/blog/why-is-my-gtmetrix-performance-score-different-from-pagespeed-insights-webpagetest-and-web-dev/)

## 5. llms.txt 검증기/생성기

llms.txt는 **비공식적인, 커뮤니티 제안 관행**이며(W3C나 구글의 공식 표준 아님), sitemap.xml·robots.txt처럼 정식 스펙을 가진 "공식" 검증기는 존재하지 않는다. 확인된 도구는 모두 제3자·커뮤니티 제작 무료 웹 도구다.

- [Rankability의 LLMS.txt 생성기·체커](https://www.rankability.com/tools/llms-txt-generator/)
- [llmstxtchecker.net](https://llmstxtchecker.net/)
- [Rank Ray의 LLMs.txt 체커](https://rankray.com/free-seo-tools/llms-txt-checker/)
- [llms-txt.io](https://llms-txt.io/) — AI 코딩 어시스턴트(Cursor, Claude Code, Copilot)용 포지셔닝도 겸함
- [Hostinger의 llms.txt 검증기](https://llmstxtvalidator.org/)
- [Geordy의 LLMs.txt 검증기](https://geordy.ai/tools/llms-txt-validator) — 줄 단위 피드백 제공

**책에서의 서술 원칙**: llms.txt는 주요 LLM 벤더(OpenAI, Anthropic, Google) 중 어느 곳도 이를 파싱하거나 우선 반영한다고 공식 확인한 바 없다(`research/general_notes.md`의 Gary Illyes 발언 참고). 검증 도구 목록 역시 전부 마케팅 도구에 인접한 사이트에서만 확인된다. "시도해볼 만하지만 아직 검증되지 않은, 비용이 낮은 보조 수단"이라는 이미 general_notes.md에 정리된 균형 잡힌 톤을 Part 5에서도 유지할 것.

## 6. 실무 체크리스트 항목

### (a) 기술적 SEO 감사 — 공통 권장 항목
- 크롤링 가능성: robots.txt가 올바르게 설정되어 있고, AI 크롤러(GPTBot, ClaudeBot, PerplexityBot 등 각각 별도 user-agent)에 대한 명시적이고 의도적인 결정이 되어 있는가 — "학습용 봇은 차단하고 검색/인용용 봇은 허용하는 것은 이제 정당한 전략적 선택"이라는 것이 업계의 관찰.
- XML 사이트맵: 접근 가능, robots.txt에서 링크됨, HTTP 200 반환, 파일당 50MB/URL 5만 개 이하, 캐노니컬·색인 가능한 URL만 포함(noindex·리다이렉트·오류 페이지·중복·저가치 유틸리티 페이지 제외).
- 색인 가능성: 서치 콘솔의 색인 생성 보고서에서 오류·제외 상태 확인.
- **권장 감사 주기: 분기별**("영향이 있을 때만이 아니라 주기적으로 감사") — 트래픽이 잠식되기 전에 회귀(regression)를 미리 잡아냄.
- Core Web Vitals 준수(4번 항목 기준값 참고).
- 구조화 데이터 유효성(Rich Results Test + Schema Markup Validator).
- 출처: [Digital Applied — 기술적 SEO 감사 체크리스트 2026](https://www.digitalapplied.com/blog/technical-seo-audit-checklist-200-items), [Crawl Compass — 기술적 SEO 체크리스트 2026](https://crawlcompass.com/blog/technical-seo-checklist-2026)(둘 다 독립 SEO 대행사 블로그, 신뢰할 만하나 프로모션 성격 있음)

### (b) AI 인용을 위한 콘텐츠 준비도(GEO 특화)
- **선(先)답변 구조**: 직접적인 답을 문서 앞부분에 배치. GEO 원 논문(Part 3에서 다룬 Aggarwal 외, arXiv:2311.09735)과 연계해 서술하되, "문서 앞 30%에서 인용의 44.2%가 나온다"는 식의 구체적 수치는 이번 리서치에서 콘텐츠 마케팅 블로그의 반복 인용만 확인되고 원 논문에서의 정확한 근거는 명확히 추적되지 않았음 — **책에는 이 구체적 수치를 원 논문 인용으로 단정하지 말고, "일부 업계 자료에서 언급되는 수치"로 조심스럽게 서술하거나 생략할 것.**
- "답변 캡슐(answer capsule)": 각 H2/H3 아래 40~80단어 분량의 독립적인 직접 답변을 배치하고, 해당 제목이 던지는 질문을 그대로 반영하는 문장으로 구성한다는 실무 조언(업계 콘텐츠 마케팅 자료 기준, 학술적 검증 자료는 아님).
- FAQ 섹션 + FAQPage 스키마 — "가장 인용 친화적인 스키마 유형"이라는 업계 평가(2025년 구글이 FAQ 리치 결과 노출을 축소했다는 위 2번 항목과는 별개로, AI 답변 인용 맥락에서는 여전히 유용하다는 게 업계 주장).
- 문단 길이: 아이디어 하나당 40~70단어/3~5문장 권장(과도하게 긴 문단은 인용 시 발췌가 어려움).
- E-E-A-T 신호: 저자 이력, 원 데이터·통계, 제3자 출처 인용, 게시·수정일 명시(신선도 신호).
- 출처: [Averi.ai — LLM 콘텐츠 최적화 체크리스트 2026](https://www.averi.ai/learn/practical-roadmap-checklist-implement-llm-optimized-content), [RevvGrowth — AI 인용 준비도 감사](https://www.revvgrowth.com/aeo/llm-content-readiness-audit)(둘 다 독립에 가까운 콘텐츠/마케팅 블로그, 프로모션 성격 있으나 서로 내용은 대체로 일치)

### (c) 모니터링 주기(종합)
- AI Overviews/AI 인용 가시성: 주간(3번 항목 참고)
- 전통적 순위 추적: 도구·경쟁 강도에 따라 일간~주간이 일반적(이번 세션에서 깊이 조사하지 않음, 업계 통상 관행)
- 전체 기술적 SEO 감사: 분기별
- Core Web Vitals: 서치 콘솔 필드 데이터는 28일 롤링 윈도우로 갱신 — 최소 월 1회, 또는 사이트에 큰 변경이 있을 때마다 확인

## 7. 흔한 오해와 실수(2025~2026년 업계 논의)

| 오해 | 실제(업계 자료 기준) | 출처 |
|---|---|---|
| **"GEO가 SEO를 대체한다"** | 대부분 반박됨. 구글 관계자(Danny Sullivan, John Mueller, Brendon Kraham)가 반복적으로 **"좋은 SEO가 곧 좋은 GEO다"**라고 언급 — 유용한 콘텐츠, 페이지 경험, E-E-A-T 등 동일한 기초 작업이 SEO·GEO 모두의 바탕이 된다는 입장. 일부 VC(예: a16z)는 "SEO는 끝났다"는 더 공격적인 주장을 펴지만, 이는 이해관계가 있는 소수 의견으로 구글의 공식 입장과는 다름. | [Search Engine Land — Danny Sullivan "Good SEO is good GEO"](https://searchengineland.com/google-danny-sullivan-good-seo-good-geo-461464), [Search Engine Land — John Mueller SEO vs GEO](https://searchengineland.com/google-john-mueller-seo-geo-audience-behavior-467257); 대조: [a16z — GEO가 검색의 규칙을 다시 쓰는 법](https://a16z.com/geo-over-seo/)(VC/이해관계자 관점, 편향 가능성 표시 필요) |
| **"AI Overviews가 오가닉 트래픽을 전부 죽였다"** | 혼재된, 뉘앙스가 필요한 현실. 한 무작위 실험 연구는 AI Overviews가 *노출되는 특정 쿼리에 한해* 오가닉 CTR을 **38%** 낮춘다고 보고(Search Engine Journal 보도). 하지만 AI Overviews는 전체 쿼리의 약 30%에서만 노출되며, 미국 상위 사이트 4만 개 이상을 분석한 Graphite/Similarweb 대규모 조사에서는 전체 오가닉 트래픽이 전년 대비 **2.5%** 감소에 그쳐 "업계에서 흔히 언급되는 25~60% 하락과는 거리가 멀다"고 결론. 전체 검색 트래픽(AI 유입 포함)은 오히려 0.4% 증가, 구글 자체 쿼리량은 0.8% 증가 — 쿼리당 클릭수는 줄었지만 검색 자체의 규모는 커지고 있다는 뜻. | [Search Engine Journal — AI Overviews 38% CTR 하락 연구](https://www.searchenginejournal.com/ai-overviews-cut-organic-clicks-38-field-study-finds/573145/); [Search Engine Land — 오가닉 트래픽 전년比 2.5% 감소](https://searchengineland.com/organic-search-traffic-down-yoy-data-467748)(독립, Similarweb 데이터를 1차 GSC/GA 데이터와 교차검증, 상관계수 0.86); [Graphite — "검색이 죽고 있다"는 통념 반박](https://graphite.io/five-percent/debunking-the-myth-that-seo-traffic-has-dramatically-declined)(Graphite는 SEO 도구 벤더로 이해관계 있음, 다만 기반 데이터 방법론은 견실해 보임) |
| **"키워드를 반복해서 넣을수록 순위가 오른다"** | 오래된 통념. 구글 알고리즘은 조작적인 반복을 탐지하는 능력이 훨씬 발전했으며, 현대 랭킹은 키워드 밀도가 아니라 의도 매칭과 의미적 이해(동의어·연관 개념 포함)에 기반. | 일반적 컨센서스, 구글 공식 [검색 스팸 정책](https://developers.google.com/search/docs/essentials/spam-policies)에서 원문 재확인 권장 |
| **"주의 깊게만 하면 백링크 구매는 안전하다"** | 구글 정책상 명백히 false. 금전·상품·서비스와 교환되어 순위에 영향을 주는 링크는 `rel="sponsored"` 표시가 없는 한 링크 스팸으로 분류됨. 2025년 8월 스팸 업데이트 이후로는 "몇 달이 아니라 몇 분 만에 알고리즘적으로 가치가 무효화된다"는 보도도 있음. 2025년 10월 업데이트는 AI 생성 게스트 포스트 링크팜을 특별히 겨냥. 구글 스팸 정책은 **2025년 12월**에 최근 갱신됨. | [Google Search Central — 웹 검색 스팸 정책](https://developers.google.com/search/docs/essentials/spam-policies)(공식, 정확한 현재 문구는 직접 재확인 권장) |
| **"메타 키워드 태그가 여전히 순위에 영향을 준다"** | 구글은 **2009년**부터 메타 키워드 태그를 랭킹에 사용하지 않음 — 오래전에 끝난 이야기지만 초보자 사이에서 흔한 오해. | 다수 SEO 통념 반박 콘텐츠에서 공통 확인 |
| **"콘텐츠는 길수록 무조건 순위가 잘 나온다"** | 콘텐츠 길이 자체가 순위를 보장하지 않음. 불필요한 분량으로 채운 콘텐츠는 오히려 품질을 낮출 수 있음. 중요한 것은 raw 단어 수가 아니라 깊이와 포괄성. | 동일 클러스터 |
| **"링크는 양이 질보다 중요하다"** | 신뢰도 높고 주제 관련성이 있는 사이트에서 받은 링크 하나가, 저품질·스팸성 디렉토리에서 받은 수백 개의 링크보다 효과적. | 동일 클러스터 |
| **"SEO는 죽었다"(일반)** | 거의 모든 신뢰할 수 있는 자료에서 기각됨 — SEO는 죽는 게 아니라 진화 중. 사람들이 (AI 인터페이스를 포함해) 무언가를 계속 검색하는 한, 기업은 가시성 전략이 필요함. Search Engine Land의 2026년 프레이밍: SEO의 목표가 "순위(rankings)가 아니라 인지(recognition)"로 옮겨가고 있다는 표현. | [Search Engine Land — SEO의 2026년 새 목표: 순위가 아니라 인지](https://searchengineland.com/seo-goal-recognition-476756) |

**편집 메모**: "GEO가 SEO를 대체한다"와 "AI가 트래픽을 다 죽였다"는 두 오해는 구글의 공식 발언과 대규모 독립 데이터로 반박되는 신뢰도 높은 소재이므로 Part 5 5장의 핵심 축으로 삼기 좋음. 키워드 스터핑·백링크 구매 관련 항목은 오래된 SEO 정설이지만, 구글 스팸 정책 원문은 책 집필 시 직접 인용 권장.

## 리서치 시 유의사항 (Part 5 추가분)

1. 이 파트는 도구 가격·기능이 가장 빠르게 변하는 영역이므로, 모든 가격 정보에 "2026년 중반 기준, 변동 가능"이라는 단서를 명시하고 독자가 직접 벤더 사이트에서 재확인하도록 안내.
2. GEO 모니터링 도구(Profound, Otterly.AI, Peec AI 등)는 생긴 지 2~3년 미만인 시장이라 펀딩·가격 정보가 벤더 발표 또는 벤더 인접 리뷰 사이트 위주 — "~라고 발표했다/보도된다"는 형식으로 서술.
3. "GEO 콘텐츠 준비도" 관련 구체적 수치(예: "인용의 44.2%가 문서 앞 30%에서 나온다")는 원 논문(arXiv:2311.09735)에서 명확히 확인되지 않았으므로, 책에서는 이 수치를 GEO 원 논문의 발견으로 단정하지 말 것. Part 3에서 이미 검증한 원 논문 수치(통계 +41%, 인용구 +28%, 외부 출처 +115%)만 원 논문 근거로 사용하고, 이번 항목은 업계 조언으로 구분해서 서술.
4. Core Web Vitals 기준값과 구글 스팸 정책의 정확한 원문은 이번 세션에서 웹 요청 제약으로 직접 재확인하지 못했으므로, 출간 전 최종 검수 단계에서 web.dev와 구글 공식 문서를 한 번 더 대조할 것(수치 자체는 널리 알려진 값과 일치해 큰 오류 가능성은 낮음).

> 참고: 본 노트는 `research/general_notes.md`, `research/part3_notes.md`(GEO 원 논문, llms.txt 채택률)와 함께 사용할 것.
