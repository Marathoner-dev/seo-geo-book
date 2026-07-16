# Part 5 리서치 노트 — 실전 적용 가이드

> `research/general_notes.md`, `research/part2_notes.md`, `research/part3_notes.md`에 이미 정리된 기초 개념(E-E-A-T, Core Web Vitals, GEO 3대 지표, AI Share of Voice 등)은 반복하지 않고, Part 5에서 새로 필요한 "도구·로드맵·체크리스트" 관련 사실만 정리한다.

## 0. 리서치 전반에 대한 유의사항

이번 리서치에서 검색된 자료 상당수가 SEO/GEO 대행사·소프트웨어 벤더의 자체 블로그(전형적인 "OO 툴 TOP 10 (2026년 기준)" 형태의 리스티클)였다. 이런 자료는 특정 툴을 홍보하려는 상업적 편향이 있을 수 있으므로, 책에서는 (1) 벤더 공식 페이지에서 확인되는 가격·기능은 사실로 인용하되, (2) "어느 툴이 최고인가" 같은 순위 주장은 "~라고 소개된다/평가된다"는 형태로만 인용하고, (3) 가능한 한 구글·마이크로소프트 등 1차 공식 발표를 우선 인용한다.

## 1. 무료 기술적 SEO 진단 도구

- **구글 서치 콘솔(Google Search Console, GSC)**: 구글이 제공하는 무료 공식 웹마스터 도구. Part 1·2에서 이미 소개(URL 검사, Core Web Vitals 실사용자 리포트). 사업주가 가장 먼저 계정을 만들어야 하는 필수 도구.
- **PageSpeed Insights**: 구글 공식 무료 도구로 모바일·데스크톱 성능을 함께 진단하며 Core Web Vitals(LCP/INP/CLS) 실측·실험 데이터를 모두 제공. Part 2에서 이미 소개.
- **리치 결과 테스트(Rich Results Test)**: `search.google.com/test/rich-results` — 구글이 실제로 리치 결과(별점, FAQ 아코디언 등)를 표시할 수 있는 구조화 데이터인지 확인하는 구글 공식 무료 도구.
- **스키마 마크업 검증기(Schema Markup Validator, validator.schema.org)**: schema.org 진영이 운영하는 범용 구조화 데이터 문법 검증 도구. 구글은 2020년 자사의 구 "구조화 데이터 테스트 도구"를 은퇴시키고, 구글 특화 검증은 리치 결과 테스트로, 범용 문법 검증은 이 도구로 역할을 분리했다. 실무 권장 순서: ① 스키마 검증기로 문법 오류 제거 → ② 리치 결과 테스트로 구글 노출 자격 확인 → ③ 서치 콘솔 "향상" 리포트로 배포 후 회귀(regression) 여부 상시 모니터링.
- **스크리밍 프로그(Screaming Frog SEO Spider)**: 영국 소프트웨어사가 만든 데스크톱 크롤링 도구. 무료 버전은 크롤링 가능 URL이 500개로 제한되지만, 중소 규모 사이트에는 충분하다고 평가됨. 끊어진 링크, 중복 콘텐츠, 누락된 메타 정보 등을 검색엔진처럼 사이트를 직접 훑으며 찾아낸다.
- **네이버 서치어드바이저(Search Advisor)**: 네이버 공식 무료 웹마스터 도구(Part 4에서 이미 소개). 사이트 등록 시 HTML 파일 업로드 또는 메타 태그 삽입으로 소유 확인 후, XML 사이트맵·RSS 피드 등록이 필수 작업. "요청" 메뉴에서 개별 URL 색인 요청도 가능. 네이버봇의 이름은 "예티(Yeti)".
- 출처: [Google Rich Results Test](https://search.google.com/test/rich-results), [Google 구조화 데이터 문서](https://developers.google.com/search/docs/appearance/structured-data), [Schema.org Validator 관련 해설](https://nuxtseo.com/tools/schema-validator), [Screaming Frog 공식 기능 설명 2차 정리](https://seeklab.io/blog/best-free-seo-audit-tools-for-small-business-in-2026-tested-and-compared/), [네이버 서치어드바이저 가이드](https://weekerp.com/ko/blog/naver-search-advisor-setup)

## 2. 유료 SEO 도구 (올인원 플랫폼)

- 에이허프스(Ahrefs), 셈러시(Semrush) 등 올인원 SEO 플랫폼은 백링크 분석, 키워드 리서치, 사이트 감사를 하나로 묶어 제공하는 유료 구독형 도구. 정확한 가격은 플랜·환율에 따라 계속 바뀌므로 책에는 "월 10만 원대~수십만 원대의 구독형"이라는 범위로만 서술하고, 정확한 최신 가격은 각 사 공식 홈페이지 확인을 안내하는 방식을 권장.
- 두 도구 모두 최근 "AI 가시성(AI Visibility)" 기능을 별도 모듈로 추가하는 추세 (아래 3번 항목 참고).

## 3. AI 인용 모니터링(GEO 모니터링) 도구 — 새롭고 파편화된 시장

- **시장 전반의 특징**: 2026년 현재 GEO 모니터링 도구 시장은 "새롭고 파편화되어 있다(new and fragmented)"는 것이 업계 리뷰의 공통된 평가. 일부는 AI 인용 자체를 감사하고, 일부는 AI 언급 점유율(Share of Voice)을 추적하고, 일부는 콘텐츠 구조 최적화에 집중하는 등 아직 GEO 워크플로 전체를 커버하는 단일 도구가 없다는 것이 여러 비교 리뷰의 공통 결론.
- **에이허프스 브랜드 레이더(Ahrefs Brand Radar)**: 구글 AI Overviews, 구글 AI Mode, ChatGPT, Perplexity, Gemini, 마이크로소프트 코파일럿까지 총 6개 AI 검색 엔진에서 브랜드 언급을 추적하는 유료 모듈. 벤더 비교 리뷰 기준 기본 Lite 플랜이 월 129달러, 6개 엔진 전체를 추적하려면 월 699~828달러 수준까지 올라간다고 소개됨(정확한 최신 가격은 공식 페이지 확인 필요). Claude, Grok은 추적 대상에서 빠져 있다는 점이 리뷰에서 자주 지적되는 한계.
- **셈러시 AI 가시성 툴킷(Semrush AI Visibility Toolkit)**: 별도 애드온 형태로 도메인당 월 99달러 수준이라고 소개됨 — 브랜드 레이더보다 저렴한 대안으로 비교되는 경우가 많음.
- **아터리(Otterly.ai)**: AI 플랫폼이 자사 사이트를 "실제 하이퍼링크로 인용"하는지, 아니면 "링크 없는 브랜드 언급"에 그치는지를 구분해서 추적하는 것이 특징으로 소개되는 전문 GEO 모니터링 스타트업 도구. (`research/part3_notes.md`에서 이미 Profound, AthenaHQ와 함께 언급된 "인용 추적 도구 간 데이터 격차 최대 40%" 항목과 연결됨 — 즉 도구 하나만으로 AI 인용 현황을 전부 포착했다고 믿으면 안 된다는 결론이 여기서도 반복됨.)
- **1차 공식 도구가 등장하기 시작했다는 점이 2026년의 가장 중요한 변화**:
  - **구글 서치 콘솔의 생성형 AI 성과 리포트**: 2026년 6월 3일, 구글이 서치 콘솔에 AI Overviews·AI Mode·Discover 영역에서의 노출(impression) 데이터를 보여주는 공식 리포트를 발표(구글 서치 센트럴 블로그, Hillel Maoz·Moshe Samet 공동 작성). 현재는 노출수·페이지·국가·기기 정보만 제공하고 클릭수·CTR·검색어별 데이터는 아직 제공하지 않으며, 롤아웃은 영국부터 시작됐다고 공식 발표됨. 콘텐츠가 AI 기능에 노출되지 않도록 차단하는 컨트롤도 함께 제공. **한국 서치 콘솔에 이 리포트가 언제 확대 적용될지는 이 리서치 시점 기준 확인되지 않음** — 책에는 "아직 전 세계 확대 전"이라는 점을 명시.
  - **빙 웹마스터 도구의 "AI Performance"**: `research/part3_notes.md`에 이미 정리된 대로, 2026년 2월 마이크로소프트가 퍼블리셔에게 자사 콘텐츠가 코파일럿/빙 AI 요약에서 얼마나 인용됐는지 보여주는 공개 프리뷰 대시보드를 시작. 구글 서치 콘솔의 위 리포트와 정확히 대응되는 기능.
  - 시사점: 지금까지는 서드파티 유료 도구에 의존할 수밖에 없었지만, 2026년부터 구글·마이크로소프트가 직접 1차 무료 데이터를 제공하기 시작했다는 점에서, 사업주 입장에서는 "일단 무료 공식 도구부터 확인하고, 필요하면 유료 도구로 보강한다"는 순서가 합리적.
- 출처: [Shadow — Best GEO Tools 비교(2026)](https://www.shadow.inc/resources/best-geo-tools), [Ahrefs Brand Radar 공식 페이지](https://ahrefs.com/brand-radar), [Ahrefs Brand Radar 가격 비교 리뷰](https://www.tryanalyze.ai/blog/ahrefs-vs-semrush), [Ahrefs Brand Radar 리뷰(EWR Digital)](https://www.ewrdigital.com/blog/ahrefs-brand-radar-review-alternatives-pricing-comparison), [Google Search Central Blog(2026.6.3, 공식)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [ppc.land 보도](https://ppc.land/google-finally-gives-search-console-its-own-generative-ai-visibility-reports/)

## 4. llms.txt 실무 도구

- Part 3에서 다룬 llms.txt(채택률 약 10% 내외, 구글의 비지지 입장)의 실무 생성 방법: 깃허브에는 Firecrawl, Apify 등이 만든 llms.txt 자동 생성 오픈소스/SaaS 도구가 다수 공개되어 있음 — 사이트 콘텐츠를 크롤링해 마크다운 요약 형태의 llms.txt·llms-full.txt 파일을 자동 생성해주는 방식. 다만 이런 도구들은 llms.txt라는 비공식 규격 자체의 채택률이 아직 낮다는 근본적 한계(Part 3 참고)를 해결해주진 않는다는 점을 책에 함께 명시.
- 출처: [Firecrawl llms.txt Generator (GitHub)](https://github.com/firecrawl/llmstxt-generator), [Apify llms.txt Generator (GitHub)](https://github.com/apify/actor-llmstxt-generator)

## 5. 단계별 로드맵 설계에 참고한 업계 프레임

- 여러 SEO 대행사 자료에서 공통적으로 관찰되는 "90일 로드맵" 구조는 대체로 3단계로 수렴한다: ① 1개월 차 — 기술적 SEO 감사와 기본 인프라(서치 콘솔 세팅 등) 정비, ② 2개월 차 — 온페이지 최적화와 콘텐츠 제작 착수, ③ 3개월 차 — 콘텐츠 확장과 권위 구축(백링크, 인용 확대). 이 구조 자체는 특정 논문이나 공식 발표에 근거한 것이 아니라 업계 실무자들 사이에 널리 퍼진 경험칙(rule of thumb)이므로, 책에는 "출처 불명확한 업계 통념"이 아니라 "실무에서 널리 쓰이는 우선순위 원칙"으로 소개하고, Part 1~4에서 이미 검증한 사실(크롤 예산, E-E-A-T, Core Web Vitals, GEO 3대 지표 등)을 이 틀 안에 배치하는 방식으로 재구성한다.
- 기술적 기반이 먼저인 이유의 근거: Part 2에서 이미 확인한 대로 크롤링·인덱싱이 되지 않으면 콘텐츠 품질이 아무리 좋아도 애초에 평가 대상이 되지 못한다(Part 1의 "SEO는 크롤링·인덱싱·랭킹 세 단계에 개입하는 일" 원칙과 직접 연결). 따라서 로드맵의 1단계는 항상 기술적 기반 점검이어야 한다는 것은 이 책 자체의 논리로도 뒷받침된다.
- 출처(참고 수준, 벤더 자료): [SEO Sherpa 90일 플랜](https://seosherpa.com/seo-90-day-plan/), [theStacc SEO 로드맵 템플릿](https://thestacc.com/blog/seo-roadmap-template/)

## 6. AI 인용 관련 실무 통계 (2차 자료, 인용 시 유의)

- "ChatGPT 인용의 67%가 상위 30개 도메인에 집중된다"는 120만 건 ChatGPT 응답 분석 결과가 일부 매체에 소개됨 — 원 조사 주체·방법론이 명확히 확인되지 않아 "~라는 조사 결과가 보도된다" 수준으로만 인용 권장.
- "ChatGPT가 인용하는 페이지의 72.4%가 40~60단어 분량의 독립된 '답변 캡슐(answer capsule)' 형태를 포함한다"는 분석도 유사하게 2차 마케팅 콘텐츠에서 반복 인용되는 수치로, 1차 학술 출처는 확인되지 않음.
- 로컬 비즈니스 관련 "ChatGPT 질의에 노출되는 로컬 비즈니스 결과의 70% 이상이 포스퀘어(Foursquare) 데이터에서 나온다"는 주장도 마찬가지로 벤더 블로그 반복 인용 — 미국 로컬 데이터 생태계 특성상 나올 법한 수치지만 한국 시장(네이버 플레이스 중심)에는 그대로 적용되지 않음을 책에 명시해야 함.
- 이 세 수치는 모두 "업계에서 반복적으로 회자되지만 1차 출처가 불분명한 통계"로 분류하고, 본문에는 참고용으로만 짧게 언급하며 확정적 사실처럼 서술하지 않는다.
- 출처: [LLM Pulse — ChatGPT 인용 가이드](https://llmpulse.ai/blog/how-to-get-cited-by-chatgpt/), [Startup News — ChatGPT 인용 연구 보도](https://blog.mean.ceo/startup-news-2026-chatgpt-citation-study-67-percent-30-domains/)

## 7. 업종별 케이스 스터디 구성 방향

- 이번 리서치에서 "실명이 확인되고 제3자 검증까지 된 국내 중소사업자의 GEO 적용 성공 사례"는 찾지 못했다 — Part 4에서 이미 짚었듯 국내 GEO 사례 대부분이 대행사의 자체 홍보 콘텐츠 수준에 머물러 있음.
- 따라서 Part 5의 업종별 케이스 스터디 챕터는 (1) Part 1~4에서 이미 검증된 실제 사례(BMW 클로킹, JC Penney 링크 스킴, HubSpot·Chegg의 AI Overviews 트래픽 감소 등)를 다시 실무 맥락에서 환기하는 방식과, (2) 이 책의 로드맵을 가상의 업종별 사업자에 적용해보는 **구성된 시나리오(가상 사례, 실명 아님을 명시)**를 결합해 서술한다. Part 1의 "동네 빵집 제목 태그" 예시와 동일한 방식 — 실제로 검증되지 않은 사례를 실제 사례처럼 포장하지 않는다는 이 책의 원칙을 Part 5에서도 유지.

> 참고: 본 노트는 `research/general_notes.md`, `research/part2_notes.md`, `research/part3_notes.md`, `research/part4_notes.md`와 함께 사용할 것.
