# Part 5 리서치 노트 — 실전 적용 가이드

> Part 5는 Part 1~4에서 다룬 원칙(SEO 역사·최신 동향, GEO 심층 분석, 한국 적용)을 실행 도구로 전환하는 파트. 새로운 이론보다 "무엇을 어떤 도구로 어떻게 점검하는가"에 초점을 맞춘다. 도구 가격은 변동이 매우 빠르므로 책에서는 "2026년 하반기 기준"이라는 단서를 붙이고, 구체적 금액보다 가격대(무료/저가/중가/고가)와 용도 구분을 중심으로 서술한다.

## 1. 자가진단 체크리스트에 쓸 수 있는 무료 확인 항목

- Search Engine Land 등 2026년 기술 SEO 감사 가이드 공통 항목: 기술적 기반(타이틀·메타 설명·헤딩·alt 텍스트·사이트맵·robots.txt), Core Web Vitals(LCP·INP·CLS), 온페이지 콘텐츠(키워드·내부링크), AI 검색 준비 신호(구조화 데이터, AI 봇 접근 허용 여부) 네 범주로 나눠 점검하는 것이 2026년 기준 표준적 프레임.
- 소규모 사업자도 브라우저 + 구글 서치 콘솔 + 페이지스피드 인사이트만으로 1시간 이내에 기본 감사(타이틀, 메타 설명, 헤딩 구조, alt 텍스트, 페이지 속도, 모바일 사용성, 깨진 링크)를 마칠 수 있다는 것이 2026년 다수 가이드의 공통 결론.
- 2026년 기준 스키마 마크업은 "다 정리한 뒤 마지막에 얹는 장식"이 아니라 "기본 골격의 일부"로 취급해야 한다는 논조가 강해짐 — 최소한 Article/BlogPosting 마크업에 headline, author(단순 텍스트가 아닌 Person 엔티티), datePublished, dateModified, publisher를 포함해야 한다는 가이드.
- 출처: [pageonepower.com 기술 SEO 감사 체크리스트(스키마 특집, 2026)](https://www.pageonepower.com/linkarati/the-technical-seo-audit-checklist-for-2026-schema-edition), [redrattlercreative.com 20단계 웹사이트 감사 체크리스트(2026)](https://redrattlercreative.com/complete-website-audit-checklist-2026/), [stackra.app 소상공인용 SEO 감사 체크리스트(2026)](https://stackra.app/seo-audit-checklist/), [wellows.com 기술 SEO 체크리스트: SERP & AI 가시성(2026)](https://wellows.com/blog/technical-seo-checklist-for-agencies/)
- ⚠️ 위 출처들은 모두 SEO 대행사·소프트웨어 업체의 마케팅 블로그(2차 자료)이므로, 책에서는 "여러 감사 가이드가 공통으로 꼽는 항목"이라는 방식으로 서술하고 특정 업체를 정답처럼 인용하지 않는다.

## 2. Core Web Vitals 임계값 재확인 (Part 2 3장 수치와 동일, 자가진단 체크리스트용으로 재정리)

- LCP(최대 콘텐츠풀 페인트) "좋음" 기준: **2.5초 이내**
- INP(다음 페인트까지의 상호작용) "좋음" 기준: **200밀리초 이하** (2024.3.12부로 FID를 공식 대체)
- CLS(누적 레이아웃 이동) "좋음" 기준: **0.1 이하**
- 출처: `research/part2_notes.md` 참고(원 출처: [web.dev Core Web Vitals 임계값](https://web.dev/articles/defining-core-web-vitals-thresholds))

## 3. 무료 진단 도구

- **구글 서치 콘솔(Google Search Console)**: 완전 무료. 색인 현황, 검색 성능(노출·클릭·CTR·평균 순위), Core Web Vitals 리포트, URL 검사, 사이트맵 제출, (Part 2에서 다룬) AI Overviews 임프레션 리포트까지 제공하는 SEO의 "기본 관제탑" 도구.
- **구글 페이지스피드 인사이트(PageSpeed Insights)**: 무료. Lighthouse 성능 진단에 더해, 실제 사용자 데이터 기반인 CrUX(Chrome User Experience Report) 데이터를 함께 보여줘 "실험실 데이터"와 "실제 현장 데이터"를 모두 확인 가능.
- **리치 리절트 테스트(Rich Results Test, 구글 공식)**: 무료. 페이지의 구조화 데이터가 실제로 구글의 리치 리절트(별점, FAQ, 레시피 카드 등) 자격을 갖췄는지 확인.
- **Schema.org 마크업 검증기(Schema Markup Validator)**: 무료. 구글이 지원하는 리치 리절트 여부와 무관하게, JSON-LD/마이크로데이터의 문법 자체가 800개 이상의 스키마 타입 규격에 맞는지 순수 문법 검증. 리치 리절트 테스트가 "구글이 이걸 리치 리절트로 보여줄까"를 본다면, 이 도구는 "이 코드가 스키마 규격에 맞게 작성됐는가"를 본다는 점에서 역할이 다름.
- **네이버 서치어드바이저**: 무료. Part 4에서 다룬 것처럼 네이버판 웹마스터 도구로, 사이트 등록·수집 현황·구조화 데이터 검증을 지원.
- **Screaming Frog SEO Spider(무료 버전)**: 500개 URL까지 무료로 사이트 크롤링·기술적 이슈 진단 가능. 유료 라이선스(연 259달러/199파운드 수준으로 보도)로 URL 제한 해제 및 300개 이상의 기술적 이슈 자동 점검, 스키마 검증 기능 확장.
- 출처: [Google Search Central: Schema Markup Testing Tool 안내](https://developers.google.com/search/docs/appearance/structured-data), [Google Rich Results Test](https://search.google.com/test/rich-results), [aiocopilot.com 무료 SEO 도구 30선(2026)](https://www.aiocopilot.com/blog/best-free-seo-tools-2026), [thatmarketingbuddy.com Screaming Frog 리뷰(2026, 가격 정보)](https://thatmarketingbuddy.com/software/screaming-frog)

## 4. 유료 종합 SEO 플랫폼 (기술 진단 + 키워드 + 백링크)

2026년 하반기 기준 가격(변동 가능, 책에는 "~로 보도된다" 수준으로 서술):

| 도구 | 월 요금대(2026년 보도 기준) | 특징 |
|---|---|---|
| Ahrefs | Lite 129달러 / Standard 249달러 / Advanced 499달러 / Enterprise 14,900달러+(연) | 백링크 데이터베이스가 강점, 대규모 사이트 크롤링 가능(10만 페이지 약 45분) |
| Semrush | Pro 139.95달러 / Guru 249.95달러 / Business 499.95달러 | 키워드·경쟁사 분석 올인원, AI 가시성 툴킷을 애드온으로 결합 가능 |
| Screaming Frog(유료) | 연 259달러 수준(199파운드) | 개발자급 크롤링 깊이, 무료 버전 대비 URL 무제한 + 기술 이슈 300종+ 진단 |
| Sitebulb | Cloud 월 34달러~ / Desktop 월 13.5달러~ | 감사 결과를 시각적으로 설명하는 리포트에 강점, 클라이언트 보고용으로 자주 언급됨 |

- 출처: [netpartners.marketing 2026 SEO 감사 도구 비교](https://netpartners.marketing/seo-audit-tools-2026-ahrefs-semrush-screaming-frog-sitebulb-comparison/), [luniq.io 비교](https://www.luniq.io/en/resources/blog/screaming-frog-vs-ahrefs-vs-semrush-best-audit-tools-for-b2b-consultancies-2026), [thatmarketingbuddy.com](https://thatmarketingbuddy.com/software/screaming-frog)
- ⚠️ 가격은 SEO 소프트웨어 업체·리뷰 블로그가 보도한 2026년 시점 수치이며 실시간으로 변동될 수 있음 — 책에는 "~로 보도된다"로 서술하고 독자에게 공식 홈페이지에서 최신 가격 확인을 권장.

## 5. AI 인용 모니터링(GEO 전용) 도구 — 새로 떠오르는 카테고리

Part 3·4에서 다룬 "AI 검색에 얼마나 인용되는가"를 정량적으로 추적하는 전용 카테고리. 2024~2026년 사이 새로 생겨난 시장으로, 아직 표준이 정립되지 않았고 도구마다 방법론(추적하는 프롬프트를 어떻게 표집하는가 등)이 달라 수치를 그대로 비교하기 어렵다는 점을 유의해야 한다.

| 도구 | 성격 | 가격대(2026년 보도 기준) | 비고 |
|---|---|---|---|
| Ahrefs Brand Radar | 기존 SEO 플랫폼(Ahrefs)의 확장 기능 | 엔진별 애드온 월 199달러, 6개 엔진 전체 묶음 월 699달러 — 전체 모니터링 시 월 828~1,148달러 수준으로 보도 | Google AI Overviews·AI Mode·ChatGPT·Perplexity·Gemini·Copilot 등 6개 엔진 추적, 과거 데이터 이력 축적이 강점으로 언급되나 일부 독립 테스트에서 ChatGPT·Perplexity 모듈 정확도에 대한 지적도 있음 |
| Semrush AI Visibility Toolkit | 기존 Semrush의 애드온 | 월 99달러 추가(Pro 요금제 기준 총 약 265달러) | Ahrefs 대비 상대적으로 저렴한 진입 옵션으로 언급됨 |
| Profound | GEO 전용 독립 플랫폼 | 월 499달러 수준, 셀프서비스 요금제 없이 기업 대상 협상형 | 엔터프라이즈급 딥 트래킹, Fortune 500 고객 다수 보도 |
| Peec AI | GEO 전용 독립 플랫폼 | Starter 95달러 / Pro 245달러 / Advanced 495달러(월) | 프롬프트 단위 리포트가 강점, 엔진 수는 요금제별로 3개로 고정되고 추가 엔진은 별도 애드온 |
| Otterly.ai | GEO 전용 독립 플랫폼 | 월 29달러부터(카테고리 내 최저가로 언급) | 진입 장벽이 낮은 대신, 커버리지를 넓히려면 애드온 비용이 빠르게 상승(약 300달러대까지) |

- 공통점: LLM은 전통 검색과 달리 링크를 잘 걸지 않고 브랜드를 "언급"만 하는 경우가 많기 때문에, 이런 도구들은 순위보다 **인용(citation)·언급(mention) 빈도**를 핵심 지표로 다룬다는 공통 특징이 있음.
- 출처: [nightwatch.io 2026 AI 검색 모니터링 도구 비교](https://nightwatch.io/blog/best-ai-search-monitoring-tools/), [tryanalyze.ai Ahrefs Brand Radar 리뷰(2026)](https://www.tryanalyze.ai/blog/ahrefs-brand-radar-review), [tryanalyze.ai Ahrefs vs Semrush 비교](https://www.tryanalyze.ai/blog/ahrefs-vs-semrush), [surmado.com Profound vs Peec vs Otterly 비교(2026)](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [peec.ai 공식 요금 페이지](https://peec.ai/pricing)
- ⚠️ 이 카테고리 전체가 신생 시장이라 도구의 존폐·요금 변동이 매우 빠르다. 책에는 "2026년 하반기 기준으로 이런 카테고리의 도구가 존재하며 대략 이 정도 가격대와 기능 구성을 가진다"는 스냅샷으로 서술하고, 구매 결정 전 최신 정보를 반드시 재확인하라고 안내.
- ⚠️ 한국 시장: WebSearch로 확인한 결과, 국내 "GEO 대행사" 다수가 자사 순위(예: "GEO 업체 키워드 인용 1위")를 자체 측정 도구(OPTIGEO 등)로 홍보하는 콘텐츠가 검색됨. 이런 자료는 Part 4에서 이미 짚은 "벤더 자체 보고 수치"의 연장선으로, 검증되지 않은 홍보 콘텐츠로 취급해 책에는 신중하게 서술하거나 아예 배제. RanketAI 같은 한국어 UI 기반 AI 가시성 도구가 언급되긴 하나, 이번 리서치에서 독립적인 신뢰도 검증 자료를 찾지 못해 "이런 카테고리의 도구가 국내에도 등장하고 있다" 정도로만 언급하고 특정 업체를 추천하지 않는다.

## 6. AI 크롤러 로그 분석 도구

- **Screaming Frog Log File Analyser**: 서버 로그 파일을 업로드해 GPTBot, ChatGPT-User, ClaudeBot, Claude-User, PerplexityBot, Perplexity-User, CCBot, OAI-SearchBot 등 주요 AI 봇의 실제 방문 여부·빈도·응답 코드를 확인할 수 있는 사전 설정 필터 제공.
- 실무적 의미: robots.txt 설정(Part 3 5장, Part 4 4장)이 "의도"라면, 로그 분석은 그 의도대로 실제 AI 봇이 접근하고 있는지 "검증"하는 단계. 예를 들어 GPTBot을 의도적으로 차단하지 않았는데도 로그에서 요청이 전혀 잡히지 않는다면, 서버 설정 오류나 방화벽 문제를 의심해봐야 함.
- 출처: [screamingfrog.co.uk Log File Analyser AI 봇 모니터링 튜토리얼](https://www.screamingfrog.co.uk/log-file-analyser/tutorials/monitor-ai-bots-in-the-log-file-analyser/), [searchengineland.com 로그 파일 분석과 AI 크롤러](https://searchengineland.com/log-file-analysis-ai-crawlers-search-visibility-474428)

## 7. llms.txt 생성 도구

- Part 3에서 다룬 것처럼 llms.txt는 구글이 공식적으로 지지하지 않고 채택률도 10% 수준(`general_notes.md` 참고)인 "해두면 손해 없지만 효과 미검증"인 보조 수단. 그럼에도 관심 있는 독자를 위해 무료 생성 도구 존재를 짧게 소개.
- 예: llmstxtgenerate.com, SiteSpeakAI llms.txt Generator, Mintlify llms.txt Generator, Writesonic llms.txt Generator 등 — 사이트 URL을 입력하면 자동 크롤링 후 llms.txt 초안을 생성해주는 무료(또는 일부 유료) 도구들이 다수 존재.
- 책에서의 태도: 이 도구들을 "필수 도구"로 소개하지 않고, "llms.txt를 시도해보고 싶다면 이런 무료 생성기로 초안을 빠르게 만들 수 있다" 정도의 참고 정보로 다룸 — Part 3에서 이미 정립한 균형 잡힌 태도를 유지.
- 출처: [llmstxtgenerate.com](https://llmstxtgenerate.com/), [SiteSpeakAI llms.txt Generator](https://sitespeak.ai/tools/llms-txt-generator), [Mintlify 무료 llms.txt 생성기](https://www.mintlify.com/library/free-llms-txt)

## 8. 우선순위 로드맵에 쓸 수 있는 프레임워크

- **ICE 스코어링**: Impact(영향력)·Confidence(확신도)·Ease(용이성) 세 항목을 각각 1~10점으로 매기고 평균을 내는 방식. 점수가 높을수록 우선순위가 높음. 기술적 SEO 티켓 우선순위를 정할 때 자주 인용되는 프레임워크.
- **RICE 스코어링**: Reach(도달 범위) × Impact(영향력) × Confidence(확신도) ÷ Effort(소요 자원)로 계산하는 방식. ICE보다 "얼마나 많은 페이지/사용자에 영향을 미치는가"를 명시적으로 반영.
- **실무 배분 팁**: "초기 90일은 즉시 효과가 나는 빠른 개선(quick win) 60~70%, 장기 전략 과제 30~40%로 배분하고, 사이트가 안정화된 이후에는 50:50으로 조정하라"는 식의 가이드가 여러 출처에서 공통적으로 제시됨. 이 책의 로드맵(1~3개월/3~6개월/6개월 이상)도 이 원칙을 반영해 구성.
- 출처: [thisisnovos.com ICE 프레임워크로 기술 SEO 티켓 우선순위 정하기](https://thisisnovos.com/blog/how-to-use-the-ice-framework-to-prioritise-technical-tickets-for-seo/), [growthmethod.com 우선순위 프레임워크 비교(ICE vs RICE vs PIE vs PXL vs MoSCoW)](https://growthmethod.com/prioritisation-frameworks/), [getspike.ai SEO 우선순위 스코어링 프레임워크](https://getspike.ai/blog/seo-prioritization-framework/)

## 9. 자주 발견되는 SEO/GEO 통념·오해 (2026년 기준 정리)

여러 2026년 SEO 통념 정리 콘텐츠에서 공통적으로 반복되는 항목:

1. **"SEO는 한 번 하면 끝난다"** — 실제로는 지속적 모니터링·테스트·개선이 필요한 과정.
2. **"SEO는 즉각적인 결과를 낸다"** — 대부분의 가이드는 유의미한 결과까지 3~6개월 이상을 언급.
3. **"SEO는 죽었다"** — 검색 자체가 사라지지 않는 한 SEO는 진화할 뿐 사라지지 않는다는 것이 업계 중론(Part 6에서 이 주제를 미래 전망으로 확장).
4. **"키워드는 더 이상 중요하지 않다"** — 정확히는 "기계적 반복(스터핑)"이 통하지 않게 된 것이지, 검색 의도를 나타내는 키워드 자체의 중요성이 사라진 것은 아님.
5. **"메타 키워드 태그가 순위에 영향을 준다"** — 구글은 2009년에 이미 메타 키워드 태그를 랭킹에서 제외한다고 공식 밝힘 (오래된 통념이 여전히 반복 소개됨).
6. **"백링크는 많을수록 좋다"** — 신뢰도 높은 사이트 1개의 링크가 스팸성 디렉토리 500개보다 유효하다는 것이 업계 중론 (Part 2의 E-E-A-T 논의와 일맥상통).
7. **"AI가 생성한 콘텐츠는 무조건 페널티를 받는다"** — 구글의 공식 입장은 "콘텐츠가 AI로 만들어졌는지 여부가 아니라, 사람에게 도움이 되고 신뢰할 수 있는지가 기준"이라는 것 (헬프풀 콘텐츠 업데이트 관련 공식 가이드라인, Part 2 1장 참고).
8. **"기술적 SEO는 최신 CMS를 쓰면 자동으로 해결된다"** — 실제로는 색인·크롤링·속도 이슈가 CMS만으로 전부 해결되지 않는 경우가 많아 여전히 사람의 점검이 필요.
- 출처: [vocal.media SEO 통념 정리(2026)](https://vocal.media/journal/seo-myths-common-misconceptions-that-still-hurt-rankings-in-2026), [onefirefly.com SEO 통념(2026, AI 관련)](https://onefirefly.com/expertise/blog/seo-myths-2026-whats-true-about-ai), [ignitedigital.com 2026 통념 해체](https://ignitedigital.com/resources/blog/seo/the-new-search-landscape-dismantling-2026s-biggest-seo-myths/)
- ⚠️ 이 항목들도 대부분 SEO 대행사 블로그(2차 자료)에서 반복되는 "업계 중론" 수준이며, 학술적으로 검증된 사실은 아님. 다만 7번(AI 콘텐츠 페널티 없음)은 Part 2에서 다룬 구글 공식 헬프풀 콘텐츠 가이드라인과 5번(메타 키워드 무효화)은 구글의 2009년 공식 발표와 직접 연결되므로, 이 두 항목은 1차 소스 성격이 더 강함.

## 리서치 시 유의사항 (Part 5 추가분)

1. 도구 가격은 매우 빠르게 변하므로 구체적 숫자보다 "가격대(무료/저가/중가/고가)"와 "용도"를 중심으로 서술하고, 구체적 수치는 "~로 보도된다"는 인용 형태를 유지.
2. GEO 전용 모니터링 도구 카테고리는 2024~2026년 사이 형성된 신생 시장이라 도구 간 방법론 차이가 크다는 점을 반드시 명시 — 특정 도구의 수치를 절대적인 것처럼 서술하지 않는다.
3. 국내 GEO 대행사가 자체 홍보하는 "1위", "인용 실적" 등의 수치는 Part 4와 동일한 원칙으로, 검증되지 않은 벤더 보고 자료로 취급.
4. 업종별 케이스 스터디(4장)는 실제 기업명을 특정하지 않는 가상의 예시로 구성 — Part 4 5장과 동일한 서술 원칙 유지.

> 참고: 본 노트는 `research/general_notes.md`, `research/part2_notes.md`, `research/part3_notes.md`, `research/part4_notes.md`와 함께 사용할 것.
