# Part 2 리서치 노트 — 미국 중심 최신 SEO 기술 동향

## 1. 구글 알고리즘 업데이트 연표 (핵심)

- **판다(Panda), 2011.2.23~24 발표**: "검색 결과의 11.8%에 눈에 띄는 영향을 준 알고리즘 개선"이라고 구글이 공식 블로그에서 밝힘. 저품질·복사 콘텐츠, 콘텐츠 팜(content farm)을 겨냥. 발표 초기 명칭은 Danny Sullivan(Search Engine Land)이 붙인 "Farmer" 업데이트였으나, 이후 구글이 알고리즘 핵심 아이디어를 낸 엔지니어 이름(Panda)을 따 공식 명칭이 됨. 출처: [Search Engine Journal](https://www.searchenginejournal.com/google-algorithm-history/panda-update/), [Search Engine Land](https://searchengineland.com/google-panda-update-guide-381104)
- **펭귄(Penguin), 2012.4.24 발표**: 링크 스킴(link scheme) — 유료 링크, 인위적 링크 교환 등 조작적 백링크를 겨냥. 영어 검색어의 약 3.1%, 독일어·중국어·아랍어 등에서 약 3%, "스팸이 심한" 언어권에서는 그 이상 영향. 출처: [Wikipedia: Google Penguin](https://en.wikipedia.org/wiki/Google_Penguin)
- **허밍버드(Hummingbird), 2013.9.26 공식 발표(실제로는 한 달 전부터 이미 적용 중이었음)**: 개별 키워드가 아니라 검색어 전체의 "의미"와 문맥을 파악하는 방향으로 전환. 홈페이지가 아니라 가장 적합한 개별 페이지로 직접 연결하는 능력도 향상. 출처: [Wikipedia: Google Hummingbird](https://en.wikipedia.org/wiki/Google_Hummingbird)
- **랭크브레인(RankBrain), 2015.10 공개**: 머신러닝 기반으로 처음 보는 검색어의 의도를 추론하는 시스템. Part 1에서 이미 소개, Part 2에서는 "의미 이해"의 계보(허밍버드→랭크브레인→BERT)로 재정리.
- **모바일게돈(Mobilegeddon), 2015.4.21**: Part 1에서 다룸(모바일 친화성 랭킹 반영). Part 2에서는 이 흐름이 Core Web Vitals로 이어지는 다리로만 짧게 언급.
- **BERT(Bidirectional Encoder Representations from Transformers), 2019.10.21~24 영어 검색어부터 순차 적용, 2019.12.9 70개 이상 언어로 확장**: 검색어의 약 10%에 영향을 준 것으로 구글이 발표. 전치사("~을 위해", "~로") 같은 작은 단어가 문장 의미를 크게 바꾸는 대화형·장문형 검색어에서 특히 효과. 자연어처리(NLP) 사전학습 기법을 검색에 적용한 사례. 출처: [Noble Studios](https://noblestudios.com/seo/googles-bert-algorithm-update-october-2019/), [Search Engine Land FAQ](https://searchengineland.com/faq-all-about-the-bert-algorithm-in-google-search-324193)
- **유용한 콘텐츠 업데이트(Helpful Content Update, HCU)**
  - 1차: 2022.8.18 발표 → 8.25 영어권부터 순차 적용 → 9.9 완료 (약 2주)
  - 2차: 2022.12.5 시작 → 2023.1.12 완료 (38일, 이번엔 전 언어 대상 글로벌 업데이트)
  - 3차: 2023.9.14 발표(2023년 8월 코어 업데이트 직후) → 9.28경 완료. "AI 생성이든 사람이 썼든 상관없이, 순위를 노리고 만든 독창성 없는 콘텐츠"를 더 정교하게 걸러내도록 분류기 고도화. 교육·엔터테인먼트·쇼핑·기술 분야에 특히 영향
  - **2024.3.5, 코어 알고리즘에 통합**: 별도 업데이트가 아니라 "유용한 콘텐츠 신호"를 핵심 랭킹 시스템 자체에 흡수. 구글은 이 통합과 스팸 정책 강화를 합쳐 "검색 결과의 저품질·비유용 콘텐츠를 40% 줄이는 효과"를 냈다고 발표
  - 출처: [Search Engine Land: Helpful Content Update](https://searchengineland.com/library/platforms/google/google-algorithm-updates/helpful-content-update), [mdmarketingdigital](https://www.mdmarketingdigital.com/blog/en/google-helpful-content-updates/)
- **최근 코어 업데이트(2025~2026, 참고용 — 출간 시점 기준 최신화 필요)**: 2025년 3월(3.13~27), 6월(6.30~7.17), 12월(12.11~29) 총 3회 코어 업데이트. 2026년 들어 2월 디스커버(Discover) 전용 업데이트(검색 순위에는 미반영, 구글이 공식 확인한 최초의 디스커버 전용 업데이트), 3월 스팸 업데이트+코어 업데이트, 5월 코어 업데이트(5.21~6.2, 11일 21시간 소요) 순으로 진행. 2026년 3월·5월 업데이트는 변동성이 매우 커서 상위 10위 페이지의 24%가 100위 밖으로 밀려난 사례도 보고됨(Glenn Gabe 분석). ⚠️ 이 항목은 "집필 시점 최신 동향" 예시로만 쓰고, 본문에는 "이 책을 쓰는 시점 기준"이라는 단서를 명확히 달 것 — 업데이트는 계속 나오므로 독자가 최신 정보를 직접 확인하도록 유도. 출처: [SE Roundtable](https://www.seroundtable.com/google-march-2026-core-update-41121.html), [Search Engine Land](https://searchengineland.com/google-may-2026-core-update-rolling-out-now-478430), [dataslayer.ai](https://www.dataslayer.ai/blog/google-core-update-december-2025-what-changed-and-how-to-fix-your-rankings)

### 업데이트 이름의 유래 (흥미 요소)
- Panda: 알고리즘 핵심 아이디어를 낸 구글 엔지니어의 이름
- Penguin, Hummingbird 등은 이후 구글이 자체적으로 붙인 코드네임 (동물/자연물 명명 관행)

## 2. E-E-A-T

- **연혁**: 2014년 품질평가 가이드라인에 E-A-T(전문성·권위성·신뢰성) 도입 → 2022년 12월 "경험(Experience)"의 E 추가되어 E-E-A-T로 확장. 출처: [Google Search Central Blog, 2022.12](https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t)
- **4대 요소**
  - **경험(Experience)**: 실제로 제품을 써보거나, 장소를 방문하거나, 그 일을 직접 겪어본 사람만이 줄 수 있는 가치. 리서치만 한 사람과 구분되는 지점
  - **전문성(Expertise)**: 지식·자격·역량의 실질적 증명
  - **권위성(Authoritativeness)**: 해당 분야에서의 인지도·평판·업계의 신뢰
  - **신뢰성(Trustworthiness)**: 정확성·투명성·이용자 경험까지 아우르는 총체적 개념. 구글은 신뢰성을 나머지 셋을 떠받치는 가장 중요한 요소로 명시
- **품질 평가자 가이드라인(Search Quality Rater Guidelines)**: 구글이 훈련된 외부 평가자에게 나눠주는 182페이지 분량의 매뉴얼(최신판 2025년 9월 발행). 실제 검색 결과에 대해 사람이 점수를 매겨 구글에 피드백을 주는 용도 — 비유하자면 "식당이 손님 피드백 카드를 받는 것"과 같아서, 평가자 점수 자체가 랭킹에 직접 반영되는 게 아니라 알고리즘이 잘 작동하는지 확인하는 참고 자료로 쓰임. 출처: [Google Search Quality Rater Guidelines 개요](https://services.google.com/fh/files/misc/hsw-sqrg.pdf)
- **"E-E-A-T는 랭킹 요소가 아니다"라는 구글의 공식 입장 (매우 중요 — 업계 오해가 많은 지점)**
  - 구글 Public Liaison for Search 대니 설리번(Danny Sullivan): "E-E-A-T 자체는 랭킹 요소가 아니다. 다만 좋은 E-E-A-T를 가진 콘텐츠를 식별하는 데 쓰이는 여러 요소들의 조합은 유용하다." / 이후 X(트위터)에서 재차: "이건 랭킹 요소가 아니다. 다른 요소들에 영향을 주는 무언가도 아니다."
  - 존 뮬러(John Mueller): "웹페이지에 '경험'을 몇 방울 뿌린다고 되는 게 아니다. 그런 식으로는 말이 안 된다" — 즉 E-E-A-T를 억지로 "구현"하려는 얕은 시도(가짜 저자 약력 추가 등)를 겨냥한 발언
  - 요약하면: E-E-A-T라는 "점수"가 알고리즘 안에 별도로 존재하는 게 아니라, 구글의 자동화된 랭킹 시스템이 "사람 평가자가 좋은 E-E-A-T라고 판단할 만한 특징들"을 근사적으로 감지해서 반영하는 구조. 이 책에서는 이 구분(공식 랭킹 신호 vs. 품질 판단의 개념적 틀)을 분명히 하고 넘어갈 것
  - 출처: [SE Roundtable](https://www.seroundtable.com/google-eeat-factors-36879.html), [ClickRank](https://www.clickrank.ai/e-e-a-t-a-google-ranking-factor/)
- **2026년 시점의 의미 확장**: E-E-A-T는 원래 구글 전통 검색을 겨냥한 개념이었지만, ChatGPT·Perplexity·Copilot 등 생성형 AI 검색도 "이 출처를 인용해도 되는가"를 판단할 때 사실상 비슷한 신뢰도 신호(전문성, 출처의 평판, 투명성)를 본다는 것이 업계의 공통된 관찰 — 다만 이는 각 AI 기업이 공식 확인한 알고리즘 사양이 아니라 관찰·추정에 기반한 서술이므로 "~로 보인다"는 톤으로 서술할 것. 출처는 2차 마케팅 자료(예: [Keywords Everywhere blog](https://keywordseverywhere.com/blog/google-e-e-a-t-guidelines-an-overview/) 등)로, 책에서는 "구글 공식 입장"과 "업계 관찰/추정"을 표로 구분해 제시

## 3. Core Web Vitals

- **3대 지표 (2026년 기준 최신, "양호" 기준)**
  - **LCP (Largest Contentful Paint, 최대 콘텐츠풀 페인트)**: 페이지에서 가장 큰 콘텐츠 요소가 렌더링되는 시간 — 로딩 속도 지표. 양호: **2.5초 이하** / 불량: 4.0초 초과
  - **INP (Interaction to Next Paint, 다음 페인트까지의 상호작용)**: 클릭 등 상호작용 후 화면이 반응하는 데 걸리는 시간 — 반응성 지표. 양호: **200ms 이하** / 불량: 500ms 초과. **2024년 3월, 기존 FID(First Input Delay)를 완전히 대체**해 공식 지표가 됨 — 오래된 자료에 아직 FID가 나온다면 그건 구식 정보라는 신호
  - **CLS (Cumulative Layout Shift, 누적 레이아웃 이동)**: 페이지 로딩 중 요소들이 갑자기 밀리는 정도 — 시각적 안정성 지표. 양호: **0.1 이하** / 불량: 0.25 초과
- **판정 방식**: 구글은 크롬 사용자 경험 리포트(CrUX, Chrome UX Report)의 실제 이용자 데이터를 기준으로 판단. URL 단위로, 최근 28일 기준 방문자의 **75%가 "양호" 기준을 통과**해야 그 페이지가 전체적으로 "양호" 판정을 받음. 세 지표 모두 75번째 백분위수를 통과해야 함
- 출처: [corewebvitals.io](https://www.corewebvitals.io/core-web-vitals), [digitalapplied.com](https://www.digitalapplied.com/blog/core-web-vitals-2026-inp-lcp-cls-optimization-guide)
- 책에서의 포지셔닝: Part 1의 "모바일게돈"에서 이어지는 흐름 — "사용자 경험을 감으로 말하던 시대"에서 "숫자로 측정 가능한 시대"로. 실무 팁(이미지 최적화, 서버 응답 속도, 폰트 로딩 방식 등)은 Part 5 체크리스트와 연결

## 4. 구조화 데이터(Schema.org)의 AI 검색 시대 활용

- 스키마 마크업은 원래 구글 검색 결과의 리치 스니펫(별점, 가격, FAQ 아코디언 등) 노출을 위한 장치였으나, AI 검색 시대에 "AI가 페이지 내용을 정확히 파싱해서 인용하기 쉽게 만드는 장치"로 역할이 확장됨
- 2025년 구글과 마이크로소프트 모두 자사 생성형 AI 검색 기능이 스키마 마크업을 활용한다고 공식 언급했다고 보고됨. ChatGPT도 쇼핑 관련 답변에서 어떤 상품을 보여줄지 결정할 때 구조화 데이터를 참고한다고 확인한 바 있다고 알려짐 (⚠️ 2차 마케팅 자료 기반 서술이므로 "~로 알려져 있다"로 서술)
- **실무 원칙**: 페이지마다 관련성이 가장 높은 스키마 타입 하나를 정확하게 쓰는 것이 여러 타입을 욕심껏 다 넣는 것보다 낫다는 것이 업계의 공통된 조언. 다만 한 페이지에 여러 콘텐츠 성격이 섞여 있다면(예: 상품 소개 + FAQ) Organization + Product + FAQPage처럼 "층층이" 조합해 AI가 여러 경로로 콘텐츠를 추출할 수 있게 하는 방식도 소개됨
- 자주 쓰이는 타입: FAQPage, HowTo, Article, Product, Organization, LocalBusiness (Part 1의 표와 연결)
- 출처: [wellows.com](https://wellows.com/blog/structured-data/), [siteup.ai](https://siteup.ai/blog/structured-data-for-llms) — 모두 2차 마케팅/GEO 컨설팅 자료이므로 수치(예: "스키마 적용 콘텐츠가 AI 답변에 노출될 확률이 2.5배 높다"는 2025년 조사 결과로 보고됨)는 "~로 보고된다"는 톤 유지
- Part 3(GEO)과의 연결: 구조화 데이터는 Part 2에서는 "전통 SEO 실무"로, Part 3에서는 "AI가 인용하기 쉬운 형태로 콘텐츠를 준비하는 GEO 전략의 기초 작업"으로 재조명 — 같은 기술이 두 맥락에서 다른 의미를 갖는다는 점을 명시

## 5. Google AI Overviews / AI Mode (2026년 상반기 데이터, general_notes.md와 교차 참고)

- AI Overviews는 2024년 5월 미국에서 정식 확대 출시. 2026년 기준 추적 검색어의 약 48%에서 노출(전년 대비 약 58% 증가로 보고). 아래 클릭률(CTR) 데이터는 general_notes.md의 수치와 함께 교차 인용:
  - AI Overviews 노출 검색어의 오가닉 CTR은 평균 약 **18% 감소**한다는 보고와, 특정 케이스에서 최대 **61% 급락**했다는 보고가 공존 — 업종·검색어 유형에 따라 편차가 매우 크다는 뜻이므로 책에서는 범위로 제시
  - 반면 AI Overviews를 뚫고 살아남는 클릭은 **전환율이 약 23% 더 높다**는 관찰도 있음 — "클릭 수는 줄어도 남는 클릭의 질은 오히려 좋아진다"는 역설적 현상으로 소개 가능
- **제로클릭(zero-click) 검색 통계**: 2026년 상반기(1~4월) 기준 구글 검색의 약 **68.01%가 클릭 없이 종료**된다는 SparkToro 계열 분석 보고. 2년 사이 클릭 없는 검색 비중이 12.5%p 늘어난 것으로, "지난 10년 중 가장 빠른 가속"이라는 평가. 이 현상은 AI Overviews의 급성장과 직접 연관된 것으로 해석됨
- 미국 오가닉 검색 트래픽은 전년 대비 약 2.5% 감소했다는 집계가 있으나, 업종별 편차가 커서 특정 카테고리에서는 오가닉 클릭 점유율이 11~23%포인트까지 빠졌다는 2026년 2월 분석(ALM Corp)도 있음. B2B 웹사이트의 73%가 2024~2025년 사이 눈에 띄는 트래픽 감소를 겪었고 평균 감소폭이 34%에 달한다는 보고도 존재
- ⚠️ 이 절의 모든 수치는 SEO 마케팅 회사의 2차 집계이므로 원문에는 "~라는 보고가 있다/추정된다"로 서술하고, general_notes.md의 유의사항 원칙을 그대로 적용
- 출처: [omnibound.ai](https://www.omnibound.ai/blog/zero-click-search-statistics), [thedigitalbloom.com](https://thedigitalbloom.com/learn/organic-traffic-crisis-report-2026-update/), [contently.com](https://contently.com/2026/04/27/ai-overview-traffic-impact/)

## 6. 미국 SEO 업계의 논쟁 — 제로클릭, 새로운 성과 지표

- **논쟁의 핵심**: 순위(rank)와 클릭(click)이라는 전통적 성과 지표가 AI 검색 시대에 점점 의미를 잃어가고 있다는 문제의식. "AI 답변이 질문을 해결해버리면, 전통적 트래픽·전환 지표로는 그 성과를 아예 포착할 수 없다"는 것이 업계 공통 고민
- **랭킹과 AI 인용의 탈동조화(decoupling) 현상**: Ahrefs의 조사에 따르면 구글 AI Overviews 인용 중 "기존 검색 상위 10위 페이지에서 나온 비율"이 2025년 7월 약 76%에서 2026년 3월 약 38%로 떨어졌다고 보고됨 — 즉 "구글 상위 랭킹 = AI에 인용됨"이라는 공식이 갈수록 약해지고 있다는 뜻. 또한 구글 상위 10위 페이지 중 ChatGPT의 인용과도 겹치는 비율은 약 2.1%에 불과하다는 조사도 있음. ChatGPT와 Perplexity가 인용하는 도메인끼리 겹치는 비율도 약 11%에 그친다는 2026년 엔진별 감사(audit) 결과도 존재 — **"엔진마다 완전히 다른 것을 인용한다"**는 사실은 Part 3(엔진별 특성 비교)에서 본격적으로 다룰 핵심 근거
- **대안으로 떠오르는 지표: AI 공유점유율(AI Share of Voice, SOV)**: "(내 브랜드가 인용된 횟수) ÷ (해당 주제 전체 인용 횟수) × 100"으로 계산하는 지표. 클릭이 아니라 "AI가 답변을 만들 때 내 브랜드/사이트를 얼마나 자주 언급·인용하는가"를 직접 측정하려는 시도. 2026년 기준 B2B 구매자의 약 89%가 ChatGPT·Perplexity 같은 생성형 AI 도구로 벤더 조사를 한다는 보고도 있어, 이 지표에 대한 업계 관심이 커지는 배경으로 소개 가능
- **인용(citation)과 언급(mention)의 구분**: 클릭 가능한 URL로 명확히 연결되는 "인용"과, 브랜드명만 언급되고 링크는 없는 "멘션"을 구분해야 한다는 것이 실무 지표 설계에서 강조되는 지점
- ⚠️ 위 수치들은 모두 SEO/GEO 컨설팅 회사의 자체 조사·마케팅 자료이며, 학술적으로 검증된 표준 방법론은 아직 없음 — 책에서는 "이런 지표들이 시도되고 있다"는 현황 소개로 다루고, Part 3·Part 5에서 실제 도구 활용법으로 이어감
- 출처: [digitalapplied.com AI SOV](https://www.digitalapplied.com/blog/ai-share-of-voice-tracking-brand-citations-framework-2026), [optimizegeo.ai](https://www.optimizegeo.ai/blog/ai-share-of-voice), [data-mania.com](https://www.data-mania.com/blog/ai-search-visibility-benchmarks-2026-citation-rates-share-of-voice-b2b-saas/)

## 리서치 유의사항 (Part 2 적용)

- 2025~2026년 최신 코어 업데이트 항목은 "집필 시점 기준"이라는 단서를 반드시 달 것 — 출간 후에도 계속 업데이트가 나올 것이므로, 독자에게 "Google Search Status Dashboard"나 Search Engine Land의 업데이트 트래커를 직접 확인하라고 안내하는 것이 더 안전
- E-E-A-T "랭킹 요소 아님" 논쟁은 이 책의 "카더라가 아니라 근거로 말한다"는 포지셔닝에 정확히 부합하는 소재이므로 비중 있게 다룰 것
- general_notes.md의 AI 검색 시장 통계와 중복되는 부분은 본문에서 "general_notes 참고자료" 각주로 연결하고 반복 서술을 최소화
