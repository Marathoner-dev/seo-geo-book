# Part 5 리서치 노트 — 실전 적용 가이드

> 이 파일은 Part 5(실전 적용 가이드)에서 사용할 도구·로드맵·사례 자료를 정리한다. 공통 통계는 `research/general_notes.md`, 알고리즘·GEO 원리 관련 근거는 `research/part2_notes.md`, `research/part3_notes.md` 참고.

## 1. 자가진단 체크리스트에 쓸 진단 도구 (모두 무료·공식)

- **구글 서치 콘솔(Google Search Console)**: 색인 생성 상태, 모바일 사용성, Core Web Vitals 리포트, 검색어별 노출/클릭 데이터 제공. 2026년 6월 3일부터 **생성형 AI 성과 리포트(Search Generative AI performance report)**를 신설해 AI Overviews·AI Mode·Discover의 생성형 AI 노출(impression) 데이터를 페이지·국가·기기·날짜별로 제공하기 시작. 단, 클릭수·CTR·평균 게재순위·검색어별 데이터는 아직 미제공이며, 2026년 6월 기준 영국(UK) 소재 사이트 일부에 우선 롤아웃 중(전 세계 확대 일정 미정), 데이터는 2026년 5월 18일부터 소급 제공. 사이트가 AI 기능 노출에서 완전히 빠지고 싶다면 옵트아웃 토글도 함께 제공됨. 출처: [Google Search Central 공식 블로그(2026.6.3)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [Brodie Clark Consulting 프리뷰 분석](https://brodieclark.com/preview-ai-report-gsc/)
- **PageSpeed Insights**: 구글의 실사용자 데이터(CrUX)와 실험실 데이터를 함께 제공하는 Core Web Vitals(LCP/INP/CLS) 무료 진단 도구(Part 2 3장 참고).
- **Rich Results Test**(search.google.com/test/rich-results): 페이지의 구조화 데이터가 구글이 지원하는 약 30종의 리치 리절트 자격을 충족하는지 확인하는 구글 공식 도구. URL과 코드 스니펫 테스트를 모두 지원.
- **Schema Markup Validator**(validator.schema.org): 예전 "Structured Data Testing Tool"에서 구글 전용 검증 기능이 빠지고 별도 도메인으로 이전된 도구. schema.org 전체 어휘(800종 이상) 기준의 범용 마크업 문법 검증에 특화. 실무 워크플로 권장 조합: Rich Results Test(리치 리절트 자격 확인) → Schema Markup Validator(문법 검증) → 서치 콘솔(실제 색인 반영 확인)의 3단계. 출처: [Google Search Central: Schema markup 문서](https://developers.google.com/search/docs/appearance/structured-data), [schemavalidator.org 가이드](https://schemavalidator.org/guides/structured-data-testing-tool)
- **Screaming Frog SEO Spider**(무료 버전): 데스크톱 설치형 크롤러. 무료 버전은 500 URL까지 크롤링 가능해 소규모 사이트의 상태 코드, 캐노니컬, hreflang, 구조화 데이터, 크롤 깊이 점검에 충분. 유료 라이선스는 연 199파운드(약 25만 원) 수준으로 알려짐.
- **네이버 서치어드바이저(Naver Search Advisor)**: 네이버 공식 무료 웹마스터 도구. ① 사이트 등록(HTML 파일 업로드 또는 `<head>` 태그 삽입으로 소유 확인) ② 사이트맵/RSS 제출 ③ 사이트 진단(SEO 이슈 점검) ④ 검색 노출 현황 확인 기능 제공. 등록 후 네이버 크롤러(Yeti)가 실제로 수집을 시작하기까지 통상 1~4주 소요된다고 안내됨. 출처: [gobooki.net 서치어드바이저 사용법](https://gobooki.net/%EB%84%A4%EC%9D%B4%EB%B2%84-%EC%84%9C%EC%B9%98%EC%96%B4%EB%93%9C%EB%B0%94%EC%9D%B4%EC%A0%80-%EC%82%AC%EC%9A%A9%EB%B2%95/), [webdot.co.kr 등록 가이드](https://webdot.co.kr/guide/%EB%84%A4%EC%9D%B4%EB%B2%84-%EC%84%9C%EC%B9%98%EC%96%B4%EB%93%9C%EB%B0%94%EC%9D%B4%EC%A0%80-%EB%93%B1%EB%A1%9D-%EB%B0%A9%EB%B2%95-%EB%8B%A8%EA%B3%84%EB%B3%84-%EA%B0%80%EC%9D%B4%EB%93%9C)

## 2. 유료 SEO 도구 (키워드·백링크·경쟁사 분석)

| 도구 | 성격 | 2026년 기준 월 요금(보고 기준, 변동 가능) |
|---|---|---|
| Ahrefs | 백링크 데이터·콘텐츠 분석 강점 | Lite $129 / Standard $249 / Advanced $499 |
| Semrush | 키워드 리서치·PPC 통합 강점 | Pro $139.95 / Guru $249.95 / Business $499.95 |
| Screaming Frog | 기술적 크롤링 특화, 데스크톱형 | 연 199파운드(약 25만 원, 무료 버전은 500 URL 한도) |

주의: 위 요금은 여러 SEO 마케팅 블로그가 2026년 기준으로 보고한 수치를 정리한 것으로, 도구사의 공식 가격 정책 변경에 따라 실시간으로 달라질 수 있다. 책에는 "~로 보고된다" 형태로 서술하고 반드시 공식 사이트에서 최신 요금을 확인하도록 안내. 출처: [netpartners.marketing SEO 감사 도구 비교](https://netpartners.marketing/seo-audit-tools-2026-ahrefs-semrush-screaming-frog-sitebulb-comparison/)

## 3. AI 인용(GEO) 모니터링 도구 — 2026년 신흥 카테고리

전통적 SEO 순위 추적 도구와 달리, "우리 콘텐츠가 ChatGPT·Perplexity·Gemini·구글 AI Overviews의 답변에 실제로 인용되는가"를 추적하는 전용 카테고리가 2025~2026년 사이 빠르게 성장했다. 아직 업계 표준이 정착되지 않은 신생 분야이므로, 아래 정보는 "현재 시장에 이런 도구들이 있다"는 스냅샷으로 받아들이고 실제 도입 전 각 사의 최신 요금·기능을 직접 확인할 것을 권장한다.

| 도구 | 포지셔닝 | 보고된 요금(2026년 기준, 변동 가능) |
|---|---|---|
| Profound | 엔터프라이즈급, 가장 포괄적인 커버리지 | 진입 요금 약 $399~499/월, 엔터프라이즈는 월 $2,000~5,000+ |
| Peec AI | 중견기업 대상, 전 플랜 무제한 시트 | 스타터 약 €89/월(프롬프트 25~900개 추적 등급별 차등), Pro 약 $212/월 |
| Otterly | 소규모/1인 운영자 대상 진입형 | 라이트 플랜 약 $25~29/월(프롬프트 15개, 구글 AI Overviews·ChatGPT·Perplexity·Copilot 일일 추적), Standard $189/월, Premium $489/월 |
| Rankscale / Rankshift | 예산 절약형, 엔진 커버리지는 넓음 | 약 €20/월부터 |
| ZipTie | URL·쿼리·플랫폼별 세분화된 GEO 데이터 분석에 특화 | 별도 문의 |

출처: [Surmado "Best AI Visibility Tools 2026"](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [Zapier "8 best AI visibility tools"](https://zapier.com/blog/best-ai-visibility-tool/), [Otterly 블로그 자체 도구 비교](https://otterly.ai/blog/10-best-ai-search-monitoring-and-llm-monitoring-solutions/), [Discovered Labs "Profound vs Peec vs Otterly"](https://discoveredlabs.com/blog/profound-vs-peec-vs-otterly-which-ai-visibility-platform-should-you-buy)

### 왜 이런 모니터링이 필요한가 — "인용 사이트는 매달 바뀐다"

Profound의 자체 리서치에 따르면 AI 엔진이 인용하는 도메인은 매달 상당 부분 교체된다고 보고된다: **구글 AI Overviews 59.3%, ChatGPT 54.1%, Microsoft Copilot 53.4%, Perplexity 40.5%**의 "인용 도메인 교체율(citation drift)"이 관찰됐다는 것이다. 이는 GEO가 "한 번 잘 해두면 끝"이 아니라 SEO의 순위 변동성보다 훨씬 빠르게, 지속적으로 모니터링해야 하는 영역이라는 실무적 시사점을 준다. 다만 이 수치는 Profound(모니터링 도구 판매사)가 자체 발표한 것으로, 독립적인 제3자 검증 자료는 확인되지 않았다는 점을 밝혀야 한다. 출처: [Discovered Labs 인용](https://discoveredlabs.com/blog/profound-vs-peec-vs-otterly-which-ai-visibility-platform-should-you-buy)

## 4. llms.txt 실무 도구

- llms.txt 생성·검증을 지원하는 웹 도구들이 2025~2026년 사이 다수 등장(Context.dev, Firecrawl, Mintlify, LLMs.txt Checker 등). 검증기는 파일 구조·필수 섹션 누락·문법 오류를 점검해 점수로 알려주는 방식이 일반적.
- 다만 이번 리서치에서 확인한 여러 2차 자료는 공통적으로 "llms.txt가 AI 검색 순위에 미치는 측정 가능한 효과는 2026년 현재까지 확인되지 않았다"고 지적한다. 실질적 효과는 AI 코딩 어시스턴트·에이전트에게 깔끔한 문서를 제공하는 용도에서 더 뚜렷하다는 평가. 이는 `general_notes.md`에 정리된 "10.13% 채택률, 구글의 비지지 입장"과 같은 맥락 — Part 3 5장, Part 5 3장에서 일관되게 "필수는 아니고 손해 없는 보조 수단" 톤 유지. 출처: [context.dev "Best llms.txt Generator Tools"](https://www.context.dev/blog/best-llms-txt-generator-tools-2026)

## 5. 단계별 로드맵 구성 근거

업계 다수의 2026년 SEO 전략 가이드가 공통적으로 제안하는 단계 구분은 다음과 같다(여러 마케팅 자료를 교차 확인해 이 책의 로드맵 구조로 재구성):

- **1개월 차**: 실행보다 진단이 우선. 기술적 SEO는 "그 자체로 순위를 만들지는 않지만, 방치하면 다른 모든 투자의 상한선을 낮춘다"는 표현이 여러 자료에서 공통적으로 등장 — Part 5 2장의 핵심 문장으로 채택.
- **콘텐츠 우선순위**: "AI가 확신을 갖고 인용할 수 있는 콘텐츠"가 2026년 콘텐츠 전략의 핵심 기준으로 반복 언급됨 — 명확한 결론을 앞세우고, 논리적 정보 구조를 갖추고, 실제 전문성을 담을 것.
- **백링크 전략**: 2026년 기준 "깨진 링크/미링크 언급 회수(broken-link & unlinked-mention reclamation)"가 가장 리스크가 낮고 품질이 높은 링크 확보 방법으로 권장됨. 반대로 링크 매매·PBN·상호링크 스킴은 명확히 피해야 할 방법으로 반복 경고됨(Part 1의 JC Penney 사례와 직결).
- 출처: [SEO Sherpa "SEO 90-Day Plan"](https://seosherpa.com/seo-90-day-plan/), [growth-engines.com "2026 SEO Roadmap"](https://growth-engines.com/insights/branding/the-2026-seo-roadmap-mastering-the-4-layer-framework-for-modern-visibility), [tarungehani.com "SEO Roadmap"](https://tarungehani.com/seo-guide/seo-roadmap/)

## 6. 업종별 케이스 스터디에 쓸 실제(문서화된) 사례

Part 4의 케이스는 가상의 인물(A씨, B씨, C사)로 구성했으나, Part 5는 실제 공개된 사례·연구를 활용한다. 아래 사례들은 모두 사례 제공처(에이전시·도구사) 자신의 블로그/보고서에서 나온 것으로, **제3자 독립 검증을 거치지 않은 자기 보고 수치**라는 점을 책에서 반드시 명시해야 한다.

- **구조화 데이터 대조 실험(2025년 9월)**: 콘텐츠와 키워드 난이도가 동일한 3개 페이지를 만들어 유일한 변수로 JSON-LD 스키마 마크업 적용 여부만 바꾼 실험. 스키마를 제대로 적용한 페이지만 구글 AI Overviews에 노출되었고, 오가닉 순위도 3위로 가장 높았다는 결과가 보고됨. 표본이 3개 페이지로 매우 작은 통제 실험이라는 한계를 명시해야 함.
- **신규 도메인 성장 사례(2025년 9월~2026년 3월)**: 영국의 한 골프 의류 쇼핑몰이 출시 초기부터 구조화 데이터를 갖춘 결과, 6개월 만에 노출수 66.8만 회, 클릭 6,795회, 평균 게재순위 4.5, 노출수 성장률 +5,329%를 기록했고 영국 골프 의류 관련 검색에서 구글 AI Overviews 인용도 확인됐다고 보고됨.
- **Ahrefs의 브랜드 언급-AI 인용 상관관계 연구**: Ahrefs가 자사 데이터로 76만 개(원문 표현에 따라 7,600만 건의 AI Overviews로 언급되기도 함 — 표본 규모 표기가 자료마다 다소 엇갈려 "대규모 표본"으로만 서술 권장) 브랜드/AI Overviews를 분석한 결과, 브랜드의 웹상 언급량이 백링크보다 AI Overviews 노출과 3배 더 강하게 상관된다고 발표(상관계수 브랜드 언급 0.664 vs 백링크 0.218). 웹상 언급량 상위 25% 브랜드는 그다음 25% 구간보다 AI Overviews 인용이 10배 많았다고 보고됨. 이는 Part 3에서 다룬 "외부 출처 인용"(GEO 원 논문의 +115% 효과)과 결이 통하는 발견 — "제3자가 우리 브랜드를 언급하게 만드는 활동"이 GEO에서도 유효한 자산이라는 시사점.
- **제3자 매체 배포 실험**: Stacker와 Scrunch가 5개 주요 LLM을 대상으로 진행한 대조 실험에서, 콘텐츠를 제3자 뉴스 매체를 통해 배포했을 때 AI 검색 가시성이 중앙값 기준 +239%(최대 +325%) 상승했다고 보고됨.
- **B2B SaaS GEO 프로그램 사례**: 한 중견 B2B SaaS 기업이 인용에 최적화된 페이지 구성, 엔티티 중심 콘텐츠 구조, 권위 신호 강화를 결합한 GEO 프로그램을 통해 90일 만에 AI 인용이 340% 증가했다고 보고됨.
- 출처: [glorywebs.com SEO 성공 사례 모음](https://www.glorywebs.com/blog/seo-success-stories-and-case-studies), [gwcontent.com 구조화 데이터 사례](https://www.gwcontent.com/blogs/news/structured-data-for-seo), [ziptie.dev "원 리서치가 AI 인용을 더 얻는 이유"](https://ziptie.dev/blog/how-original-research-wins-ai-citations/), [launchmind.io GEO 사례](https://launchmind.io/en/blog/geo-case-study-how-a-saas-company-increased-ai-citations-by-340-real-results-mk0vglmn/), Ahrefs 브랜드 언급 연구(2차 인용, 원문 [ahrefs.com/blog/geo-generative-engine-optimization](https://ahrefs.com/blog/geo-generative-engine-optimization/) 접속 제한으로 2차 자료로 교차 확인)

## 7. 자주 하는 실수와 오해 — 2026년 반복 지적되는 항목

- "AI 검색이 뜨니 SEO는 이제 안 해도 된다"는 오해가 2026년 가장 흔하게 지적되는 오해. AI 검색 자체가 전통 SEO의 기술적 기반(크롤링·인덱싱 가능성, E-E-A-T) 위에서 작동하기 때문에 "AI 검색이 SEO를 대체하는 것이 아니라 SEO 위에 얹히는 것"이라는 표현이 여러 자료에서 공통적으로 등장.
- "키워드는 이제 의미 없다"는 오해: 키워드 자체보다 엔티티·의도·페르소나 중심으로 진화했을 뿐, 검색엔진이 콘텐츠 주제를 이해하는 신호로서 키워드는 여전히 유효.
- "SEO는 즉각 효과가 난다"는 오해: 의미 있는 성과는 통상 수개월 단위로 나타난다는 것이 업계 공통 관찰(정확한 개월 수는 사이트·경쟁 강도별로 편차가 크므로 책에서는 "몇 주가 아니라 몇 달"이라는 정성적 표현만 사용).
- "한 번 최적화하면 끝난다"는 오해: 지속적인 모니터링·테스트·개선이 필요(6장의 "인용 도메인 교체율" 데이터와 직결).
- "권위는 블로그 하나, 언론 노출 한 번으로 만들어진다"는 오해: 권위는 여러 채널에 걸쳐 반복적으로 형성되는 "패턴"에 가깝다는 표현이 여러 자료에서 강조됨.
- 출처: [Pod Digital "10 SEO & AI Myths Debunked for 2026"](https://www.poddigital.co.uk/digital-marketing-news/the-most-popular-seo-myths-you-should-ignore/), [Forbes Council "The Biggest Mistake Companies Make With AI Search"](https://www.forbes.com/councils/forbesbusinesscouncil/2026/03/09/the-biggest-mistake-companies-make-with-ai-search-is-treating-it-like-seo/), [Sureoak "Common SEO Myths"](https://sureoak.com/insights/seo-myths)

## 8. 리서치 시 유의사항 (Part 5 적용)

1. 이번 Part에서 다루는 도구 요금·플랜은 변동성이 매우 크다(특히 신생 카테고리인 AI 인용 모니터링 도구). 모든 가격 정보는 "~로 보고된다"는 인용 형태로 서술하고, 반드시 "정확한 최신 요금은 각 도구의 공식 홈페이지에서 확인하라"는 안내 문구를 포함한다.
2. 6절의 사례들은 모두 에이전시·도구사의 자체 보고 자료이며 독립적 검증이 없다는 점을 케이스 스터디 챕터 서두에서 먼저 밝히고 시작한다(Part 4의 "국내 GEO 성공 사례를 읽는 법" 박스와 같은 톤 유지).
3. 로드맵의 "몇 개월 안에 효과가 난다"는 서술은 확정적 약속이 아니라 업계 일반적 관찰이라는 점을 분명히 한다.
