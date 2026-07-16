# Part 5 리서치 노트 — 실전 적용 가이드

> `research/general_notes.md`(GEO 논문, AI 검색 시장 통계, llms.txt 채택률, 네이버 AI 브리핑)와 `research/part2_notes.md`(Core Web Vitals 세부 기준치, E-E-A-T), `research/part3_notes.md`(GEO 실무 전략)에 이미 정리된 내용은 반복하지 않고, Part 5 전용 실무 도구·로드맵·케이스 스터디·오해 관련 자료만 정리한다.

## 1. 무료/유료 SEO·GEO 진단 도구 (2026년 기준)

### 기술적 SEO 진단

- **구글 서치 콘솔(Google Search Console, 무료)**: 구글이 실제로 이용자 트래픽에서 수집한 필드 데이터(Core Web Vitals 포함)를 볼 수 있는 유일한 도구. 색인 현황, 검색 노출/클릭 리포트, "URL 검사" 기능 제공.
- **스크리밍 프로그(Screaming Frog SEO Spider)**: 데스크톱 크롤러. 무료 버전은 500 URL까지 크롤링 가능하고, 유료 버전(연 259파운드, 2026년 기준)은 URL 제한 없음. 업계 표준 크롤러로 꼽힘.
- **구글 페이지스피드 인사이트(PageSpeed Insights, 무료)**: Lighthouse 기반 실험실 데이터 + CrUX(Chrome User Experience Report) 기반 실사용자 필드 데이터를 함께 제공. Core Web Vitals(LCP/INP/CLS) 확인에 가장 신뢰도 높은 무료 도구로 꼽힘.
- **GTmetrix(무료/유료)**: Lighthouse 기반 점수와 함께 워터폴 차트(리소스 로딩 순서 시각화)를 제공해 어떤 요소가 속도를 늦추는지 진단하는 데 강점.
- **에이레프스(Ahrefs) Site Audit / 세엠러시(Semrush) Site Audit(유료)**: 100개 이상의 기술적 SEO 체크리스트를 자동화해 정기적으로 사이트를 모니터링. 소규모 사이트(1,000 URL 미만)는 "서치 콘솔 + 스크리밍 프로그 무료판 + 페이지스피드 인사이트" 조합만으로도 실무의 상당 부분을 커버할 수 있다는 게 업계 평가.
- 출처: [Semrush — 9 best SEO audit tools for 2026](https://www.semrush.com/blog/seo-audit-tools/), [Google Search Central — Core Web Vitals report](https://developers.google.com/search/docs/appearance/structured-data), 2026년 다수 SEO 도구 비교 블로그 교차 확인

### 구조화 데이터 검증

- **리치 리절트 테스트(Rich Results Test, 구글 공식/무료)**: 내 페이지가 구글 검색 결과에서 실제로 리치 리절트(별점, FAQ 아코디언 등)로 표시될 수 있는지 확인하는 구글 전용 도구. 구글은 이 도구를 "가장 먼저 써야 할 도구"로 안내.
- **스키마 마크업 밸리데이터(Schema Markup Validator, schema.org 공식/무료)**: 구글이 과거 운영하던 "구조화 데이터 테스트 도구"의 후신. 구글 전용 검증이 아니라 schema.org 명세 전반에 대한 범용 문법 검증에 특화. 즉 "구글에서 예쁘게 나오는가"는 리치 리절트 테스트로, "문법 자체가 맞는가"는 스키마 마크업 밸리데이터로 나눠서 확인하는 것이 정확한 워크플로.
- 출처: [Google Search Central — 구조화 데이터 문서](https://developers.google.com/search/docs/appearance/structured-data), [Google Rich Results Test](https://search.google.com/test/rich-results), schema.org 공식 밸리데이터 안내 페이지

### AI 인용(GEO) 모니터링 도구 — 새로 등장한 카테고리

- 전통적 SEO 순위 추적 도구와 별개로, "내 브랜드/콘텐츠가 ChatGPT·Perplexity·Gemini 등의 답변에 실제로 언급·인용되는가"를 추적하는 전용 카테고리가 2024~2026년 사이 새로 생겨났다.
- **Profound**: 엔터프라이즈급, ChatGPT 쇼핑 노출·키워드별 AI 검색 트렌드 예측에 강점.
- **Scrunch AI, Peec AI**: 대규모 조직 대상 AI 검색 인텔리전스/점유율(share of voice) 리포팅에 특화.
- **Otterly.AI, SE Ranking "Visible"**: 중소 규모 팀 대상 진입 옵션. 월 89유로(2026년 기준)부터 시작해 5개 이상의 AI 플랫폼을 매일 자동 추적, 기술 지식 없이도 설정 가능.
- **세엠러시(Semrush) AI Toolkit**: 기존 SEO 도구 안에서 전통 검색과 생성형 검색 성과를 함께 추적하는 통합형 옵션.
- **참고**: 이 카테고리는 아직 표준화된 측정 방법론이 없다. 도구마다 "인용 빈도"를 계산하는 방식이 달라 절대 수치보다는 "내 도구 안에서의 추세(상승/하락)"로 해석하는 것이 안전하다는 점을 책에서 명시할 것.
- 출처: [TechnologyAdvice — Best AI search monitoring tools for 2026](https://technologyadvice.com/blog/information-technology/ai-software/best-ai-search-monitoring-tools/), [That Marketing Buddy — 29 Best AI Search Visibility Tools](https://thatmarketingbuddy.com/best/ai-search-visibility-tools), [Position Digital — honest reviews](https://www.position.digital/blog/best-ai-visibility-tracking-tools/)

### 한국 특화 도구

- **네이버 서치어드바이저(Search Advisor, 무료)**: 네이버판 서치 콘솔. 사이트 등록, 사이트맵 제출, "사이트 진단"(색인 URL 수, 수집제한 URL, 색인제외 URL, SEO 이슈가 있는 URL 목록), 검색 노출·클릭(CTR) 리포트를 한 곳에서 제공. 2016년 기존 "네이버 웹마스터도구"를 통합·개편해 출범.
- 출처: [네이버 공식 보도자료](https://navercorp.com/media/pressReleasesDetail?seq=30045), 네이버 서치어드바이저 공식 가이드

### 유료 올인원 플랫폼 가격대 (2026년 기준, 참고용 — 변동 가능)

- **에이레프스(Ahrefs)**: Starter $29/월, Lite $129/월, Standard $249/월, Advanced $449/월, Enterprise $1,499/월 (연간 결제 시 약 17% 할인)
- **세엠러시(Semrush)**: Pro $117.33/월(연간 결제 기준), Guru $208.33/월, Business $416.66/월
- 책에서의 서술 원칙: 가격은 "2026년 상반기 기준"이라는 단서를 달고, 실제 결제 전 공식 사이트에서 재확인을 권장하는 문구를 넣을 것 (가격 변동이 매우 잦은 카테고리이기 때문).
- 출처: [That Marketing Buddy — Ahrefs Pricing 2026](https://thatmarketingbuddy.com/pricing/ahrefs), [Ampifire — Semrush Subscription Cost 2026](https://ampifire.com/blog/semrush-subscription-cost-pricing-plans-in-2026/)

## 2. 로드맵 설계에 참고할 실무 프레임 (일반 컨설팅 관행, 특정 출처 종속 아님)

- SEO 업계에서 흔히 쓰이는 "즉시 효과(quick win) vs 구조적 작업" 구분: 기술적 오류 수정(깨진 링크, 인덱싱 차단, 중복 콘텐츠)은 상대적으로 빠르게(수 주) 반영되는 반면, 콘텐츠 권위·백링크·브랜드 신뢰는 6개월 이상 걸리는 누적형 작업이라는 것이 업계 공통된 경험칙.
- Search Engine Land의 "로컬 SEO 90일 스프린트"류 콘텐츠들이 공통으로 제안하는 순서: (1) 현황 추적 체계부터 갖추기 → (2) 핵심 기술적 오류 제거 → (3) 실질적 콘텐츠·페이지 보강 → (4) 리뷰/신뢰 신호 축적. 이 순서 자체는 특정 회사 고유 기법이 아니라 업계 전반의 상식에 가까우므로, 책에서는 특정 출처를 인용하기보다 저자의 정리로 서술.
- GEO 쪽 타임라인 참고치: 퍼플렉시티는 실시간 검색 기반이라 콘텐츠 반영이 2~4주 내로 빠른 편, 챗GPT는 Bing 인덱스에 상당 부분 의존해 6~12주 정도 소요, 구글 AI Overviews는 기존 구글 인덱스를 재사용하는 구조라 2~4주 내 반영된다는 업계 추정이 있음 (정확한 알고리즘은 비공개이므로 "~로 추정된다"는 어조 유지).
- 출처: [Search Engine Land — Local SEO sprints: A 90-day plan for service businesses in 2026](https://searchengineland.com/local-seo-sprints-a-90-day-plan-for-service-businesses-in-2026-469059), [averi.ai 벤치마크](https://www.averi.ai/how-to/chatgpt-vs.-perplexity-vs.-google-ai-mode-the-b2b-saas-citation-benchmarks-report-(2026))

## 3. 검증 가능한 실전 사례 (박스형 케이스 스터디용)

- **구조화 데이터 A/B 테스트 사례**: SEO 테스트 전문 에이전시 SearchPilot(전 CROmetrics/이전 명칭 RankScience 계열, 대형 사이트 대상 통계적으로 통제된 SEO A/B 테스트를 수행하는 것으로 알려진 회사)이 스키마 마크업 추가 효과를 대조군-실험군으로 나눠 측정한 사례가 다수 보고됨. 다만 페이지가 접속 차단(403)되어 세부 수치를 이번 리서치에서 직접 확인하지 못했으므로, 책에서는 "SearchPilot 등 SEO A/B 테스트 전문 기업들이 스키마 마크업 도입 효과를 통제된 실험으로 검증해왔다"는 방법론 소개 수준으로 서술하고 구체적 수치는 아래 Search Engine Journal 사례로 대체.
- **FAQ 스키마 사례(Search Engine Journal 보도)**: FAQ 스키마를 도입한 페이지들이 도입 다음 달 전월 대비 35%, 전년 대비 50% 트래픽 증가를 기록했다는 사례, 한 B2B 헬스케어 서비스 업체는 FAQ 스키마 도입 이후 오가닉 트래픽이 2배로 증가했다는 사례가 소개됨. 출처: [Search Engine Journal — Schema Success Stories](https://www.searchenginejournal.com/schema-success-stories-structured-data-boost-traffic/372734/)
- **e커머스 스키마 사례**: 상품 스키마 도입으로 리치 스니펫이 활성화되며 트래픽이 40% 증가, 상품 페이지 오가닉 트래픽 178% 증가·전환율 34% 개선 사례가 보고됨(2차 마케팅 자료, 특정 업체명 비공개인 경우가 많아 "~로 보고된다"로 서술). 출처: 다수 SEO 에이전시 케이스 스터디 블로그 교차 확인 — 특정 1차 출처 미확인이므로 책에서는 "구체적 수치는 매체·집계 방식에 따라 편차가 있다"는 단서를 명시.
- **네이버 메이트 펠로우십**: `general_notes.md`에 정리된 대로, AI 브리핑 인용 수에 따라 창작자에게 30만~1,000만 원을 지급하는 프로그램 — 국내에서 "GEO형 인센티브"가 실제로 작동하는 유일한 공식 사례이므로 업종별 케이스 스터디 챕터에서 국내 특화 사례로 재인용(Part 4와 교차 참조).
- **BMW.de, JC Penney 사례**: Part 1에서 이미 상세히 다룬 사례이므로, Part 5에서는 "이런 편법의 결말"이라는 맥락으로 짧게만 재언급하고 상세 서술은 반복하지 않음.
- **AI 인용 패턴 데이터(참고용)**: 5WPR "AI Platform Citation Source Index 2026"이 2024년 8월~2026년 4월 사이 발표된 6개 주요 인용 연구를 종합해 6억 8천만 건 이상의 인용을 분석 → 챗GPT와 퍼플렉시티 양쪽에서 동시에 인용되는 도메인은 전체의 11%에 불과, 챗GPT는 위키피디아 47.9%, 퍼플렉시티는 레딧 46.7%에 크게 의존한다는 결과. 엔진마다 소스 선택 방식이 다르다는 Part 3의 논지를 뒷받침하는 최신 데이터로 활용 가능.
- 출처: [PR Newswire — 5W AI Platform Citation Source Index 2026](https://www.prnewswire.com/news-releases/5w-releases-ai-platform-citation-source-index-2026-the-50-websites-that-now-decide-what-brands-are-visible-inside-chatgpt-claude-perplexity-gemini-and-google-ai-overviews-302759804.html)

## 4. 자주 하는 실수와 오해 — 구글 공식 입장 기반

- **키워드 밀도(keyword density)는 랭킹 요인이 아니다**: 존 뮬러(Google Search Advocate)가 반복적으로 "특정 비율로 키워드를 넣어야 한다는 규칙은 없다"고 공식 언급.
- **최소 글자 수 요건은 없다**: "몇 단어 이상 써야 순위가 오른다"는 통념도 뮬러가 여러 차례 부정 — 검색 의도에 정확히 부합하면 50단어짜리 페이지도 1위가 가능하다는 취지의 발언.
- **메타 키워드 태그는 2009년부터 사용되지 않음**: 구글, 빙 모두 이 태그를 랭킹에 반영하지 않음(오래된 통념이지만 여전히 국내 일부 콘텐츠에서 반복됨).
- **백링크는 "개수"가 아니라 "질"**: 2024년 8월 존 뮬러가 "구글의 누구도 블로그 글의 링크 개수나 단어 수를 세지 않는다"고 언급. Part 1의 JC Penney 사례와 직결.
- **SEO 진단 도구의 "점수"는 순위를 보장하지 않음**: 각종 SEO 툴의 자체 점수(스코어)는 도구 자체 기준일 뿐 구글 랭킹과 직접적인 인과관계가 없다는 점을 뮬러가 지적 — "점수가 랭킹을 결정한다면 모두가 만점을 받아 경쟁 자체가 사라졌을 것"이라는 취지.
- **구글이 구조화 데이터(스키마)를 없애는 것이 아니다**: 2026년 초 구글의 한 개발자 블로그 글이 모호하게 해석되며 "구글이 스키마를 폐기한다"는 소문이 돌았으나, 뮬러가 공식적으로 부정. 다만 스키마 관련 세부 정책은 계속 조정 중이라는 점은 인정.
- 출처: 존 뮬러 관련 다수 2026년 보도 종합([StanVentures](https://www.stanventures.com/news/google-john-mueller-schema-update-2026-5719/), [PPC Land — "digital mulch" 발언](https://ppc.land/googles-john-mueller-calls-seo-content-digital-mulch/), [Webspero — Top 40 SEO Myths](https://www.webspero.com/blog/top-seo-myths-john-mueller-insights-on-common-misconceptions/))
- **GEO 관련 흔한 오해**: "llms.txt만 만들면 AI가 인용해준다"는 오해 — `general_notes.md`에 정리된 대로 채택률 10%대, 실제 AI 봇의 llms.txt 요청 빈도는 극히 낮음(90일간 5억 건 방문 중 408건). 2026년 상반기 후속 조사에서도 상위 1,000개 사이트 중 8.7%만 보유, "llms.txt 보유 여부와 AI 인용 빈도 사이 상관관계 없음"이라는 결론이 반복 확인됨. Part 5 체크리스트/오해 챕터에서 이 점을 명확히 짚을 것.
- 출처: [Rankability — LLMS.txt Adoption 2026](https://www.rankability.com/data/llms-txt-adoption/), [PPC Land — llms.txt adoption rises 8.8x but 97% of files get zero AI requests](https://ppc.land/llms-txt-adoption-rises-8-8x-but-97-of-files-get-zero-ai-requests/)

## 5. 자가진단 체크리스트 설계 원칙

- Part 1(3대 축), Part 2(E-E-A-T·Core Web Vitals·구조화 데이터), Part 3(GEO 체크리스트 미리보기), Part 4(이중 최적화)에서 이미 설명한 개념들을 실제로 "우리 사이트는 지금 몇 점인가"로 자가 진단할 수 있는 형태로 재구성하는 것이 Part 5, 1장의 역할. 새로운 개념을 도입하기보다 앞선 Part들의 체크리스트를 종합·구조화하는 데 집중.
- 부록의 "체크리스트 요약본"과 내용이 겹치므로, Part 5에서는 "왜 이 항목이 중요한지" 설명을 포함한 전체 버전으로, 부록에서는 설명 없이 압축된 실행용 버전으로 역할을 나눌 것(향후 부록 집필 시 참고).
