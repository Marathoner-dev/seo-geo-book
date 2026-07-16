# Part 5 리서치 노트 — 실전 적용 가이드

> Part 2·3·4에서 다룬 원칙(E-E-A-T, Core Web Vitals, 구조화 데이터, GEO 9가지 전략, 한국형 이중 최적화)을 실행에 옮기는 데 필요한 도구·체크리스트 관련 리서치. 도구는 변화가 빠른 영역이므로, 책에는 "2026년 상반기 기준"이라는 시점을 명시하고, 가격·기능은 출간 후 변동될 수 있음을 안내하는 문구를 넣을 것.

## 1. 무료 기술적 SEO 진단 도구 (구글/네이버 공식)

- **Google Search Console(구글 서치 콘솔)**: 구글이 제공하는 무료 웹마스터 도구. 검색 성과(노출·클릭·CTR·순위), 색인 생성 현황, 모바일 사용성, Core Web Vitals(PageSpeed Insights 필드 데이터 연동) 등을 제공. Part 2·4에서 이미 소개.
- **2026년 6월: Search Console에 생성형 AI 성과 리포트 신설**: 2026년 6월 3일 구글이 공식 블로그를 통해 발표. AI Overviews, AI Mode, Discover 내 생성형 AI 기능에서 자사 페이지가 얼마나 노출(impression)되는지를 페이지·국가·기기·시간(시간별~월별) 단위로 보여주는 전용 리포트를 신설. 다만 **클릭·CTR·검색어(쿼리) 데이터는 아직 제공되지 않아, "노출은 보이지만 그 노출이 실제 트래픽으로 이어지는지는 아직 알 수 없다"는 한계**가 있음. 2026년 6월 기준 영국 등 일부 사이트 소유자 대상으로 우선 출시 중이며, 전 세계 확대 시점은 미정. 동시에 사이트가 AI Overviews/AI Mode 등 생성형 AI 답변에 노출되는 것을 차단할 수 있는 별도 설정(콘텐츠 차단 토글)도 함께 추가한다고 발표.
  - 시사점: Part 3에서 다룬 "임프레션 기반 지표로 성과를 측정해야 한다"는 원칙이 실제 도구로 구현되고 있는 단계. 다만 2026년 상반기 기준 아직 초기 롤아웃 단계이므로, 국내 사업주 대부분은 아직 이 리포트에 접근하지 못할 가능성이 높다는 점을 책에 명시.
  - 출처: [Google Search Central Blog(2026.6, 원문 접근 제한으로 2차 확인)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [PikaSEO 요약](https://pikaseo.com/articles/google-search-console-ai-performance-reports-2026), [The Ad Firm 요약](https://www.theadfirm.net/google-search-console-now-shows-ai-overview-pages-a-practical-read-on-what-the-data-can-and-cant-tell-you/)
- **PageSpeed Insights / Lighthouse**: Core Web Vitals(LCP/INP/CLS)의 실험실 데이터(Lighthouse)와 필드 데이터(CrUX)를 모두 확인 가능. Part 2 3장에서 이미 소개.
- **Google Rich Results Test(리치 결과 테스트)**: `search.google.com/test/rich-results` — 페이지의 구조화 데이터가 구글이 지원하는 리치 리절트(별점, FAQ, 상품 정보 등)로 표시될 자격이 있는지 확인하는 구글 공식 무료 도구. Part 2 4장에서 이미 소개.
- **Schema Markup Validator(schema.org 공식 검증기)**: `validator.schema.org` — 구글의 리치 리절트 지원 여부와 무관하게, JSON-LD·마이크로데이터가 schema.org 표준 문법에 맞는지 그 자체를 검증하는 범용 도구. Rich Results Test보다 검증 범위가 넓음(구글이 지원하지 않는 스키마 타입도 검증). 두 도구는 목적이 다르므로 함께 쓰는 것이 권장됨.
- **네이버 서치어드바이저(Search Advisor)**: 네이버 공식 무료 웹마스터 도구. 기존 "네이버 웹마스터도구"가 서치어드바이저로 통합·개편됨. 주요 기능: (1) 검색 노출·클릭 리포트 — 최대 90일간 데이터 제공, (2) 사이트 진단 — 색인 URL 수, 수집제한/색인제외 URL, SEO 이슈 URL 안내, (3) 콘텐츠 확산(백링크) 확인, (4) 웹사이트 수집 요청(구글 서치 콘솔의 URL 검사에 대응), (5) 간단체크 — 사이트 접속 상태·robots.txt·메타 태그를 하루 10회까지 무료로 빠르게 점검하는 기능.
  - 출처: [네이버 공식 보도자료(서치어드바이저 개편)](https://navercorp.com/media/pressReleasesDetail?seq=30045), 그 외 실무 가이드 다수 교차 확인
- ⚠️ 주의: 구글·네이버 모두 공식 도구는 무료지만, 국내에는 "구글+네이버 통합 진단"을 표방하는 민간 서비스(예: 옵티플로우 등)도 존재. 이런 서비스는 검증되지 않은 제3자 도구이므로 책에서는 "존재한다"는 언급 이상으로 특정 브랜드를 추천하지 않고, 공식 도구 우선 사용을 권장하는 원칙을 유지.

## 2. 무료/저가 크롤링·감사 도구

- **Screaming Frog SEO Spider**: 데스크톱 설치형 사이트 크롤러. 무료 버전은 **1회 크롤링당 최대 500 URL**까지 무료(가입·이메일 불필요, 사용 기한 없음) — 소규모 사이트 점검에 충분. 단, 크롤 설정 저장, JavaScript 렌더링, 커스텀 추출, API 연동 등 고급 기능은 유료 라이선스에서만 제공. 유료 라이선스는 2026년 기준 **연 199파운드(1인 기준, 대략 26만~35만 원대, 환율에 따라 변동)**이며, URL 수 제한 없이(PC 메모리·저장공간이 실질적 한계) 크롤링 가능.
  - 출처: [Screaming Frog 공식 가격 페이지](https://www.screamingfrog.co.uk/seo-spider/pricing/), [Screaming Frog 라이선스 안내](https://www.screamingfrog.co.uk/seo-spider/licence/)
- **GTmetrix, WebPageTest**: 사이트 속도를 여러 지역·기기 조건에서 시뮬레이션 테스트하는 무료(일부 유료 옵션 포함) 도구. Lighthouse와 유사하게 실험실 데이터를 제공하며, 여러 위치에서의 속도 편차를 확인하는 데 유용.

## 3. 유료 종합 SEO 플랫폼 (Semrush, Ahrefs)

- **Semrush**: 2026년 기준 기존 SEO 스위트에 AI 검색 가시성 추적 기능을 통합한 **Semrush One**을 출시. ChatGPT Search, Gemini, Perplexity, Google AI Overviews, Google AI Mode 등 5개 주요 AI 플랫폼을 매일 프롬프트 기반으로 모니터링. 가격은 플랜에 따라 상이 — 일반 SEO 기능 중심 Pro 플랜은 월 약 140달러 선(연간 결제 기준 변동), AI 가시성에 특화된 별도 "AI Visibility Toolkit"은 도메인당 월 99달러부터 시작(연간 결제 기준).
- **Ahrefs**: 신규 AI 전용 제품을 새로 만들기보다, 기존 기능에 AI 데이터를 결합하는 방식을 택함. AI 검색 인용 추적 기능은 **Brand Radar**라는 애드온으로 제공되며, 플랫폼 1개 기준 월 199달러, 6개 플랫폼 전체 묶음은 월 699달러. 일반 SEO 플랜(Lite~Advanced)은 월 약 29~449달러 수준(플랜·팀 규모에 따라 상이).
- 시사점: 두 도구 모두 "전통 SEO 순위·백링크 추적"과 "AI 검색 인용 추적"을 한 플랫폼에서 다루는 방향으로 통합되고 있음 — 이는 Part 3~4에서 반복해서 강조한 "SEO와 GEO는 분리된 별개의 업무가 아니라 하나의 가시성 전략으로 통합되는 추세"라는 관찰을 뒷받침하는 사실.
- 출처: [Semrush AI Visibility Toolkit 가격](https://www.semrush.com/pricing/ai/), [Semrush SEO & AI Search 가격](https://www.semrush.com/pricing/seo-ai-search/), [Ahrefs vs Semrush 비교(2026, tryanalyze.ai)](https://www.tryanalyze.ai/blog/ahrefs-vs-semrush), [That Marketing Buddy 비교](https://thatmarketingbuddy.com/compare/ahrefs-vs-semrush)
- ⚠️ 주의: 가격·플랜 구성은 소프트웨어 기업 특성상 자주 바뀌므로, 책에는 "2026년 상반기 기준" 단서를 명확히 달고, 구매 전 반드시 공식 페이지에서 최신 가격을 재확인하라고 안내.

## 4. AI 인용(GEO) 전문 모니터링 도구 — 신생 카테고리

Part 3에서 다룬 "AI가 어떤 콘텐츠를 인용하는가"를 실제로 추적해주는 신생 SaaS 카테고리. 2024~2026년 사이 빠르게 성장한 영역으로, 아직 표준이 정립되지 않았다는 점을 전제로 소개.

- **Profound**: 이 카테고리의 선두주자로 꼽힘. 2026년 2월 약 9,600만 달러 규모의 시리즈 C 투자를 유치하며 기업가치 약 10억 달러(유니콘) 평가를 받은 것으로 보도됨 — 이는 GEO/AI 가시성 추적이 벤처 투자 관점에서도 독립된 시장 카테고리로 인정받기 시작했다는 신호로 해석 가능. Perplexity, ChatGPT, Claude, Gemini, Grok, Microsoft Copilot, Meta AI, DeepSeek, Google AI Overviews 등 9개 이상의 답변 엔진에 매일 구조화된 프롬프트를 실행해 브랜드 언급·인용 여부를 추적. 가격은 브랜드 모니터링 기준 월 79달러부터 시작해 엔터프라이즈 플랜은 월 349달러 이상으로 보도됨.
- **Otterly.ai**: 상대적으로 저렴한 진입형 도구로 소개됨. 월 29달러(라이트, 15개 프롬프트·4개 엔진)부터 월 189달러(스탠다드, 100개 프롬프트), 월 489달러(프리미엄, 400개 프롬프트) 구간으로 가격이 나뉨. ChatGPT, Google AI Overviews, Perplexity 등을 기본 추적하며 Gemini·AI Mode는 월 9~149달러의 별도 애드온으로 제공. REST API·MCP 서버도 제공.
- **Peec AI**: 경쟁사 대비 브랜드 위치를 벤치마킹하는 데 특화된 것으로 소개됨. 기본 경쟁 추적(경쟁사 3개, 쿼리 100개) 플랜이 월 99달러부터, 고급 경쟁 인텔리전스 플랜이 월 499달러까지로 보도됨.
- **공통 특징**: 대부분 ChatGPT, Perplexity, Google AI Overviews/AI Mode, Gemini, (일부는 Copilot·Claude·Grok까지) 다수의 AI 답변 엔진에 사전 정의한 질문(프롬프트)을 주기적으로 실행시켜, 자사·경쟁사 브랜드가 언급/인용되는 빈도, 인용된 출처 링크, 답변의 톤(긍정/중립/부정)을 대시보드로 보여주는 방식. Semrush AI Visibility Toolkit, Ahrefs Brand Radar도 사실상 이 카테고리와 같은 기능을 종합 SEO 플랫폼 안에 통합한 형태.
- ⚠️ 주의: 위 가격·투자 정보는 업계 리뷰 블로그·비교 사이트에서 2차로 확인한 수치로, 각 회사 공식 홈페이지에서 재확인이 필요. 이 카테고리 자체가 신생 시장이라 기업 통폐합·가격 변동 가능성이 특히 크다는 점을 책에 명시.
- 출처: [Otterly.ai 블로그 — Best AI Search Monitoring Tools 2026](https://otterly.ai/blog/10-best-ai-search-monitoring-and-llm-monitoring-solutions/), [Semrush 블로그 — 7 Best AI Visibility Tools](https://www.semrush.com/blog/best-ai-visibility-tools/), [Surmado — Profound vs Peec vs Otterly](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [ClickUp — Profound AI Alternatives](https://clickup.com/blog/profound-ai-alternatives/), [Otterly.ai 공식 가격 페이지](https://otterly.ai/pricing), [Trakkr — Otterly 가격 리뷰](https://trakkr.ai/reviews/otterly-review/pricing)
- 국내 상황: 위 도구들은 모두 영어권 기업 제품이며, 한국어·네이버 AI 브리핑/AI탭을 별도로 추적하는 전문 도구는 이번 리서치에서 확인되지 않음. 국내 사업주는 현재로서는 Part 4에서 다룬 "네이버 메이트" 같은 네이버 자체 프로그램과, 수작업으로 주요 검색어를 AI 브리핑·AI탭에 직접 입력해 확인하는 방법을 병행할 수밖에 없는 상황으로 보임 — 책에서 과장 없이 이 공백을 명시.

## 5. llms.txt 및 AI 크롤러 관리 도구

- Part 3 5장에서 llms.txt의 개념과 채택률(약 10%), 구글의 비지지 입장을 이미 다룸. Part 5에서는 실무 도구만 보강.
- **llms.txt 생성·검증 도구**: 2026년 기준 llms-txt.io, llmstxtchecker.net, llmsvalidator.com 등 다수의 무료 웹 도구가 llms.txt 파일의 문법(마크다운 구조, 필수 섹션 존재 여부, 깨진 링크 등)을 점검해줌. 다만 llms.txt는 schema.org의 JSON-LD나 sitemap.xml처럼 **공식적으로 정해진 스키마가 없는 "제안된 관행(proposed convention)"**이라, 이런 검증 도구들의 "검증"은 업계에서 자체적으로 합의한 형식 기준을 따르는 것일 뿐 W3C나 구글 같은 표준 기구의 공인된 검증은 아니라는 점을 책에 명시할 것.
- 출처: [llms-txt.io](https://llms-txt.io/), [llmstxtchecker.net](https://llmstxtchecker.net/), [Context.dev — Best llms.txt Generator Tools 2026](https://www.context.dev/blog/best-llms-txt-generator-tools-2026)
- **robots.txt 테스트**: 구글 서치 콘솔의 robots.txt 테스터(구 버전 도구, 현재는 서드파티 도구로 대체되는 추세), 또는 각 크롤러(GPTBot, PerplexityBot, ClaudeBot 등)의 User-agent 문자열을 직접 명시해 curl 등으로 접근 테스트하는 수동 방법도 병행 가능.

## 6. 자가진단·로드맵 설계에 참고한 프레임워크

- 이번 장의 자가진단 체크리스트와 로드맵은 Part 1~4에서 이미 다룬 개념들(E-E-A-T, Core Web Vitals, 구조화 데이터, GEO 9가지 전략, 이중 최적화)을 실행 순서로 재배열한 것으로, 별도의 외부 프레임워크를 그대로 차용하지 않고 이 책의 논지에 맞춰 저자가 재구성함. 단, 우선순위 설계의 일반 원칙(기술적 기반 → 콘텐츠 신뢰도 → 확장 최적화 순으로 쌓아올리는 접근)은 SEO 업계에서 널리 통용되는 "기술적 SEO가 콘텐츠 SEO의 전제 조건"이라는 통념을 따름 — 이는 여러 업계 가이드에서 공통적으로 관찰되는 원칙이며 특정 단일 출처를 인용하지 않음.

## 리서치 시 유의사항 (Part 5 추가분)

1. 도구의 가격·기능은 변화가 매우 빠른 영역 — 반드시 "2026년 상반기 기준" 단서를 달고, 특정 도구를 절대적으로 추천하기보다 "이런 종류의 도구가 있다"는 카테고리 설명 중심으로 서술.
2. AI 인용 모니터링 도구(Profound, Otterly 등) 관련 투자·가격 정보는 업계 리뷰 사이트의 2차 정보이므로 "~로 보도된다"는 형태로 서술.
3. llms.txt 검증 도구는 공식 표준이 없는 관행을 다루는 도구라는 한계를 명시.
4. 특정 브랜드 도구를 홍보성으로 서술하지 않도록 유의 — 무료 공식 도구(구글, 네이버)를 우선 소개하고, 유료 도구는 "필요에 따라 고려할 수 있는 선택지" 수준으로 서술.

> 참고: 본 노트는 `research/part2_notes.md`(Core Web Vitals·구조화 데이터 상세), `research/part3_notes.md`(llms.txt 채택률·AI 크롤러 상세), `research/part4_notes.md`(네이버 서치어드바이저 기본 기능) 와 함께 사용할 것.
