# Part 5 리서치 노트 — 실전 적용 가이드

> `research/general_notes.md`, `research/part1~4_notes.md`에 이미 정리된 통계·사례는 반복하지 않고, Part 5 집필에 필요한 도구·체크리스트·실무 정보만 보강한다.

## 1. 무료 SEO 진단 도구 3종 — 구글/빙 공식 도구

- **Google Search Console(GSC)**: 구글이 제공하는 완전 무료 웹마스터 도구. 검색 노출수·클릭수·평균 순위를 실제 데이터로 제공한다는 점이 타사 추정치 기반 도구와의 결정적 차이. 색인 생성 상태, Core Web Vitals 현장 데이터(Part 2에서 다룬 LCP/INP/CLS), 수동 조치 여부도 확인 가능.
- **PageSpeed Insights**: 구글의 무료 속도·성능 진단 도구. 모바일·데스크톱 100점 만점 점수를 제공하며, 실제 크롬 이용자 트래픽에서 수집한 필드 데이터(CrUX)를 기반으로 하므로 Search Console의 Core Web Vitals 보고서와 같은 원천 데이터를 사용.
- **Bing Webmaster Tools**: 마이크로소프트의 무료 웹마스터 도구. 색인 현황, 키워드 성과, 크롤링 진단, URL 검사, robots.txt 테스트 등을 지원. Part 3에서 다룬 것처럼 ChatGPT(빙 인덱스 기반)와 Copilot(빙 인덱스 기반)이 빙 검색 인프라를 활용하므로, 2026년 현재는 빙 웹마스터 도구 등록 자체가 "AI 검색 노출 준비"의 일부로 재조명되고 있음.
- 실무 팁: Ahrefs 등 유료 도구도 사이트 소유권을 인증해두면 무료 크레딧(Site Audit 등)을 일부 제공하는 경우가 있어, 첫 진단은 "구글+빙 공식 도구 등록"부터 시작하는 것이 일반적으로 권장됨.
- 출처: [Google Search Console](https://search.google.com/search-console), [PageSpeed Insights](https://pagespeed.web.dev/), [Bing Webmaster Tools 공식 블로그](https://blogs.bing.com/webmaster/), 2026년 무료 SEO 도구 비교 2차 자료(marketermilk.com, technovapartners.com 등)

## 2. 구조화 데이터 검증 도구

- **Google Rich Results Test**: 구글이 제공하는 공식 무료 검증 도구. URL 또는 HTML 코드를 입력하면 리치 결과(별점, FAQ, 상품 정보 등) 노출 가능 여부와 오류를 확인. Part 2에서 다룬 Schema.org 마크업이 실제로 유효한지 확인하는 1차 관문.
- **Schema Markup Validator(schema.org 공식/Merkle 등)**: schema.org 자체 검증 도구 외에, Merkle(에이전시)이 만든 무료 JSON-LD 생성기가 널리 쓰임 — 회원가입 없이 기사·상품·이벤트·지역 비즈니스 등 스키마를 폼 입력만으로 생성하고 Rich Results Test로 바로 검증 연동. 다만 복잡한 스키마 유형이나 대량 생성에는 한계가 있다는 평가.
- **네이버 서치어드바이저**: 네이버가 제공하는 공식 무료 웹마스터 도구(Part 4에서 다룬 구조화 데이터 스키마 지원 종류 참고). 사이트 등록·소유확인(HTML 파일 업로드 또는 메타 태그 방식) 후 사이트맵/RSS 제출, 수집 현황 확인, 구조화 데이터 검증 기능을 제공. 구글 Search Console의 네이버판이라고 이해하면 됨.
- 실무 팁: 구조화 데이터는 "한 번 만들고 끝"이 아니라 사이트 개편 때마다 깨지기 쉬우므로, 정기적으로(예: 분기별) Rich Results Test로 재검증하는 루틴을 권장.
- 출처: [Google Rich Results Test](https://search.google.com/test/rich-results), [Merkle Schema Markup Generator](https://technicalseo.com/tools/schema-markup-generator/), [네이버 서치어드바이저 사용법 2차 자료](https://gobooki.net/), [weekerp.com 네이버 서치어드바이저 가이드](https://weekerp.com/ko/blog/naver-search-advisor-setup)

## 3. 유료 올인원 SEO 도구 — Ahrefs vs Semrush (2026년 기준)

| 항목 | Ahrefs | Semrush |
|---|---|---|
| 대표 강점 | 백링크 데이터 신선도·경쟁사 백링크 분석 | 올인원(SEO+PPC+콘텐츠+로컬+AI 검색 가시성) |
| 최저 요금제(월, 연간 결제 기준) | Lite $99/월 | Pro $139.95/월(연간가 기준 환산 시 더 저렴) |
| 키워드 데이터 규모(2차 자료 기준) | 약 288억 개 | 약 278억 개 |
| 백링크 데이터 규모(2차 자료 기준) | 약 42조 개 | 약 43조 개 |
| AI 검색 가시성 기능 | 별도 제품군으로 확장 중 | AI Toolkit으로 통합 제공(아래 4번 참고) |

- 2026년 시점 두 도구 모두 무료 체험판이 제한적(참고: Ahrefs는 2026년 기준 공개 무료 체험 없이 7일 환불 정책만 제공한다는 보도도 있음 — 도구별 정책은 자주 바뀌므로 구매 전 공식 페이지 재확인 권장)는 점에 유의.
- 책에서의 서술 원칙: 두 도구 중 어느 하나가 "정답"이 아니라, 사업 단계(막 시작한 소상공인 vs 어느 정도 예산이 있는 중소기업)에 따라 "무료 도구만으로 충분한 단계"와 "유료 도구가 필요한 단계"를 구분해서 안내.
- 출처: 2026년 Ahrefs/Semrush 가격 비교 2차 자료 다수(truescho.com, demandsage.com, brightseotools.com 등) — 가격은 변동이 잦으므로 "2026년 상반기 기준"으로 명시하고 공식 페이지 링크 안내.

## 4. AI 인용(GEO) 모니터링 도구 — 신생 카테고리

- 이 카테고리는 "AEO(Answer Engine Optimization)/GEO 가시성 추적 도구"로 불리며, 2024~2025년 사이 새로 생긴 신생 시장. Part 3에서 다룬 "AI가 우리 콘텐츠를 실제로 인용하는지" 확인이 핵심 기능.
- **Profound**: 현재 카테고리 리더로 꼽히는 엔터프라이즈급 도구. ChatGPT, Perplexity, Claude, Gemini, Grok, Copilot, Meta AI, DeepSeek, AI Overviews 등 8개 엔진을 추적한다고 소개됨(2026년 2월 9,600만 달러 투자 유치 보도). 2026년 5월 기준 공개 요금제를 없애고 맞춤형 기업 견적으로 전환했다는 보도도 있어, 소규모 사업자에게는 진입 장벽이 높은 편.
- **Otterly.AI**: 상대적으로 저렴한 진입점(월 29달러 수준으로 소개)으로, 소규모 팀이 우선 시도해볼 만한 도구로 자주 언급됨.
- **Peec AI**: 중간 규모 시장을 겨냥한 도구(월 85유로 수준으로 소개)로, Otterly와 Profound 사이의 대안으로 소개되는 경우가 많음.
- **Semrush AI Toolkit**: 이미 Semrush를 쓰고 있다면 별도 신규 도구 도입 없이 AI 검색 가시성(AI 언급 점유율, 경쟁사 대비 노출 추이 등)을 함께 확인할 수 있는 확장 기능으로 소개됨.
- ⚠️ 유의: 이 카테고리는 스타트업 다수가 경쟁 중인 초기 시장으로, 특정 업체의 "정확도"나 "커버리지" 주장은 검증되지 않은 자체 홍보인 경우가 많음. 책에서는 특정 브랜드를 추천하기보다 "이런 유형의 도구가 존재하고, 무엇을 측정하는지"를 설명하는 데 집중하고, 가격·순위는 "~로 소개된다" 형태로 서술.
- **국내 상황**: 2026년 시점 한국어 특화 AI 인용 모니터링 도구는 아직 초기 단계. 부산 소재 업체가 국내 최초 'K-GEO' 진단 도구를 표방하며 ChatGPT·퍼플렉시티·제미나이·그록·클로드 5개 글로벌 엔진 노출을 측정하고 네이버 AI 브리핑은 별도 베타로 관측한다고 소개하는 등, 국내 GEO 대행사들이 자체 도구를 만들어 서비스하는 초기 단계. 이런 국내 도구들의 측정 방법론은 대부분 비공개이므로, Part 4에서 다룬 "국내 GEO 사례 신뢰성 주의"와 동일한 원칙 적용.
- 출처: [Surmado(Profound vs Peec vs Otterly)](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [Discovered Labs 비교](https://discoveredlabs.com/blog/profound-vs-peec-vs-otterly-which-ai-visibility-platform-should-you-buy), [Frase.io AI 가시성 도구 목록](https://www.frase.io/blog/the-10-best-ai-visibility-tools-in-2026), [HubSpot AEO 소프트웨어](https://www.hubspot.com/products/aeo/best-aeo-software), [idearabbit.co.kr 국내 GEO 업체 비교](https://idearabbit.co.kr/geo-aeo-%EB%B0%A9%EB%B2%95/korea-geo-agency-comparison-2026/), [elifunt.kr GEO 도구 리뷰](https://elifunt.kr/en/blog/geo-ai-visibility-tools-review/)

## 5. 무료로 AI 유입 트래픽을 직접 확인하는 법 — GA4 활용

- **GA4 기본 채널 그룹의 "AI 어시스턴트" 채널(2026.5.13 신설)**: 구글이 2026년 5월 13일 GA4 기본 채널 그룹에 AI 어시스턴트 채널을 신설. 유입 리퍼러가 ChatGPT·Gemini·Claude 도메인과 일치하면 자동으로 `medium: ai-assistant`로 태깅되어 별도 채널로 집계됨. 다만 Perplexity·Copilot은 이 기본 채널에 아직 포함되지 않아 '추천(Referral)' 항목에 묻혀 보임.
- **커스텀 채널 그룹(정규식) 활용**: GA4 관리 화면에서 채널 그룹을 새로 만들고, 소스 조건에 `(perplexity\.ai|chatgpt\.com|gemini\.google\.com|...)` 같은 정규식을 적용해 AI 도구별 유입을 더 세밀하게 분리하는 방법 — 무료로 가능하나 약간의 기술적 설정 필요.
- **간단 확인법**: '획득 → 트래픽 획득' 보고서에서 기본 측정기준을 '세션 소스/매체'로 바꾸고 "chatgpt" 등으로 검색하면 개별 유입을 바로 확인 가능.
- **한계**: 무료 버전 ChatGPT 이용자는 리퍼러 정보를 전송하지 않는 경우가 많고, AI 유입 세션의 **35~70%가 리퍼러 정보 없이 "직접 유입(Direct)"으로 잡힌다**는 관찰이 있어 GA4만으로는 AI 유입을 완전히 포착하기 어렵다는 점을 반드시 함께 안내해야 함 — 이는 위 4번 유료 모니터링 도구가 별도로 존재하는 이유이기도 함.
- 책에서의 시사점: "우리 사이트가 AI 검색에 얼마나 인용되는지"는 (1) 직접 여러 AI 엔진에 우리 브랜드·주제 관련 질문을 던져보고 답변을 확인하는 수동 방식, (2) GA4로 무료로 유입 추이를 대략 파악하는 방식, (3) 유료 전문 도구로 정밀 추적하는 방식, 3단계로 나눠 사업 규모에 맞게 선택하도록 안내.
- 출처: [Rankshift GA4 ChatGPT 추적 가이드](https://www.rankshift.ai/blog/how-to-track-chatgpt-referrals-in-ga4/), [Rankshift GA4 Perplexity 추적 가이드](https://www.rankshift.ai/blog/how-to-track-perplexity-referrals-in-ga4/), [Discovered Labs GA4 AI 트래픽](https://discoveredlabs.com/blog/how-to-track-chatgpt-perplexity-and-ai-overviews-traffic-in-ga4-without-guessing)

## 6. 기술적 SEO 크롤러 — Screaming Frog

- 웹사이트 전체를 크롤링해 깨진 링크, 중복 타이틀, 메타 디스크립션 누락, 리다이렉트 체인 등을 진단하는 대표적인 기술적 SEO 도구.
- **무료 버전**: 크롤당 500 URL 제한, 크롤 저장 불가, 고급 설정·JavaScript 렌더링·예약 크롤링·API 연동 불가 — 소규모 사이트 1회성 점검에는 무료로도 충분.
- **유료 라이선스**: 연 259달러(약 199파운드) 단일 라이선스로 URL 제한이 사실상 사라지고(장비 성능이 한계), Google Analytics·Search Console 연동, 커스텀 추출 등 28개 이상 기능 해제.
- 실무 팁: 사이트 규모가 500페이지 미만인 대부분의 소상공인·중소기업은 무료 버전만으로 정기 점검이 가능.
- 출처: [Screaming Frog 공식 가격 페이지](https://www.screamingfrog.co.uk/seo-spider/pricing/), 2026년 가격 비교 2차 자료(thatmarketingbuddy.com, costbench.com 등)

## 7. 자주 반복되는 SEO 오해 — 팩트체크

- **키워드 밀도(keyword density) 신화**: 키워드를 특정 비율로 반복해야 순위가 오른다는 통념은 사실이 아님. 구글 공식 대변인 존 뮬러(John Mueller)가 "키워드 밀도는 구글이 보지 않는 지표"라고 명시적으로 밝힌 바 있음. 자연스럽게 쓰되 제목·H1·도입부에 핵심 키워드를 배치하고, 주제를 충실히 다루는 것이 더 중요.
- **메타 키워드 태그**: `<meta name="keywords">`가 검색 순위에 영향을 준다는 통념도 오해 — 구글은 2009년에 이미 이 태그 사용을 중단했다고 공식 발표.
- **완전일치 도메인(EMD)의 순위 우위**: 키워드와 완전히 일치하는 도메인을 사면 자동으로 순위가 오른다는 통념 — 2012년 구글의 EMD 업데이트가 오히려 이런 얕은 콘텐츠의 완전일치 도메인 사이트들을 타깃으로 순위를 낮췄음(Part 2의 알고리즘 업데이트 연표와 연결 가능).
- **구글 샌드박스**: 신생 사이트를 3~6개월간 의도적으로 노출 억제한다는 통념 — 구글이 공식적으로 확인한 적 없는 업계 속설.
- 2026년 시점 업계 공통 관찰: 결국 순위가 잘 오르는 사이트는 "주제 전문성(topical authority)을 쌓고, AI 엔진이 인용하기 쉽게 콘텐츠를 구조화하고, 일반 크롤러와 AI 크롤러 양쪽에 기술적 SEO를 탄탄히 갖춘" 사이트라는 방향으로 업계 논조가 수렴하는 중.
- 출처: [seo.com SEO 신화 정리](https://www.seo.com/blog/seo-myths/), [technologywisdom.com 2026 SEO 신화](https://technologywisdom.com/seo-myths-in-2026/), [adhurl.com 9가지 SEO 신화](https://www.adhurl.com/9-common-seo-myths-that-are-hurting-your-google-rankings-in-2026/)

## 리서치 시 유의사항 (Part 5 추가분)

1. 이 Part는 다른 Part보다 "도구·가격" 정보가 많아 시간이 지나면 가장 빨리 낡는 부분 — 본문에 "2026년 상반기 기준"을 명시하고, 가능한 한 공식 홈페이지 링크를 함께 제공해 독자가 최신 정보를 직접 확인하도록 안내.
2. AI 인용 모니터링 도구 카테고리(4번)는 특히 스타트업이 우후죽순 생기는 초기 시장 — 특정 브랜드를 단정적으로 추천하지 않고 "이런 유형의 도구가 무엇을 측정하는지" 설명하는 데 집중.
3. 가격은 모두 2026년 웹 검색 시점(2026년 7월) 기준 2차 자료이며, 환율·프로모션에 따라 실제 결제 금액과 차이가 있을 수 있음을 본문에 명시.

> 참고: 본 노트는 `research/general_notes.md`, `research/part3_notes.md`(AI 크롤러·llms.txt), `research/part4_notes.md`(네이버 서치어드바이저 구조화 데이터)와 함께 사용할 것.
