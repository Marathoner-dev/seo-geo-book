# Part 5 리서치 노트 — 실전 적용 가이드

## 무료 필수 도구 3종 (모든 사업주의 출발점)

- **구글 서치 콘솔(Google Search Console, GSC)**: 무료. 평균 순위·노출수·클릭수·CTR을 검색어별로 확인. 크롤링·색인 상태, Core Web Vitals 필드 데이터(실사용자 측정), 구조화 데이터("향상된 기능") 오류 리포트 제공. 출처: [SiteGround Academy 2026 체크리스트](https://www.siteground.com/academy/seo-checklist/), [SEO.com GSC 가이드 2026](https://www.seo.com/tools/google-search-console/)
- **구글 애널리틱스(GA4)** + **네이버 서치어드바이저**: 국내 사업주 기준 이 세 가지(GSC, GA4, 네이버 서치어드바이저)를 갖추는 것이 유료 도구 투자 이전의 필수 기반이라는 것이 다수 자료의 공통된 권고
- **구글 비즈니스 프로필(Google Business Profile)**: 로컬 비즈니스 무료 필수 등록

### 네이버 서치어드바이저 등록 절차 (실무)

1. 사이트 등록 → 2. 소유 확인(메타태그 또는 HTML 파일 업로드) → 3. 사이트맵 및 RSS 제출
- 사이트맵 제출 경로: [요청 > 사이트맵 제출] 메뉴에서 `도메인/sitemap.xml` 입력
- 등록 후 실제 검색 노출까지 통상 **약 14~16일** 소요된다고 안내됨(네이버 품질 기준에 따라 변동)
- 색인 속도를 높이려면 사이트맵 제출과 개별 URL 제출(웹마스터 도구 내 기능)을 병행하는 것이 실무적으로 권장됨
- 출처: [webdot.co.kr 등록 가이드](https://webdot.co.kr/guide/%EB%84%A4%EC%9D%B4%EB%B2%84-%EC%84%9C%EC%B9%98%EC%96%B4%EB%93%9C%EB%B0%94%EC%9D%B4%EC%A0%80-%EB%93%B1%EB%A1%9D-%EB%B0%A9%EB%B2%95-%EB%8B%A8%EA%B3%84%EB%B3%84-%EA%B0%80%EC%9D%B4%EB%93%9C), [imweb.me 사이트맵 제출 가이드](https://imweb.me/faq?mode=view&category=29&category2=35&idx=71135)

## 기술적 SEO 진단 도구

| 도구 | 유형 | 특징 | 가격(2026년 기준, 참고용) |
|---|---|---|---|
| 구글 서치 콘솔 | 무료 | 유일하게 구글이 실제 랭킹에 쓰는 실사용자 Core Web Vitals 필드 데이터 제공 | 무료 |
| PageSpeed Insights | 무료 | Core Web Vitals(LCP/INP/CLS) 개별 페이지 진단 | 무료 |
| Screaming Frog SEO Spider | 무료/유료 | 사이트 크롤링, 깨진 링크·중복 콘텐츠·메타태그 누락 탐지. 무료 버전은 500 URL까지 크롤링 가능 | 무료(500 URL) / 유료 약 £199~259/년(약 25만~26만 원) |
| Ahrefs | 유료 | 백링크 분석, 콘텐츠 탐색, 사이트 감사 | Lite $129/월~ |
| Semrush | 유료 | 140개 이상 항목 자동 사이트 감사, 키워드 리서치, PPC 통합 | Pro $139.95/월~ |
| Sitebulb | 유료 | 크롤링 결과를 시각화(사이트 구조 다이어그램)해 비개발자도 이해하기 쉬움 | 유료(플랜별 상이) |

- 실무 조합 권장: "Ahrefs 또는 Semrush(키워드·백링크) + Screaming Frog(기술 크롤링)"를 함께 쓰는 조합이 다수 대행사에서 일반적이라고 보도됨
- 참고: Screaming Frog(연 £259) + Ahrefs Lite(연 약 $1,290)를 합쳐도 Semrush Business 단일 플랜보다 저렴하다는 비교도 있음(마케팅 자료 기준, 정확한 총액은 환율·플랜 변경에 따라 달라질 수 있음)
- 출처: [netpartners.marketing 비교](https://netpartners.marketing/seo-audit-tools-2026-ahrefs-semrush-screaming-frog-sitebulb-comparison/), [Semrush 자체 블로그 SEO 감사 도구 9선](https://www.semrush.com/blog/seo-audit-tools/), [seeklab.io 무료 도구 비교](https://seeklab.io/blog/best-free-seo-audit-tools-for-small-business-in-2026-tested-and-compared/)

## 구조화 데이터 검증 도구

- **Rich Results Test**(search.google.com/test/rich-results): 구글 공식. 특정 페이지가 구글 검색의 리치 결과(별점, 상품 정보, 브레드크럼 등)에 적합한지 검증. 로그인 없이 무료 사용 가능
- **Schema Markup Validator**(validator.schema.org): 구글이 기존 "Structured Data Testing Tool"을 이전한 후신 도구. 구글 전용이 아닌, Schema.org 규격 전반을 범용적으로 검증(구글 특화 검증은 하지 않음)
- 2026년 권장 워크플로: ① Schema Markup Validator로 문법 오류부터 제거 → ② Rich Results Test로 구글이 실제로 인식하는지 확인 → ③ 구글 서치 콘솔의 "향상된 기능(Enhancements)" 리포트에서 사이트 전체 단위로 회귀(regression) 여부를 주기적으로 모니터링
- 출처: [Google Search Central 공식 문서](https://developers.google.com/search/docs/appearance/structured-data), [schemavalidator.org 워크플로 가이드](https://schemavalidator.org/guides/structured-data-testing-tool)

## AI 인용 모니터링(GEO 전용) 도구 — 신흥 카테고리

2025~2026년 사이에 "AI 검색에서 우리 브랜드가 얼마나, 어떻게 언급되는가"를 추적하는 전용 카테고리(AI Visibility / AI Search Monitoring / GEO 플랫폼)가 본격적으로 형성되었습니다. 아직 업력이 짧은 신생 카테고리라는 점을 감안하고 참고하시기 바랍니다.

| 도구 | 포지셔닝 | 가격대(참고, 변동 가능) | 비고 |
|---|---|---|---|
| Otterly.ai | 접근성 높은 입문형 GEO 플랫폼 | Lite $29/월~ | 카테고리 내 최저가권으로 보도됨 |
| Peec AI | 중견~에이전시용, 일일 추적 | 비공개(중간가) | 시트 무제한, 감성분석(sentiment) 포함, 2025년 시리즈 투자 유치($29M) 및 ARR $4M+ 보도 |
| Profound | 엔터프라이즈용 | Lite $499/월~ | Fortune 500급 대형 브랜드를 표방, 카테고리 평균 대비 약 48% 고가로 보도됨 |
| Rankscale | LLM 응답 내 브랜드 노출 분석·추적 | 비공개 | - |

- 이런 도구들이 공통적으로 추적하는 지표: 브랜드/제품 언급 빈도, 실제 인용(citation) 여부, 인용 링크, 감성(sentiment), 경쟁사 대비 상대적 노출도
- 공통 한계: 대부분 특정 프롬프트 샘플을 주기적으로 질의해 결과를 스냅샷으로 기록하는 방식이라, 실제 사용자 전체의 질의 분포를 대표한다고 보기는 어려움 — 조사기관의 "샘플링 방법론"에 대한 정보가 GSC의 실사용자 데이터만큼 투명하지 않다는 점을 이 책의 원칙대로 밝혀둠
- 출처: [otterly.ai 자체 블로그 AI 검색 모니터링 도구 10선](https://otterly.ai/blog/10-best-ai-search-monitoring-and-llm-monitoring-solutions/), [Surmado 비교 블로그](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [discoveredlabs.com Profound vs Peec vs Otterly 비교](https://discoveredlabs.com/blog/profound-vs-peec-vs-otterly-which-ai-visibility-platform-should-you-buy)

### 구글 서치 콘솔의 공식 AI 성과 리포트 (2026년 6월 발표)

- 2026년 6월 3일, 구글이 서치 콘솔에 **"생성형 AI 성과 리포트(Search Generative AI performance reports)"**를 공식 도입한다고 발표
- 내용: AI Overviews, AI Mode 등 생성형 AI 기능 내에서 자신의 사이트 URL이 노출된 횟수(임프레션)를 페이지·국가·기기·날짜별로 확인 가능
- 한계: 발표 시점 기준 **클릭 데이터는 포함되지 않음**(임프레션만 제공). 구글은 향후 지표를 추가하겠다고 밝혔으나 구체적 일정은 미공개
- 롤아웃: 2026년 6월 기준 영국(UK) 소재 일부 사이트부터 순차 적용 중이며, 전 세계 확대 일정은 미정
- 부가 기능: 사이트가 AI Overviews·AI Mode 등 생성형 AI 기능에 노출되는 것을 거부(opt-out)할 수 있는 토글도 함께 추가된다고 공지
- 이는 Part 4에서 언급한 "네이버는 아직 AI 브리핑·AI탭 인용 여부를 확인할 공식 리포트 도구가 충분하지 않다"는 내용과 대비되는 지점 — 구글이 이 격차를 메우기 시작했다는 뜻이므로 Part 5에서 강조할 가치가 있음
- 출처: [Google Search Central Blog 공식 발표](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)(직접 접속은 차단되어 2차 보도로 교차 확인), [CMSWire 보도](https://www.cmswire.com/digital-experience/google-adds-ai-visibility-reports-to-search-console/), [The Ad Firm 실무 해설](https://www.theadfirm.net/google-search-console-now-shows-ai-overview-pages-a-practical-read-on-what-the-data-can-and-cant-tell-you/), [zinc.digital 보도](https://www.zinc.digital/2026/search-console-ai-performance-report/)

## llms.txt 실무 도구 (Part 3에서 다룬 llms.txt의 실전 검증)

- **llms-txt-validator**(bridgetoagent.com/tools/llms-txt-validator): llmstxt.org 스펙 대비 파서 적합성, 링크 도달 가능 여부, 누락된 섹션을 점검하는 오픈소스 검증 도구
- **llms-txt-toolkit**: sitemap.xml을 기반으로 llms.txt 초안을 자동 생성해주는 도구(최대 300개 URL을 경로별로 그룹화)
- 이런 도구들의 존재 자체가 시사하는 바: llms.txt는 Part 3에서 밝힌 대로 아직 구글이 공식 지지하지 않는 초안 단계 규격이지만, 커뮤니티 차원의 생성·검증 도구 생태계는 계속 성장하고 있음
- 출처: [bridgetoagent/llms-txt-validator GitHub](https://github.com/bridgetoagent/llms-txt-validator), [llms-txt-toolkit GitHub](https://github.com/abovefear/llms-txt-toolkit/blob/main/README.md)

## Core Web Vitals 임계값 (Part 2 보강 — Part 5 자가진단 체크리스트용 재정리)

| 지표 | 좋음(Good) | 개선 필요 | 나쁨(Poor) |
|---|---|---|---|
| LCP(최대 콘텐츠풀 페인트) | 2.5초 이하 | 2.5~4.0초 | 4.0초 초과 |
| INP(다음 페인트까지의 상호작용) | 200ms 이하 | 200~500ms | 500ms 초과 |
| CLS(누적 레이아웃 이동) | 0.1 이하 | 0.1~0.25 | 0.25 초과 |

- 페이지가 Core Web Vitals를 "통과"했다고 판단하는 기준: 실사용자 방문의 **75% 이상**이 세 지표 모두에서 "좋음" 구간에 들어야 함
- 출처: [Google Search Central 공식 문서](https://developers.google.com/search/docs/appearance/core-web-vitals)

## 실제 검증된 케이스: AI Overviews로 인한 트래픽 변화 (자주 하는 실수/오해 챕터용)

### HubSpot 트래픽 급감 사례 (2024년 말~2025년)

- 2025년 초, Ahrefs·Semrush 등 제3자 SEO 도구가 측정한 데이터에 따르면 HubSpot 블로그의 월간 오가닉 방문자 수가 전년 대비 약 **76~81% 감소**했다고 다수 매체가 보도(정확한 수치는 측정 도구·시점마다 다르며, HubSpot이 직접 공식 수치를 발표한 것은 아님에 유의)
- HubSpot CEO 야미니 랑간(Yamini Rangan)은 실적 발표 콜에서 오가닉 검색 트래픽이 "전 세계적으로 감소하고 있다(declining globally)"며 "AI Overviews가 답을 직접 제공하면서 웹사이트로의 클릭이 줄고 있다"는 취지로 언급했다고 여러 매체가 보도(Search Engine Land 등 다수 매체 인용, 실적 발표 시점은 2025년 상반기로 보도됨)
- 이 사례를 인용할 때 주의점: (1) 제3자 트래픽 추정 도구(Ahrefs, Semrush, Sistrix)의 수치이지 HubSpot의 공식 애널리틱스 공개 자료가 아님 (2) HubSpot의 트래픽 감소에는 AI Overviews뿐 아니라 자체 콘텐츠 전략 변화 등 다른 요인이 겹쳤을 가능성도 업계에서 함께 제기됨 — 그러나 CEO의 실적 발표 발언 자체는 회사가 공개적으로 인정한 진술이라는 점에서 신뢰도가 있음
- 출처: [Search Engine Land: HubSpot's SEO collapse](https://searchengineland.com/hubspot-seo-organic-traffic-drop-451096), [SurferSEO: HubSpot 트래픽 논쟁 분석](https://surferseo.com/blog/hubspot-traffic-drop/), [ppc.land: HubSpot AEO 도구 출시 보도](https://ppc.land/hubspot-launches-aeo-tool-as-organic-traffic-drops-27-for-its-customers/)

### 업계 전반의 CTR/클릭 감소 통계 (참고용, 출처별 편차 있음)

- Seer Interactive의 2025년 9월 연구: AI Overviews가 뜨는 검색어의 오가닉 CTR이 1.76%→0.61%로 약 **61% 하락**했다고 보고(마케팅 리서치 기관 자체 조사, 독립 검증 자료 아님)
- SparkToro·Similarweb 조사: 2026년 기준 구글 검색의 3분의 1 미만만 실제 클릭으로 이어진다는 분석 발표(제로클릭 검색 비중 증가 추세를 보여주는 자료이나, 조사기관마다 방법론이 다름)
- 이 책의 원칙대로, 위 수치들은 모두 "~라는 조사·보도가 있다"는 식으로만 인용하고 절대적 사실로 단정하지 않음

## GEO 논문 실무 체크리스트 재정리 (Part 3 요약 → Part 5 실행형으로 재구성용)

- Aggarwal 외(2311.09735) 논문의 핵심: 콘텐츠는 페이지 단위가 아니라 **구절(passage) 단위**로 LLM에 추출·인용되므로, 문서 전체가 아니라 개별 단락 각각이 "인용될 만한 완결성"을 갖추도록 다듬는 것이 실무 포인트(Part 3 3장 내용과 일치, Part 5에서는 "체크리스트" 형태로 재구성)
- 출처: [arXiv:2311.09735 원문](https://arxiv.org/pdf/2311.09735), 기존 `research/general_notes.md` 및 `research/part3_notes.md` 참고

## 자주 하는 실수/오해 (업계 자료 종합)

- **오해 1**: "SEO는 한 번 세팅하면 끝난다" → 실제로는 알고리즘·경쟁 환경이 계속 바뀌므로 지속적 모니터링·개선이 필요하다는 것이 업계 공통 지적
- **오해 2**: "SEO는 며칠~몇 주 만에 결과가 나온다" → 의미 있는 순위 변화까지 보통 수개월이 걸린다는 것이 다수 실무 가이드의 공통된 서술
- **오해 3**: "키워드를 2~3% 밀도로 넣으면 순위가 오른다" → 키워드 밀도는 구글의 공식 랭킹 요소가 아니며, 과도한 반복은 오히려 품질 문제로 불이익을 받을 수 있음(Part 1에서 다룬 키워드 스터핑 시대의 종말과 같은 맥락)
- **오해 4**: "GEO는 SEO를 완전히 대체하는 새로운 별개 분야다" → 다수 업계 논의는 GEO를 SEO의 "확장"으로 보며, 신뢰할 수 있는 콘텐츠·명확한 구조·기술적 접근성이라는 근본 원칙은 공유한다고 설명(이 책 Part 1 6장, Part 3의 논조와 일치)
- **오해 5**: "AI 검색이 뜨니 SEO 투자를 중단해도 된다" → "모바일 앱이 떴다고 모바일 웹 최적화를 그만두지 않은 것"에 비유되며, 성급한 채널 이탈이 위험하다는 지적이 다수
- **오해 6(콘텐츠 양 vs 질)**: 한 B2B SaaS 500개 도메인 분석에 따르면, 월 50개 이상 블로그를 발행하는 기업이 월 8~12개의 고품질 콘텐츠를 발행하는 기업보다 AI 인용 빈도가 높지 않았다고 보고됨(콘텐츠 볼륨과 인용 빈도의 상관관계는 약하고, 품질·구조와의 상관관계가 강하다는 결론) — 특정 마케팅/GEO 컨설팅 자료 기반이므로 "~라는 분석이 있다" 수준으로 인용
- 출처: [seo.com SEO 신화 정리](https://www.seo.com/blog/seo-myths/), [guptadeepak.com GEO 신화 정리](https://guptadeepak.com/ebooks/geo-starter-guide/geo-myths-misconceptions/), [overthetopseo.com GEO 신화 10가지](https://www.overthetopseo.com/geo-myths-ai-search-debunked/)

## 참고 — 업종별 케이스 스터디용 원칙 (Part 4 5장과 톤 일치)

- Part 4 5장에서 이미 "국내 GEO 대행사 홍보자료의 수치는 검증되지 않은 경우가 많다"는 경고를 했으므로, Part 5의 업종별 케이스 스터디도 실명 대행사 홍보 수치를 그대로 쓰지 않고, HubSpot처럼 제3자 데이터+회사 공식 발언으로 교차 검증되는 사례, 또는 가상 시나리오(원칙 설명용, 사업주 자가 측정을 강조)로 구성하는 방향 유지
