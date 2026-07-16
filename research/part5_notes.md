# Part 5 리서치 노트 — 실전 적용 가이드

> `research/general_notes.md`, `research/part1~4_notes.md`에 이미 정리된 기초 사실(GEO 원 논문 수치, 네이버 AI 브리핑/AI탭, 구글 알고리즘 히스토리 등)은 반복하지 않고, Part 5에 필요한 도구·체크리스트·로드맵 관련 자료만 정리한다.

## 1. 구글 서치 콘솔의 신규 AI 검색 리포트 (2026년 6월 출시)

- 구글은 2026년 6월 3일, 서치 콘솔(Search Console)에 **"생성형 AI 성능 보고서(Generative AI performance report)"**를 정식 도입했다. 기존 '검색 결과(Search results)' 리포트와 별도로 '생성형 AI(Generative AI)' 탭이 새로 생겨, AI Overviews·AI Mode·Discover 내 AI 생성 기능에서의 노출을 표준 오가닉 트래픽과 분리해서 볼 수 있게 되었다.
- 측정 방식: 사이트의 URL이 AI Overviews·AI Mode·Discover의 AI 생성 기능 안에 등장할 때마다 1회의 노출(impression)로 집계한다. 같은 사이트의 결과 2개가 한 AI 답변에 동시에 나와도 1회로만 집계된다.
- 제공 데이터 차원: 페이지(AI 기능이 링크한 최종 URL), 국가, 기기(데스크톱/태블릿/모바일)별 노출 수.
- **한계(2026년 중반 기준)**: 클릭 수, CTR, 쿼리(검색어) 단위 데이터는 아직 제공되지 않는다. 구글은 일부 사이트 운영자를 대상으로 우선 출시했으며, 향후 더 많은 지표를 추가할 계획이라고 밝혔다.
- 책에서의 서술 원칙: 이 리포트는 "AI 검색에서 우리 콘텐츠가 얼마나 노출되는가"를 확인할 수 있는 최초의 공식 무료 도구라는 점에서 의미가 크지만, 클릭·쿼리 데이터가 빠져 있어 "정확히 어떤 검색어로, 얼마나 클릭까지 이어졌는지"는 아직 확인할 수 없다는 한계를 함께 서술.
- 출처: [Google Search Central 공식 블로그(2026.6)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [Search Console 고객센터 공식 문서](https://support.google.com/webmasters/answer/16984139?hl=en), [Search Engine Journal](https://www.searchenginejournal.com/google-tests-dedicated-ai-search-reports-in-search-console/577793/)

## 2. 무료 기술적 SEO/구조화 데이터 진단 도구

- **구글 서치 콘솔(Search Console)**: 노출·클릭·평균 순위·색인 상태·Core Web Vitals·(신규) 생성형 AI 노출까지 구글이 직접 제공하는 1차 데이터. 사실상 모든 SEO 진단의 출발점으로 꼽힌다.
- **PageSpeed Insights / Lighthouse**: 구글이 제공하는 무료 성능 진단 도구로, 모바일·데스크톱 페이지 속도를 분석하고 Core Web Vitals(LCP·INP·CLS, Part 2 참고) 개선안을 제시한다.
- **리치 결과 테스트(Rich Results Test)**: 구글이 제공하는 무료 도구로, 특정 페이지의 구조화 데이터가 리치 결과(별점, FAQ 등)로 노출될 자격을 갖췄는지 확인. 문법 유효성보다 "구글 리치 결과 기준 충족 여부"에 초점.
- **스키마 마크업 검증기(Schema Markup Validator, schema.org 공식)**: 리치 결과 테스트가 구글 화면 노출 여부에 집중하는 것과 달리, schema.org 표준 문법 자체의 유효성을 범용으로 검증. 실무에서는 "① 스키마 검증기로 문법 확인 → ② 리치 결과 테스트로 구글 노출 자격 확인 → ③ 서치 콘솔에서 실제 노출 여부 확인"의 3단계 조합이 권장된다.
- **스크리밍 프로그(Screaming Frog SEO Spider)**: 검색엔진 크롤러처럼 사이트를 직접 크롤링해 깨진 링크, 중복 콘텐츠, 메타데이터 누락, 리다이렉트 체인, 내부 링크 구조 등을 점검하는 기술적 SEO 진단 도구의 표준. 무료 버전은 사이트당 500개 URL까지 크롤링 가능하며, 유료 버전은 연 259달러(2026년 기준) 수준으로 보도된다.
- **네이버 서치어드바이저(Search Advisor)**: 네이버가 제공하는 공식 무료 웹마스터 도구. 사이트 등록, 수집 현황 확인, 구조화 데이터 검증을 지원한다(Part 4 참고).
- 출처: [Backlinko — Best Free SEO Tools 2026](https://backlinko.com/best-free-seo-tools), [Marketer Milk — 24 Best SEO Tools 2026](https://www.marketermilk.com/blog/best-seo-tools), [Google Search Central — 구조화 데이터 문서](https://developers.google.com/search/docs/appearance/structured-data), [Rich Results Test](https://search.google.com/test/rich-results)

## 3. AI 검색/GEO 전문 모니터링 도구 (유료 중심, 신흥 카테고리)

2026년 기준 "AI 가시성(AI Visibility)" 또는 "AI 검색 모니터링" 도구라는 새로운 카테고리가 형성되어 있다. ChatGPT·퍼플렉시티·Gemini·코파일럿 등 여러 AI 엔진에 특정 프롬프트(질문)를 반복 실행해, 자사 브랜드가 얼마나 자주 언급·인용되는지, 어떤 URL이 출처로 잡히는지를 추적하는 방식이다. 아래 가격·스펙은 **각 업체가 공개한 웹사이트 기준(2026년 중반)이며, 요금제는 자주 변경될 수 있어 실제 도입 전 반드시 공식 페이지에서 재확인이 필요**하다.

| 도구 | 특징 | 가격대(2026년 기준, 보도/공식 페이지) |
|---|---|---|
| Profound | ChatGPT·Perplexity·Gemini·Copilot 등 9개 엔진에 매일 구조화 프롬프트 실행. 2026년 2월 약 9,600만 달러 규모 시리즈C 투자 유치(기업가치 약 10억 달러 보도) — 카테고리 내 최대 규모 업체로 꼽힘 | 엔터프라이즈 중심, 공개 가격 비공개 |
| Otterly.AI | 경량형 프롬프트 추적 + 자동 GEO 감사(audit) 기능. 진입 장벽이 낮은 편 | 월 29달러부터(15개 프롬프트, 4개 엔진) |
| Ahrefs Brand Radar | 기존 Ahrefs 생태계에 결합된 AI 가시성 기능 | Lite 요금제 월 129달러 + Brand Radar 엔진별 월 199달러(6개 엔진 전체 묶음은 월 699달러) — 전체 도입 시 월 828~1,148달러 수준으로 보도 |
| Semrush AI Visibility Toolkit | 기존 Semrush에 AI 가시성 대시보드 결합, 브랜드 언급 점유율·감성 분석·프롬프트 추적(최상위 요금제 기준 일 500개) 제공 | 단독 월 99달러, Semrush 통합 요금제(Semrush One) 월 199달러 |
| Peec AI | 성장기 팀 대상, 여러 요금제로 세분화 | 월 95달러(50프롬프트)~495달러(350프롬프트) |
| Scrunch AI | 에이전시·비즈니스용 플랜 구분 | 월 250~300달러대 |

- 업계 추정 평균가: 2026년 1월 Rankability 설문 기준, AI 가시성 추적 전용 도구의 업계 평균 비용은 **월 337달러** 수준으로 보도된다.
- 국내 특화 도구: 글로벌 도구는 대부분 ChatGPT·퍼플렉시티 등 영어권 엔진 중심이라 네이버 AI 브리핑·AI탭을 다루지 않는다는 한계가 있다. 국내에는 구글·네이버의 전통 SEO 데이터와 함께 구글 AI Overviews·네이버 AI 브리핑 인용 현황을 하나의 대시보드로 통합해 보여주는 국내 특화 서비스들이 등장하고 있으나(예: GPTO 등), 이 시장은 아직 초기 단계로 도구별 신뢰도·검증 수준 편차가 크다.
- 책에서의 서술 원칙: 이런 유료 도구들은 "브랜드가 AI 답변에 얼마나 자주 등장하는지"를 정량적으로 추적하고 싶은 사업주에게 유용하지만, 가격이 상당히 높고(월 수십~수백 달러) 업체 간 측정 방법론도 표준화되어 있지 않다. 소규모 사업주라면 먼저 무료 방법(아래 4번 항목)으로 직접 확인해보고, 필요성이 확인된 뒤 유료 도구 도입을 검토하는 순서를 권장.
- 출처: [Otterly.AI](https://otterly.ai/), [Ahrefs Brand Radar 리뷰(ewrdigital)](https://www.ewrdigital.com/blog/ahrefs-brand-radar-review-alternatives-pricing-comparison), [tryanalyze.ai — Ahrefs vs Semrush](https://www.tryanalyze.ai/blog/ahrefs-vs-semrush), [Peec AI 공식 요금 페이지](https://peec.ai/pricing), [Surmado — Best AI Visibility Tools 2026](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [ranketai.com(국내 AI 가시성 도구 비교)](https://www.ranketai.com/ko/blog/ai-visibility-tools-comparison-2026-05-16)

## 4. 무료로 직접 확인하는 방법 (도구 없이)

- ChatGPT·퍼플렉시티·Gemini 등에 직접 자사 브랜드/제품 관련 질문을 입력해 답변에 브랜드가 언급되는지, 어떤 출처가 인용되는지 수동으로 확인하는 것이 가장 기본적이고 비용이 들지 않는 방법. 다만 같은 질문도 매번 답이 달라질 수 있어(생성형 AI의 비결정적 특성) 1회 확인으로 단정하지 말고 여러 차례, 여러 표현으로 반복 확인하는 것이 필요.
- 구글 서치 콘솔의 생성형 AI 성능 보고서(위 1번 항목)로 AI Overviews/AI Mode 노출 여부를 확인.
- 네이버 서치어드바이저 + (있다면) 네이버 메이트 알림(Part 4 참고)으로 네이버 AI 브리핑 인용 여부 확인.
- robots.txt·llms.txt 파일이 의도대로 작동하는지는 각 AI 크롤러의 공식 User-Agent 문서(OpenAI GPTBot, PerplexityBot 등, Part 3 참고)와 대조해 수동 점검 가능.

## 5. SEO 실행 로드맵 프레임워크 (90일 기준)

여러 SEO 컨설팅 자료에서 공통적으로 제시하는 90일 로드맵 구조는 대략 다음과 같다. 이 책의 "1~3개월/3~6개월/6개월 이상" 구성과 대응된다.

- **1단계(1~30일, 기초)**: 기술적 SEO 감사, 서치 콘솔·애널리틱스 정상 세팅, 기존 콘텐츠에 숨어 있는 "손쉬운 개선(quick win)" 발굴. "이 단계가 끝나기 전에는 다른 무엇을 해도 안정적으로 순위에 반영되지 않는다"는 것이 공통된 조언.
- **2단계(31~60일, 실행)**: 우선순위 페이지의 온페이지 최적화, 콘텐츠 전략을 실제 제작·발행 단계로 전환. 이 단계에서 키워드 순위 변화가 본격적으로 나타나기 시작.
- **3단계(61~90일, 권위·확장)**: 백링크 등 권위 신호 구축, 로컬 검색 대응(해당 시), AI 검색에서 인용될 수 있도록 콘텐츠를 구조화. 가시성이 복리로 쌓이기 시작하는 단계.
- 우선순위화 프레임워크: 흔히 ICE(Impact·Confidence·Ease) 또는 RICE 스코어링으로 "손쉬운 개선(quick win)"과 "전략적 과제"를 나누고, 첫 90일은 대략 손쉬운 개선 60%·전략 과제 40% 비율로 배분하는 방식이 실무에서 자주 제안된다.
- 90일이라는 기간이 자주 쓰이는 이유: 기술적 기반을 다지고 초기 순위 변화를 확인하기에 충분히 길면서도, 경영진이 실제로 실행을 약속하고 중간 점검하기에 부담스럽지 않은 기간이기 때문이라는 설명이 일반적.
- 출처: [SEO Sherpa — 90-Day Plan](https://seosherpa.com/seo-90-day-plan/), [Ten Speed — SEO Priority Framework](https://www.tenspeed.io/blog/seo-priority), [theStacc — SEO Roadmap Template 2026](https://thestacc.com/blog/seo-roadmap-template/)

## 6. 2026년 흔한 SEO/GEO 실수 (여러 업계 자료 종합)

아래는 여러 마케팅·SEO 매체가 2026년 기준으로 공통적으로 지적하는 실수 유형이다. 개별 통계는 매체별 자체 주장이므로 "~라는 지적이 많다" 수준으로 서술.

1. **AI 검색 요구사항에 대한 오해**: 여전히 예전 방식(키워드 중심 페이지 구조)으로만 최적화하고, AI 답변 엔진이 원하는 "그 자체로 완결된, 바로 인용 가능한 답변 형태"의 콘텐츠 구조를 갖추지 않는 경우.
2. **E-E-A-T를 체크박스로 취급**: 저자 소개, 참고문헌 등을 형식적으로만 채워 넣고, 실제 신뢰를 쌓는 장기 전략으로 다루지 않는 경우.
3. **전략 없는 콘텐츠 발행**: 키워드 리서치·검색 의도 분석·콘텐츠 위계 없이 콘텐츠를 양산해 주제 커버리지에 구멍이 생기는 경우.
4. **검색 의도 무시**: 검색어 이면의 실제 의도와 맞지 않는 콘텐츠 제작.
5. **키워드 스터핑/과잉 최적화**: 여전히 남아있는 구시대적 관행.
6. **내부 링크 구조 소홀**: 의도적인 내부 링크 구조가 없으면 AI 크롤러가 각 페이지를 고립된 상태로 평가하게 되어 토픽 권위(topical authority)가 훼손된다는 지적.
7. **저품질 AI 생성 콘텐츠 대량 발행**: 2026년 다수 매체가 "AI로 대량 생성한 저가치 콘텐츠"를 기존 사이트 신뢰도 붕괴의 주요 원인으로 지목.
8. **즉각적 성과 기대**: 가시성은 시간이 걸려 쌓이는데, 빠른 성과가 없다고 도구·전략을 조기에 포기하는 경우.
- 출처: [Entrepreneur — 3 SEO Mistakes Making Small Businesses Invisible in AI Search](https://www.entrepreneur.com/building-a-business/3-seo-mistakes-that-are-making-small-businesses-invisible-in-ai-search), [Forbes Councils(2026.3.9)](https://www.forbes.com/councils/forbesbusinesscouncil/2026/03/09/the-biggest-mistake-companies-make-with-ai-search-is-treating-it-like-seo/), [Red Rattler Creative — SEO Mistakes 2026](https://redrattlercreative.com/seo-mistakes-costing-you-traffic-and-rankings/)

## 7. GEO 원 논문 인용 최적화 전략 요약 (Part 3 상기용, 체크리스트 재료)

Part 3 3장에서 상세히 다룬 GEO 원 논문(Aggarwal 외, arXiv:2311.09735)의 발견을 실무 체크리스트로 재구성할 때 활용할 핵심 수치(재인용):

- 통계·수치 추가 시 가시성 지표 최대 +40% 안팎 개선
- 인용구(quotation) 추가 시 개선 효과
- 관련성 있는 외부 출처 인용 시 개선 효과(원 논문 기준 가장 큰 개선폭 중 하나)
- 자세한 수치와 방법론은 `research/part3_notes.md`, `manuscript/part3_geo_deep_dive.md` 참고 — Part 5에서는 수치를 반복하기보다 "체크리스트 항목"으로 재활용.

## 리서치 시 유의사항 (Part 5 추가분)

1. AI 가시성 모니터링 도구의 가격·요금제는 스타트업 단계 서비스 특성상 변동이 매우 잦다 — 책에는 "2026년 중반 기준"이라는 시점을 명시하고, 정확한 최신 가격은 공식 페이지 확인을 권장하는 문구를 반드시 포함.
2. 도구 리뷰·비교 콘텐츠 상당수가 도구 업체의 제휴 마케팅(affiliate) 성격을 띤 매체에서 나온다는 점을 감안해, 특정 도구를 "최고"로 단정하지 않고 카테고리별 특징 비교 중심으로 서술.
3. 구글 서치 콘솔의 생성형 AI 리포트는 2026년 중반 기준 일부 사이트에만 순차 배포 중인 기능이므로, 모든 독자가 즉시 사용 가능하지 않을 수 있다는 점을 명시.

> 참고: 본 노트는 `research/part3_notes.md`(GEO 체크리스트 재료), `research/part4_notes.md`(네이버 서치어드바이저, 국내 도구 관련)와 함께 사용할 것.
