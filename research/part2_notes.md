# Part 2 리서치 노트 — 미국 중심 최신 SEO 기술 동향

> Part 1이 "역사"라면 Part 2는 "구글이 실제로 무엇을 어떻게 바꿔왔는가"를 다룬다. 알고리즘 업데이트는 공식 발표일이 확인되는 것과 업계가 사후에 이름 붙인 것이 섞여 있으므로, 아래에서 "구글 공식 발표"와 "업계 관측/2차 집계"를 구분해 표기한다.

## 1. 구글 알고리즘 업데이트 역사 (Panda~2026년 core update)

### Panda (2011)
- **롤아웃**: 2011.2.23 알고리즘 변경 시작 → 2011.2.24 구글 공식 블로그에서 발표. "검색의 11.8%에 눈에 띄는 영향을 미치는 알고리즘 개선"이라고 명시
- **목적**: 콘텐츠 팜(content farm) 등 저품질·중복·표절 콘텐츠를 걸러내고 독창적이고 깊이 있는 콘텐츠를 우대
- **명칭 유래**: 담당 엔지니어 중 한 명인 Navneet Panda의 이름을 딴 특허에서 유래 (동물 팬더와 무관)
- **문서화된 사이트 영향(업계 보고, 사후 분석)**:
  - **Associated Content**(야후가 2010년 약 1억 달러에 인수한 콘텐츠 팜, 트래픽의 90%가 검색 유입): Panda 3주 만에 검색 가시성 76% 하락 — [Search Engine Land](https://searchengineland.com/google-panda-two-years-later-real-impact-149519)
  - **HubPages**: CEO가 "트래픽과 매출의 대대적 손실"이라고 언급, 이후에도 SEO 가시성이 팬더 이전 대비 62% 낮은 수준 — 동일 출처
  - **Mahalo**: 창업자 Jason Calacanis가 팬더 발표 1주일 만에 트래픽·매출 급감을 이유로 직원 10% 감원 발표 — 동일 출처
  - 다수의 어필리에이트 사이트가 팬더 4.0(2014) 등 후속 업데이트에서 50~80% 트래픽 하락을 겪었다고 업계에서 보고 — [gsqi.com Panda 4.0 케이스 스터디](https://www.gsqi.com/marketing-blog/panda-4-case-study-content-strategy/)
- 출처: [Search Engine Journal: Panda Update 가이드](https://www.searchenginejournal.com/google-algorithm-history/panda-update/), [Search Engine Land: Panda 13주년 회고](https://searchengineland.com/google-panda-update-guide-381104)

### Penguin (2012)
- **발표일**: 2012.4.24 (당시 명칭은 "웹스팸 알고리즘 업데이트", 이후 구글 웹스팸팀 수장 Matt Cutts의 트윗을 통해 "Penguin"이라는 이름이 공식화됨)
- **목적**: 링크 스킴(link scheme), 링크 구매, 앵커 텍스트 남용 등 인위적 링크 조작을 겨냥 — Part 1에서 다룬 JC Penney 링크 스킴(2011) 사건이 이 업데이트의 배경 중 하나
- **영향 규모(구글 발표 기준)**: 영어 검색 쿼리의 약 3.1%, 독일어·중국어·아랍어 등에서 약 3%, 스팸이 심한 언어권에서는 더 높은 비율에 영향
- 출처: [Wikipedia: Google Penguin](https://en.wikipedia.org/wiki/Google_Penguin), [Search Engine Land 당시 보도](https://searchengineland.com/google-launches-update-targeting-webspam-in-search-results-119295)

### Hummingbird (2013)
- **발표**: 2013.9.26, 구글 창립 15주년 기념 행사(멘로파크 차고)에서 발표. 당시 검색 총괄 Amit Singhal은 "2001년 합류 이후 알고리즘의 가장 극적인 변화"라고 언급. 발표 시점 기준 실제로는 약 한 달 전부터 이미 적용 중이었음
- **핵심 변화**: 키워드 단위 매칭에서 "쿼리 전체의 의미(semantic search)"를 이해하는 방향으로 전환 — 개별 단어가 아니라 문장 전체의 의도를 파악
- 출처: [Wikipedia: Google Hummingbird](https://en.wikipedia.org/wiki/Google_Hummingbird), [Search Engine Journal](https://www.searchenginejournal.com/google-algorithm-history/hummingbird-update/)

### RankBrain (2015)
- **공개 계기**: 2015.10, Google 수석 연구과학자 Greg Corrado가 Bloomberg 인터뷰에서 처음 공개적으로 언급. "배포된 지 몇 달 만에 RankBrain이 검색 결과에 기여하는 세 번째로 중요한 신호가 되었다"고 발언(구글 공식 인물의 발언이지만 알고리즘 상세 스펙은 비공개)
- 구글은 RankBrain이 그 해 봄부터 이미 가동 중이었으며, 처음 접하는 낯선 쿼리(전체 쿼리의 약 15%)를 해석하는 데 특히 사용되었다고 설명
- **핵심 변화**: 머신러닝 기반으로 단어·구를 벡터(vector) 공간에 임베딩해, 한 번도 본 적 없는 쿼리도 의미가 유사한 표현으로 치환해 처리하는 최초의 대규모 ML 랭킹 신호
- 출처: [Search Engine Land: RankBrain FAQ](https://searchengineland.com/faq-all-about-the-new-google-rankbrain-algorithm-234440), [Search Engine Land 최초 보도](https://searchengineland.com/meet-rankbrain-google-search-results-234386)

### BERT (2019)
- **발표일**: 2019.10.25, 구글 공식 발표. "미국 영어 검색의 10건 중 1건(10%)"에 영향
- **핵심 변화**: Bidirectional Encoder Representations from Transformers — 문장 내 모든 단어를 양방향으로 동시에 고려해 전치사·문맥 뉘앙스까지 이해하는 자연어처리(NLP) 모델을 검색에 적용. 구글 스스로 "지난 5년간, 그리고 검색 역사 전체를 통틀어 가장 큰 도약 중 하나"라고 평가
- 출처: [Search Engine Journal](https://www.searchenginejournal.com/google-bert-update/332161/), [Search Engine Land](https://noblestudios.com/seo/googles-bert-algorithm-update-october-2019/) (구글 공식 블로그 원문은 다수 2차 자료에서 교차 인용)

### Helpful Content Update (2022) → Core Update로 통합 (2024)
- **최초 발표**: 2022.8.18 구글 공식 예고 → 2022.8.25 롤아웃 시작, 완료까지 약 2주(9.9경 완료). 출처: [Google Search Central 공식 블로그](https://developers.google.com/search/blog/2022/08/helpful-content-update)
- **목적**: "검색엔진이 아니라 사람을 위해 쓴", 1차적 경험에서 나온 콘텐츠를 우대하고 "검색 순위만을 노리고 양산된" 콘텐츠를 걸러내는 사이트 전체 단위(site-wide) 신호로 도입
- **2024년 3월 통합**: 2024.3.5, 구글이 "helpful content system"을 별도 시스템이 아니라 **core ranking system 안으로 통합**한다고 공식 발표. 이후 별도의 "Helpful Content Update"는 더 이상 나오지 않고, core update의 일부로 흡수됨
  - 구글 검색 제품 디렉터 Elizabeth Tucker 명의 공식 블로그 인용: "이번 업데이트와 기존 노력을 합치면 검색 결과의 저품질·비독창적 콘텐츠를 **40%** 줄일 것으로 예상한다" — [Google 공식 블로그](https://blog.google/products-and-platforms/products/search/google-search-update-march-2024/)
  - ⚠️ 이 "40%" 수치는 구글이 자체 평가(내부 evaluation) 기준으로 제시한 추정치이며, 외부에서 독립적으로 검증된 수치는 아님 — 책에는 "구글이 자체 발표한 추정치"로 명시
- 출처: [Amsive 정리](https://www.amsive.com/insights/seo/googles-helpful-content-update-ranking-system-what-happened-and-what-changed-in-2024/), [Search Engine Journal](https://www.searchenginejournal.com/google-march-2024-core-update/510243/)

### "core update"라는 이름으로의 수렴 (2018년 이후)
- 2018년부터 구글은 개별 업데이트에 개별 이름(팬더, 펭귄 등)을 붙이는 대신, 큰 폭의 랭킹 알고리즘 변경을 **"core update"**라는 이름으로 공식 확인하기 시작. 구글 공식 설명: "연중 몇 차례(several times a year), 구글은 검색 알고리즘과 시스템에 광범위하고 중요한 변화를 준다. 이를 core update라고 부른다"
- 2019.3 업데이트는 처음엔 이름 없이 롤아웃되어 SEO 업계에 혼란을 일으켰고, 구글이 트위터로 "이 업데이트의 이름은 March 2019 Core Update"라고 뒤늦게 공지한 일화가 있음 — 명명 관행이 확립되는 과정을 보여주는 사례
- **2024~2026년 core update 목록(업계 추적 기준, SEO 도구·매체가 구글 공지를 정리한 것)**:
  - 2024.3 core update (helpful content system 통합, 위 참고)
  - 2024.8.15~9.3 core update
  - 2024.11.11~12.5 core update
  - 2024.12.12~12.18 core update (spam update와 별개로 진행)
  - 2025.3.13~3.27 core update
  - 2025.6.30~7.17 core update
  - 2025.12 core update (진행 시점 보고 있음)
  - 2026.2.5 "Discover Core Update" — Google Discover 전용 첫 코어 업데이트, 2026.2.27 완료
  - 2026.3.27~4.8 core update
  - 2026.5.21~6.2 core update — 구글이 "정기적인 core update, 다양한 유형 사이트의 검색자에게 더 관련성 높고 만족스러운 콘텐츠를 보여주기 위한 것"이라고 설명. 2026년에는 3월과 5월 업데이트 간격이 약 6주로, 과거보다 코어 업데이트 주기가 빨라지는 추세라고 업계는 관측
- ⚠️ 위 2024~2026 개별 날짜들은 구글이 공식 X(트위터)/Search Status Dashboard로 공지한 시작·종료일을 SEO 매체(Search Engine Land, SEO Roundtable 등)가 정리한 것으로, Search Engine Land의 "Google algorithm updates: the complete history" 라이브러리 페이지가 가장 신뢰할 만한 1차 집계처다. 다만 "무엇이 바뀌었는지"의 세부 내용은 구글이 core update마다 구체적으로 공개하지 않는 경우가 많아 업계 추정이 섞여 있음을 유의
- 출처: [Search Engine Land: Google algorithm updates 전체 히스토리](https://searchengineland.com/library/platforms/google/google-algorithm-updates), [Search Engine Land: 2026년 5월 core update 완료 보도](https://searchengineland.com/google-may-2026-core-update-rollout-is-now-complete-479119), [SE Roundtable: 2026년 5월 core update](https://www.seroundtable.com/google-may-2026-core-update-done-41435.html)

---

## 2. E-E-A-T

- **약자**: Experience(경험), Expertise(전문성), Authoritativeness(권위성), Trustworthiness(신뢰성) — 원래 E-A-T(2014년 도입)였다가 2022년 12월 Experience가 추가되며 E-E-A-T로 확장
- **공식 출처**: E-A-T/E-E-A-T는 구글이 직접 만든 랭킹 알고리즘 명세가 아니라, **Search Quality Rater Guidelines(검색 품질 평가자 가이드라인)**라는 구글 내부 문서에서 나온 개념. 이 문서는 전 세계 수천 명의 외부 계약직 "품질 평가자(quality rater)"가 구글 검색 결과의 품질을 사람이 직접 평가·채점할 때 쓰는 기준서이며, 구글은 이 문서를 일반에 공개하고 있음
- **2022년 12월 개정**: 구글이 "E-A-T gets an extra E for Experience"라는 제목으로 가이드라인 개정을 공식 블로그에서 발표. 핵심 논리: **전문성(Expertise)**은 교육·훈련을 통해 얻은 주제에 대한 숙련도인 반면, **경험(Experience)**은 실제로 그 활동을 해보거나 그 사건에 노출됨으로써 얻은 지식·기술 — 예를 들어 세금 신고 같은 주제는 여전히 전문성이 중요하지만, 제품 리뷰 같은 영역에서는 "실제로 써본 사람"의 1차 경험이 품질 신호로 명시적으로 추가됨. 이 개정으로 가이드라인 문서에 약 11페이지 분량이 새로 추가됨
- 출처: [Google Search Central 공식 블로그(2022.12)](https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t), [Search Engine Land 정리](https://searchengineland.com/google-search-quality-rater-guidelines-changes-december-2022-390350)

### 중요한 뉘앙스: E-E-A-T는 "직접적인 랭킹 요소"가 아니다
- 구글 Public Liaison for Search **Danny Sullivan**의 공식 발언(반복적으로 강조): **"E-E-A-T 자체는 랭킹 요소가 아니다(While E-E-A-T itself isn't a ranking factor). 다만 좋은 E-E-A-T를 가진 콘텐츠를 식별할 수 있는 여러 요소들의 조합은 유용하다"**
- 즉, E-E-A-T는 ① 사람 평가자가 검색 결과 품질을 채점하는 **평가 기준(rubric)**이지 알고리즘에 직접 입력되는 점수가 아니며, ② 구글은 페이지에 "E-E-A-T 점수"를 매겨 순위에 반영하지 않는다고 명시적으로 밝힘. 대신 알고리즘은 E-E-A-T와 상관관계가 있다고 알려진 여러 개별 신호(예: 저자 정보 명시, 외부 인용, 사이트 평판 등)를 종합적으로 사용
- 책에서 다룰 지점: 국내 SEO 콘텐츠 중 상당수가 "E-E-A-T 점수를 올려야 한다"는 식으로 서술하는데, 이는 구글의 공식 입장과 어긋난다 — 정확히는 "레이터 가이드라인이 정의한 품질 기준에 부합하는 신호들을 종합적으로 쌓는 것"으로 서술해야 함
- 출처: [Search Engine Journal: Danny Sullivan 발언 정리](https://www.searchenginejournal.com/how-to-rank-on-google/502095/), [PageOptimizer Pro](https://www.pageoptimizer.pro/blog/is-e-e-a-t-a-direct-ranking-factor)

### YMYL (Your Money or Your Life)
- **정의**: "당신의 돈 또는 당신의 삶"에 영향을 미칠 수 있는 주제 — 건강, 금융, 안전, 개인/공동체의 행복(well-being)에 부정확하거나 오도하는 정보가 실제 해를 끼칠 수 있는 페이지 카테고리
- **도입 시점**: 2013년 Search Quality Rater Guidelines에 처음 등장한 개념
- **적용 방식**: YMYL로 분류된 페이지는 품질 평가 기준(Page Quality rating)이 훨씬 엄격하게 적용됨 — 저품질 페이지가 사람의 건강·재정·안전에 실질적 피해를 줄 수 있다는 이유
- **2025년 9월 가이드라인 갱신**: 시민 정보(투표 절차 등 공공기관 신뢰에 영향을 미치는 정보)가 YMYL 범주에 새로 추가됨
- 출처: [Search Engine Land: YMYL 가이드](https://searchengineland.com/guide/ymyl), [구글 공식 Search Quality Rater Guidelines PDF](https://static.googleusercontent.com/media/www.google.com/en//insidesearch/howsearchworks/assets/searchqualityevaluatorguidelines.pdf)

---

## 3. Core Web Vitals

- **개념**: 구글이 정의한 실사용자 체감 성능 지표 3종. 구글 공식 문서(Search Central, web.dev)가 출처
- **LCP (Largest Contentful Paint, 최대 콘텐츠풀 페인트)**: 페이지 로드 시작 후 가장 큰 콘텐츠 요소가 렌더링되기까지의 시간 — "좋음(good)" 기준 **2.5초 이내**
- **INP (Interaction to Next Paint, 다음 페인트까지의 상호작용)**: 사용자가 페이지와 상호작용(클릭 등)한 시점부터 다음 화면 갱신까지 걸리는 응답성 지표 — "좋음" 기준 **200밀리초 이하**
  - **2024.3.12, INP가 기존 FID(First Input Delay)를 공식 대체**하며 3대 Core Web Vitals의 정식 지표로 승격 (2022년부터 실험 지표로 예고 → 커뮤니티 검증 기간을 거쳐 정식 전환). FID는 Search Console에서 전환 당일 바로 제거되었고, PageSpeed Insights·CrUX 등 다른 도구는 6개월의 유예 기간을 둠
- **CLS (Cumulative Layout Shift, 누적 레이아웃 이동)**: 페이지 로드 중 예기치 않은 레이아웃 이동의 누적량 — "좋음" 기준 **0.1 이하**
- **측정 방식**: 모바일·데스크톱을 구분해, 실사용자 방문의 **75번째 백분위수(75th percentile)** 기준으로 "좋음/개선 필요/나쁨"을 판정 — 전체 방문의 75% 이상이 "좋음" 기준을 만족해야 사이트 전체가 "좋음"으로 분류됨
- **랭킹과의 관계(구글 공식 입장의 뉘앙스)**: 구글은 Core Web Vitals가 "제한적으로(in a limited way)" 랭킹 시스템에 사용된다고 공식 문서에 명시하면서도, 동시에 "Search Console 리포트나 서드파티 도구에서 좋은 점수를 받는 것이 상위 노출을 보장하지 않는다"고 경고 — 즉 페이지 경험은 여러 랭킹 신호 중 하나일 뿐, 콘텐츠 관련성을 능가하는 요소는 아니라는 점을 구글이 반복적으로 강조
- 출처: [Google web.dev: Core Web Vitals 임계값 정의 근거](https://web.dev/articles/defining-core-web-vitals-thresholds), [Google Search Central: Understanding Core Web Vitals](https://developers.google.com/search/docs/appearance/core-web-vitals), [Google Search Central: Understanding Page Experience](https://developers.google.com/search/docs/appearance/page-experience), [web.dev: INP가 3.12일 Core Web Vital이 되다](https://web.dev/blog/inp-cwv-march-12)

---

## 4. 구조화 데이터(Structured Data)와 AI 답변 시대

### 기본 개념 (구글 공식 문서 기준)
- **구조화 데이터(structured data)**란 schema.org 어휘를 표준으로 삼아 웹페이지 콘텐츠의 의미를 기계가 읽을 수 있는 형식으로 명시하는 것 — 대부분 `<script type="application/ld+json">` 형태의 **JSON-LD**로 페이지에 삽입
- 전통적 용도: 구글 검색결과의 **리치 리절트(rich results)**(별점, FAQ 아코디언, 레시피 카드, 상품 정보 등)에 표시될 자격을 얻기 위한 장치 — Google Search Central의 "Intro to How Structured Data Markup Works" 문서가 공식 가이드
- 출처: [Google Search Central: 구조화 데이터 소개](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)

### AI Overviews 시대, 구조화 데이터의 위상 — 구글 공식 입장 vs. 업계 추정
- **구글의 공식 입장(2025~2026년 Search Central 문서 기준)**: "AI Overviews를 위해 별도로 추가해야 하는 schema.org 구조화 데이터는 없다(There's no special schema.org structured data that you need to add specifically for AI Overviews)." 일반 검색에서 순위를 매기는 데 쓰이는 것과 **동일한 인덱스, 동일한 E-E-A-T 신호**로 AI Overviews의 소스도 선별된다는 것이 구글의 공식 설명. 즉 "AI 전용 마크업"이 별도로 필요하지는 않다고 명시
- **업계(SEO 마케팅 블로그·에이전시)의 반론/보완 주장(2025~2026년, 공식 확인되지 않은 추정치)**: 여러 SEO 에이전시·툴 업체는 "구조화 데이터가 있는 페이지가 AI Overviews에 노출될 확률이 최대 2.3배 높다", "Person + Organization + Article이 유기적으로 연결된 스키마 클러스터는 AI Overviews 인용률이 최대 3배"라는 식의 수치를 제시(예: 2026.2 Search Engine Land 관련 보도 인용) — 다만 이런 수치는 개별 업체의 자체 조사·표본에 근거한 것으로, 구글이 공식 확인한 인과관계가 아님
- **이론적 근거(왜 그럴듯한가, 업계 논리)**: LLM 기반 시스템은 비정형 산문보다 구조화된 데이터를 훨씬 정확하게 파싱할 수 있다는 것이 업계의 일반적 논리 — Article-Author-Organization을 `@graph`/`@id`로 서로 연결해 "내부 지식 그래프"처럼 만들면 AI가 출처의 신뢰도·소유 관계를 추적하기 쉬워진다는 주장. 다만 이는 아직 학술적으로 엄밀히 검증된 인과관계라기보다 SEO 실무자들의 관찰에 기반한 추정
- **책에서의 서술 방향**: "구조화 데이터를 넣으면 AI가 반드시 인용한다"는 식의 과장된 인과관계는 지양하고, ① 구글 공식 입장(전통적 리치 리절트 용도는 여전히 유효, AI Overviews용 별도 마크업은 불필요), ② 업계 관찰(구조화 데이터가 있으면 파싱·귀속이 쉬워져 간접적으로 유리할 수 있다는 정황적 근거)을 구분해서 제시
- 출처: [Google Search Central: AI Features and Your Website](https://developers.google.com/search/docs/appearance/ai-features), [Google Search Central: AI 최적화 가이드](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Ad2Place: Schema markup for AI Overviews (업계 추정 수치 포함)](https://ad2place-digital.net/en/blog/schema-markup-ai-overviews-en/), [Globerunner: Structured Data 2026](https://globerunner.com/structured-data-schema-markup-ai-2026/)
- ⚠️ 주의: "2.3배", "3배" 등 인용 배수는 SEO 마케팅 업체의 자체 분석에서 나온 2차 집계 수치이며, 표본 크기·방법론이 공개되지 않은 경우가 많다. 책에는 반드시 "업계 보고에 따르면"으로 인용하고, 구글의 공식 부인(AI Overviews 전용 마크업 불필요)과 나란히 배치해 균형을 맞춘다.

---

## 5. Google AI Overviews / AI Mode — 2026년 최신 데이터 (general_notes.md 보완)

> `general_notes.md`에 이미 정리된 2026년 수치(AI Overviews 노출률 약 48%, AI Mode MAU 10억 등)에 더해, 아래는 교차 확인·보완한 추가 수치다. general_notes.md의 주의사항(2차 집계 SEO 블로그 수치는 변동이 잦다)이 아래에도 동일하게 적용됨.

- **AI Overviews 노출률 상승 추세(업계 보고)**: 2024년 초 약 12%에서 2026년 상반기 기준 약 58%까지 상승했다는 보고가 있음(Omnibound/DigitalApplied 등 SEO 데이터 업체 집계) — general_notes.md의 "2026.2 약 48%, 3~4월 48~60%" 수치와 대체로 같은 방향이나 조사 시점·방법론에 따라 5~10%p 편차가 존재
- **AI Overviews가 오가닉 CTR에 미치는 영향(업계 보고, 평균치)**: AI Overviews가 노출된 쿼리에서 평균 클릭률(CTR)이 약 18% 하락한다는 집계가 있음. 다만 "AI Overviews에서 살아남아 클릭으로 이어지는 트래픽의 전환율은 오히려 23% 더 높다"는 상반된(보완적) 관찰도 함께 보고됨 — 클릭 총량은 줄지만 남은 클릭의 "질"은 높아진다는 해석
- **섹터별 편차**: B2B·콘텐츠 중심 비즈니스에서 오가닉 트래픽이 15~34% 감소했다는 업계 분석 존재(섹터별 편차가 크다는 점 강조 필요)
- ⚠️ 이 절의 수치는 모두 SparkToro/Similarweb, DigitalApplied, Omnibound 등 SEO 데이터·마케팅 업체의 자체 분석이며, 구글이 공식 확인한 수치가 아니다. general_notes.md와 마찬가지로 "OO 업체 집계에 따르면"으로 인용하고 기준 시점을 명시할 것
- 출처: [SparkToro: 2026년 제로클릭 분석](https://sparktoro.com/blog/in-2026-less-than-one-third-of-google-searches-still-send-a-click/), [Omnibound: AI SEO Statistics 2026](https://www.omnibound.ai/blog/ai-seo-statistics), [DigitalApplied: Zero-Click Search Statistics 2026](https://www.digitalapplied.com/blog/zero-click-search-statistics-2026-complete-data)

---

## 6. 제로클릭 검색(Zero-Click Search) 논쟁

### 데이터: 얼마나 많은 검색이 "클릭 없이" 끝나는가
- **SparkToro/Similarweb 공동 조사(가장 자주 인용되는 독립 조사 중 하나)**: 2026년 상반기(1~4월) 기준 구글 검색의 **68.01%**가 어떤 결과로도 클릭 없이 종료됐다고 보고 — 2024년 기준 약 60.45%에서 상승한 수치로, 이 조사팀은 자체적으로 "2년 만에 12.5% 성장"이라고 표현
- 다른 집계에서는 시점·정의에 따라 **64.82%**, 혹은 "전체 검색의 80% 이상"이라는 더 공격적인 수치까지 편차가 존재 — 이는 "제로클릭"을 정의하는 방식(검색결과 페이지 자체 스크롤/체류를 포함하는지, AI Overviews 노출만으로 카운트하는지 등)이 조사마다 다르기 때문으로 추정됨
- **2025.6~2026.5 1년간 변화**: 구글이 웹사이트에 보내는 트래픽 비중이 8%포인트 감소(약 -22%)했다는 보고 — SparkToro/Similarweb 집계
- 출처: [SparkToro: In 2026, Less than One Third of Google Searches Still Send a Click](https://sparktoro.com/blog/in-2026-less-than-one-third-of-google-searches-still-send-a-click/), [DigitalApplied: Zero-Click Search Statistics 2026](https://www.digitalapplied.com/blog/zero-click-search-statistics-2026-complete-data)
- ⚠️ 위 수치들은 모두 SparkToro/Similarweb라는 특정 데이터 제공업체의 패널 데이터에 기반한 것으로, 구글이 공식 발표한 수치가 아니다. SparkToro 자체는 업계에서 비교적 신뢰받는 독립 리서치로 통하지만, 어디까지나 표본 기반 추정치이며 구글 검색 전체를 완벽히 대변하지 않을 수 있음을 밝혀야 함. 다른 SEO 마케팅 블로그(Click-Vision, StrategyC 등)의 재인용 수치는 SparkToro 원자료를 재가공한 2차 자료이므로 원 출처를 우선 인용할 것

### 업계 논쟁: "SEO 트래픽이 죽어가는가, 아니면 성공의 정의가 바뀌는가"
- 한쪽 입장: 제로클릭 비율 상승 + AI Overviews 확산이 결합해 오가닉 트래픽이 구조적으로 감소하고 있다는 "SEO 위기론" — 일부 매체는 "전통적 SEO의 종말"이라는 표현까지 사용(예: TruLata 블로그 "The Great Unclicking")
- 반대/보완 입장(업계 다수 컨설턴트의 최근 논조): "SEO 자체의 중요성이 사라진 게 아니라, 트래픽으로 보상받는 방식이 아니게 됐을 뿐" — 검색 최적화가 여전히 필요하지만, 목표를 "클릭을 통한 방문자 수"에서 "AI 답변 안에서 인용되는 소스가 되는 것"으로 재설정해야 한다는 주장
- **새로운 성공 지표로 제안되는 것들(업계, 아직 표준화되지 않은 개념)**:
  - **AI Share of Voice / Share of Answer**: 특정 브랜드·사이트가 ChatGPT, Perplexity, Gemini, Google AI Overviews 등 AI 생성 답변에서 얼마나 자주 "언급/인용/추천"되는지를 경쟁사 대비 비율로 측정하는 지표. 전통적 Share of Voice(광고 노출 점유율)의 AI 버전으로 볼 수 있음
  - **브랜드 언급률(mention rate) 벤치마크**: AthenaHQ의 "State of AI Search 2026" 리포트(업계 조사)에 따르면 평균 브랜드 언급률은 약 17.2%이며, 25~40%면 경쟁력 있는 수준, 40% 이상이면 강한 AI 가시성으로 분류 — 카테고리 리더조차 60%를 넘기는 경우는 드문데, 이는 AI 시스템이 의도적으로 인용 출처를 다양화하는 경향이 있기 때문이라는 해석
  - **임프레션(impression) 기반 지표**: 클릭이 아니라 "AI 답변에 얼마나 자주 노출/인용되었는가" 자체를 KPI로 삼는 방식 — Google Search Console의 "AI Overviews 임프레션" 리포트 등이 이런 흐름을 뒷받침
- ⚠️ "AI Share of Voice", "브랜드 언급률" 등은 아직 업계에서 표준화된 측정 방법론이 없는 신생 지표로, 이를 판매하는 다수의 스타트업(AthenaHQ, NetRanks 등)이 각자 다른 방식으로 수치를 산출하고 있다는 점을 책에 명시할 필요 있음 — "아직 합의된 표준 지표는 없지만, 업계가 클릭 중심에서 벗어나려는 방향성 자체는 뚜렷하다"는 식으로 균형 있게 서술
- 출처: [NetRanks: AI Share-of-Voice 측정법](https://www.netranks.ai/blog/measuring-improving-ai-share-of-voice/), [LSEO: Share of Answer vs Share of Voice 2026](https://lseo.com/answer-engine-optimization-services/share-of-answer-vs-share-of-voice-a-2026-measurement-guide/), [Arcalea: Share of Voice 2026](https://arcalea.com/blog/share-of-voice-as-a-strategic-accelerator)

---

## 7. 추가 보강 리서치 (2차 집필 시 확인)

### MUM (Multitask Unified Model, 2021)
- **발표**: 2021.5.18, 구글 I/O에서 최초 공개. 2021.9.29 공식 블로그에서 "향후 몇 달에 걸쳐 검색에 통합하기 시작한다"고 발표
- **특징**: BERT보다 1,000배 강력하다고 구글이 주장(자체 발표 수치, 외부 검증 없음), 텍스트뿐 아니라 이미지 등 여러 형식(멀티모달)을 동시에 이해하고 75개 언어를 넘나들며 학습한 지식을 전이할 수 있다고 설명
- 출처: [Search Engine Journal: MUM이란](https://www.searchenginejournal.com/what-is-google-mum/407844/), [Search Engine Watch](https://www.searchenginewatch.com/2021/09/02/everything-you-need-to-know-about-the-google-mum-update/)

### Page Experience Update (2021)
- **예고**: 2020.5.28 구글이 새 랭킹 신호로 예고 → 2021.4 세부사항 추가 공지 → 2021.5 출시 예정이었다가 실제로는 **2021.6.15부터 전 세계 순차 롤아웃 시작**, 2021.8 말 완료
- **내용**: Core Web Vitals(당시 LCP·FID·CLS)를 모바일 검색 랭킹 신호로 공식 편입한 업데이트. Part 2 3장에서 다룬 Core Web Vitals가 실제 랭킹 신호가 된 시점이 바로 이 업데이트
- 출처: [Google Search Central 공식 블로그(2021.4)](https://developers.google.com/search/blog/2021/04/more-details-page-experience), [Search Engine Land](https://searchengineland.com/google-page-experience-update-to-launch-in-may-2021-343581)

### Product Reviews Update 시리즈 (2021~2023)
- 2021.4.8(1차), 2021.12.1(2차), 2022.3.23(3차), 2022.7.27(4차), 2022.9.20~26(5차), 2023.2.21~3.7(6차), 2023.4.12~25(리뷰 시스템으로 확장 개편), 2023.11(마지막으로 공식 확인된 리뷰 업데이트)
- **목적**: 실제 사용해보지 않고 기계적으로 짜깁기한 상품 리뷰 콘텐츠를 걸러내고, 직접 테스트·비교한 경험이 드러나는 리뷰를 우대 — E-E-A-T의 "Experience" 강조(2022.12)와 같은 맥락의 정책
- 출처: [Amsive: 2021-2022 Product Reviews Updates 정리](https://www.amsive.com/insights/seo/googles-2021-2022-product-reviews-updates-what-happened/), [Search Engine Land: 2023.2 업데이트 완료 보도](https://searchengineland.com/google-february-2023-product-reviews-update-is-finished-rolling-out-393863)

### AI 크롤러와 콘텐츠 저작권/보상 논쟁
- **뉴욕타임스 vs OpenAI·마이크로소프트 소송**: 2023.12.27, 뉴욕타임스가 뉴욕남부연방지방법원에 저작권 침해 소송 제기. ChatGPT가 뉴욕타임스 기사를 학습 데이터로 무단 사용했고, 경우에 따라 기사 내용을 거의 그대로 재현("verbatim에 가깝게")할 수 있다는 것이 핵심 주장. 2026년 상반기 기준까지 소송 진행 중(재판부의 데이터 보존 명령 등을 둘러싼 별도 분쟁도 발생)
- 출처: [CNBC 보도(2023.12.27)](https://www.cnbc.com/2023/12/27/new-york-times-sues-microsoft-chatgpt-maker-openai-over-copyright-infringement.html), [Wikipedia: The New York Times v. Microsoft and OpenAI](https://en.wikipedia.org/wiki/The_New_York_Times_v._Microsoft_and_OpenAI)
- **Cloudflare의 "Pay Per Crawl"**: 2025.7.1, Cloudflare가 AI 크롤러의 무단 콘텐츠 수집을 기본적으로 차단하고, 콘텐츠 소유자가 크롤링 1건당 요금을 부과할 수 있는 "Pay Per Crawl" 베타를 출시(인터넷 인프라 업체 최초). 1년 뒤인 2026.7.1, Cloudflare는 "크롤링당 과금" 모델이 불충분하다고 판단해, 콘텐츠가 실제로 AI 답변에 인용될 때만 과금하는 "Pay Per Use"로 모델을 진화시키겠다고 발표. 2026.9.15부터 Search·Agent·Training 세 범주별로 새로운 기본 정책이 적용될 예정
- 출처: [Cloudflare 공식 블로그: Introducing pay per crawl](https://blog.cloudflare.com/introducing-pay-per-crawl/), [TechCrunch(2025.7.1)](https://techcrunch.com/2025/07/01/cloudflare-launches-a-marketplace-that-lets-websites-charge-ai-bots-for-scraping/), [TechCrunch(2026.7.1)](https://techcrunch.com/2026/07/01/cloudflares-new-policy-pushes-ai-companies-to-pay-for-publishers-content/)
- **책에서의 시사점**: AI 크롤러가 콘텐츠를 "공짜로 가져다 쓰는가, 보상 구조가 생기는가"의 문제는 GEO 논의와 뗄 수 없는 인프라적 배경. Part 3의 llms.txt/AI 크롤러 챕터와도 연결됨

### AI Overviews로 인한 실제 퍼블리셔 트래픽 감소 사례 (실명 확인)
- **HubSpot**: 2024.11~2025 Q2 사이 오가닉 트래픽 70~80% 감소. CEO Yamini Rangan이 2025년 1분기 실적발표에서 AI Overviews를 원인 중 하나로 직접 언급
- **Business Insider**: 2022.4~2025.4 사이 오가닉 검색 트래픽 55% 감소, 2025.5 인력 21% 감원 발표
- **Chegg**(교육 플랫폼): 2024.1~2025.1 사이 비구독자 트래픽 49% 감소 — AI Overviews로 숙제 답을 바로 얻을 수 있게 된 영향으로 업계는 분석
- **Daily Mail**: AI Overview가 자사 링크 위에 뜬 검색어에서 데스크톱 CTR이 25.23%→2.79%로 하락(-89%), 모바일 트래픽도 87% 감소
- **Stereogum**(음악 블로그): 2025년 광고 매출 70% 감소, 창업자가 AI Overviews를 가장 큰 원인으로 지목
- **업계 전체 추세**: Press Gazette가 Chartbeat 데이터를 인용해 2025년 한 해 전 세계 퍼블리셔의 구글발 트래픽이 약 1/3 감소했다고 보도. 건강·금융·교육 분야 사이트는 오가닉 클릭 점유율을 11~23%포인트 잃었다는 분석도 있음
- 출처: [Search Engine Journal: AI Overviews Impact On Publishers](https://www.searchenginejournal.com/impact-of-ai-overviews-how-publishers-need-to-adapt/556843/), [Press Gazette](https://pressgazette.co.uk/media-audience-and-business-data/google-traffic-down-2025-trends-report-2026/), [AdExchanger](https://www.adexchanger.com/publishers/the-ai-search-reckoning-is-dismantling-open-web-traffic-and-publishers-may-never-recover/)
- ⚠️ 이 수치들은 각 매체의 자체 보고 또는 이를 취재한 업계 매체 기사에 근거하며, 여러 요인(경기, 편집 전략 변화 등)이 섞여 있을 수 있어 AI Overviews만이 유일한 원인이라 단정하기는 어려움 — 책에는 "AI Overviews를 원인으로 지목/보고했다"는 인용 형태로 서술

---

## Part 2 리서치 시 남은 갭 / 상충 데이터 메모 (저자 참고용)

1. **제로클릭 수치의 편차가 큼**: SparkToro/Similarweb(68%) vs. 일부 블로그(64.82%, 80%+) — "제로클릭"의 조작적 정의가 통일돼 있지 않다는 점 자체를 책의 논지("숫자보다 추세와 구조를 봐야 한다")로 활용 가능
2. **구조화 데이터와 AI 인용의 인과관계**는 구글 공식 부인("특별한 마크업 불필요")과 업계 관찰(정황적으로 유리해 보임) 사이에 실제로 긴장이 있음 — 이 긴장 자체를 챕터의 핵심 서술 포인트로 삼을 것을 제안
3. **core update 세부 변경 내용**은 구글이 개별적으로 상세히 공개하지 않는 경우가 대부분이라, "무엇이 바뀌었는가"는 SEO 매체의 순위 변동 관찰(SEMrush Sensor, RankRanger, MozCast 등 변동성 추적 도구)에 의존한 사후 추정인 경우가 많음 — 책에서는 이 점을 명시해 "구글이 공식 확인한 부분"과 "업계가 순위 변동 패턴으로 역추적한 부분"을 분리해서 서술할 것
4. **AI Overviews 관련 general_notes.md 수치와 본 파일 5절 수치 사이에 소폭 편차**(예: 노출률 48% vs 58%, 조사 시점 차이)가 있음 — 최종 원고 집필 시 어느 시점 기준인지 각주에 명확히 밝히고, 가능하면 가장 최근(2026년 상반기) 수치로 통일할 것
