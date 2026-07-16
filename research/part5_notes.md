# Part 5 리서치 노트 — 실전 적용 가이드

> `research/general_notes.md`(GEO 논문 핵심 수치, llms.txt 채택률, AI 검색 시장 통계), `manuscript/part2_us_seo_trends.md`(Search Console, PageSpeed Insights, Rich Results Test 최초 소개), `manuscript/part3_geo_deep_dive.md` 7장(GEO 체크리스트 미리보기, Bing 웹마스터 도구 AI Performance 예고)과 이어서 읽을 것. Part 5는 이 책 전체의 원칙을 실행 도구·로드맵·체크리스트로 압축하는 역할이므로, 새로운 개념 설명보다 "어디서 무엇을 확인하는가"에 집중한다.

## 1. 구글 서치 콘솔 "생성형 AI 성과 보고서" — 2026년 6월 출시

- **공식 발표**: 구글 서치 센트럴 블로그가 2026년 6월 3일 "Introducing Search Generative AI performance reports in Search Console" 발표. 서치 콘솔에 AI Overviews·AI 모드·Discover의 생성형 AI 노출을 별도로 볼 수 있는 전용 리포트 신설.
- **제공 지표**: 현재는 **임프레션(노출수)만 제공** — 페이지·국가·기기·날짜별로 나눠 볼 수 있음. 클릭수, CTR, 평균 게재순위, 쿼리 단위 데이터는 아직 없음(구글은 향후 추가 예정이라고만 언급, 구체적 일정 미공개).
- **데이터 시작 시점**: 2026년 5월 18일부터 — 소급 적용 없음.
- **중요한 전제**: 구글은 "AI 임프레션은 원래도 일반 실적 보고서(Performance Report)에 이미 포함돼 있었고, 이번에는 이를 별도로 분리해서 보여주는 것"이라고 설명. 즉 완전히 새로운 데이터가 아니라 "보기 편하게 분리한 것"에 가까움.
- **출시 배경**: 영국 경쟁시장청(CMA)이 2024년 디지털시장·경쟁·소비자법(DMCCA)에 따라 구글에 이 같은 투명성 도구 제공을 의무화한 것이 계기 중 하나로 언급됨.
- **롤아웃 현황(2026년 6월 기준)**: 우선 영국 소재 일부 웹사이트 운영자 대상으로 출시. 전 세계 확대 계획은 있으나 구체적 일정 미정 — **책 집필 시점 기준 한국 사업주 대부분은 아직 이 리포트를 볼 수 없을 가능성이 높다는 점을 명시해야 함.**
- 출처: [Google Search Central Blog(2026.6.3)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [CMSWire](https://www.cmswire.com/digital-experience/google-adds-ai-visibility-reports-to-search-console/), [PikaSEO](https://pikaseo.com/articles/google-search-console-ai-performance-reports-2026), [Weblumino](https://weblumino.com/introducing-search-generative-ai-performance-reports-in-search-console-2026/)

## 2. 빙 웹마스터 도구 "AI Performance" — 2026년 2월 정식 공개 프리뷰

- Part 3 4장에서 이미 예고한 내용의 세부 사항. **2026년 2월 11일** 마이크로소프트가 빙 웹마스터 도구에 AI Performance 리포트를 공개 프리뷰로 출시.
- **제공 지표**: 총 인용 수(Total citations), 일평균 인용된 페이지 수(Average cited pages), 그라운딩 쿼리(Grounding queries — AI가 콘텐츠를 검색·인용할 때 사용한 샘플 질의어), 페이지별 인용 활동(URL별 인용 횟수와 추이).
- **의의**: "Copilot과 빙 AI 답변이 실제로 어떤 페이지를 인용하는지 보여주는 최초의 무료 1차 도구"로 평가됨. 2026년 6월 빙은 의도(Intent)·주제(Topics)·인용 점유율(Citation Share)·비교(Compare) 기능을 추가로 확장.
- **구글 서치 콘솔과의 차이**: 구글 리포트가 임프레션(노출)만 제공하는 것과 달리, 빙 AI Performance는 출시 시점부터 "인용(citation)" 자체를 카운트한다는 점에서 한 단계 더 나아간 데이터를 제공. 다만 빙/코파일럿의 시장 점유율 자체가 구글보다 작다는 점은 감안해야 함(`general_notes.md`의 AI 검색 시장 점유율 참고).
- 출처: [Bing 웹마스터 블로그(2026.2)](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview), [Bing 웹마스터 블로그(2026.6 확장)](https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare), [Search Engine Land](https://searchengineland.com/bing-webmaster-tools-ai-performance-report-468751), [Search Engine Journal](https://www.searchenginejournal.com/bing-webmaster-tools-adds-ai-citation-performance-data/566874/)

## 3. 무료 기술 SEO 진단 도구 — 최소 구성

| 도구 | 성격 | 용도 |
|---|---|---|
| 구글 서치 콘솔 | 무료, 구글 공식 | 색인 현황, 검색 실적, (신규) AI 임프레션 리포트 |
| PageSpeed Insights | 무료, 구글 공식 | 실사용자 데이터(CrUX) 기반 Core Web Vitals 측정, 개선 제안 |
| 리치 결과 테스트(Rich Results Test) | 무료, 구글 공식 | 구조화 데이터 오류 검증, 구글 검색과 동일한 파서 사용 |
| 스크리밍 프로그(Screaming Frog SEO Spider) | 무료(500URL 제한)/유료 | 사이트 크롤링, 깨진 링크·중복 타이틀·캐노니컬 오류 등 기술적 문제 전수 점검 |
| 네이버 서치어드바이저 | 무료, 네이버 공식 | 국내 사이트 등록, 수집 현황, 구조화 데이터 검증(Part 4 참고) |

- 소규모 사이트라면 위 5종 무료 도구만으로도 기술적 SEO 점검의 대부분을 비용 없이 커버할 수 있다는 것이 다수 SEO 실무 가이드의 공통된 결론.
- 출처: [Screaming Frog 공식](https://www.screamingfrog.co.uk/seo-spider/), [The SEO Engine 비교 테스트](https://blog.theseoengine.com/free-seo-audit-tools-the-side-by-side-accuracy-test-revealing-what-each-tool-actually-catches-misses-and-gets-wrong), [Seeklab 소상공인용 무료 도구 비교](https://seeklab.io/blog/best-free-seo-audit-tools-for-small-business-in-2026-tested-and-compared/)

## 4. 유료 SEO 도구 — Ahrefs·Semrush 등 전통 진단 도구

- Ahrefs, Semrush 등은 키워드 순위 추적, 백링크 분석, 경쟁사 비교 등 전통 SEO 데이터베이스를 제공하는 유료 종합 도구(월 10만~20만 원대 기본 플랜부터 시작하는 경우가 많음). 이 책에서는 개별 가격을 단정적으로 제시하기보다 "종합 SEO 스위트"라는 카테고리로만 소개하고, 정확한 가격은 각 공식 사이트에서 확인하도록 안내.
- 참고로 Ahrefs 기본 플랜은 월 129달러부터 시작한다고 안내됨(2026년 기준, 변동 가능).

## 5. AI 인용(GEO) 모니터링 도구 — 신흥 카테고리

전통 SEO 도구가 "키워드 순위"를 추적한다면, 이 신흥 카테고리는 "ChatGPT·Perplexity·Gemini·구글 AI Overviews 등이 우리 브랜드를 얼마나 자주 언급·인용하는가"를 추적한다. 2025~2026년 사이 빠르게 성장한 영역이며, 아직 표준화된 측정 방법론이 없다는 점을 유의해야 한다.

| 도구 | 추적 엔진(플랜별 차이 있음) | 가격대(2026년 기준, 변동 가능) | 특징 |
|---|---|---|---|
| Otterly.AI | ChatGPT, Perplexity, 구글 AI Overviews/AI 모드, Gemini, 빙 Copilot | Lite $29~Premium $489/월 | 진입장벽이 가장 낮은 편, 25개 이상 온페이지 요소를 분석하는 GEO 감사(audit) 기능 |
| Peec AI | 6개 엔진(ChatGPT, Gemini, Claude, Perplexity, 구글 AI 모드 등, 플랜별 상이) | Starter €85~ / $99~ | 감성 분석(브랜드가 어떻게 "묘사"되는지)이 차별점, 지역·언어·프롬프트 클러스터별 세분화 |
| Semrush AI 툴킷 | 주요 AI 엔진 | Semrush 기존 구독에 포함/추가 | 2억 8,900만 건 이상의 AI 프롬프트 데이터베이스 보유(자체 발표), 기존 Semrush 사용자에게 자연스러운 확장 |
| Ahrefs Brand Radar | 구글 AI Overviews·AI 모드, ChatGPT, Perplexity, Gemini, MS Copilot (Claude·Grok 미지원) | 애드온 개별 $199/월, 6개 엔진 번들 $699/월(+ 기본 구독 필요) | 2억 6,000만 건 이상의 월간 프롬프트 기반, 브랜드 가시성 점수·점유율 제공, 가격대가 업계 평균(약 $337/월로 추정)의 2배 이상으로 고가 |
| Profound | 주요 엔진 전반 | 엔터프라이즈 중심, 별도 문의 | 엔터프라이즈급 모니터링·리포팅에 강점으로 평가 |

- **책에서의 서술 원칙**: 이 카테고리는 2025~2026년에 급성장한 신생 시장이라 도구별 가격·기능이 자주 바뀌고, "표준 측정 방법론"이 아직 없다는 점을 분명히 밝혀야 한다. 특정 도구를 추천하기보다 "이런 카테고리의 도구가 존재하고, 이런 기능을 제공한다"는 지도(map) 역할로 서술.
- 출처: [Semrush 블로그 — Best AI Visibility Tools](https://www.semrush.com/blog/best-ai-visibility-tools/), [Ahrefs Brand Radar 공식](https://ahrefs.com/brand-radar), [Ahrefs Brand Radar 가격 분석](https://www.tryanalyze.ai/blog/ahrefs-brand-radar-review), [Otterly.AI vs Peec AI 비교](https://www.tryanalyze.ai/blog/peec-ai-vs-otterly-ai), [Otterly.AI 공식](https://otterly.ai/)

## 6. llms.txt 생성·검증 도구

- `general_notes.md`에 정리된 대로 llms.txt 채택률은 10% 남짓으로 낮고 구글은 공식적으로 지원하지 않는다고 밝힌 상태 — 이 맥락에서 "생성 도구"를 소개하되 "필수 아님, 해두면 손해 없는 보조 수단" 톤을 유지해야 한다.
- llms.txt에는 공식 스키마가 없어 "검증(validation)"이 JSON-LD나 sitemap.xml만큼 엄격하지 않다는 점이 여러 자료에서 공통으로 지적됨.
- 무료 생성/검증 도구 예: llms-txt.io, llmstxtchecker.net, llmsvalidator.com, Rankability의 llms.txt 생성기 등. 대부분 도메인 입력 시 llms.txt 존재 여부 확인 + 표준 형식 준수 여부 체크 + 개선 제안을 제공.
- 출처: [llms-txt.io](https://llms-txt.io/), [llmstxtchecker.net](https://llmstxtchecker.net/), [LLM Pulse 2026 가이드](https://llmpulse.ai/blog/llms-txt-guide/)

## 7. 단계별 로드맵 참고 — "90일 플랜" 프레임워크

- 다수의 SEO 실무 가이드가 공통적으로 제시하는 3단계 구조: **1개월차(기술적 기반 다지기) → 2개월차(콘텐츠·온페이지 최적화) → 3개월차(권위 구축·확장)**.
- 1개월차 우선순위: 크롤링 오류 해결, Core Web Vitals 개선, 서치 콘솔/GA4 등 추적 체계 정비, "토픽 아키텍처"(주제 클러스터) 설계.
- 2개월차 우선순위: 신규 콘텐츠 제작보다 "순위권 근처인데 개선만 하면 되는" 기존 페이지부터 손보는 것이 효율적이라는 지적. 서치 콘솔에서 임프레션 증가를 조기 신호로 추적.
- 3개월차 우선순위: 답변 엔진 최적화(AEO) 콘텐츠 클러스터 배포, AI 학습 데이터로 활용될 만한 제3자 사이트에 언급·인용되는 것("인용 속도")을 목표로 확장.
- 성과가 나타나는 시점에 대한 업계의 일반적 관찰: 8주차부터 순위 변동, 10주차부터 클릭 증가, 12주차부터 전환 임팩트가 나타나는 경우가 많다고 보고되나, 이는 사이트 상태·경쟁 강도에 따라 크게 달라지는 일반론임을 밝혀야 함. 3개월차 시점 트래픽 증가폭은 보통 10~30% 수준(2차 자료 기준)으로, 극적인 반전을 기대하기보다 점진적 개선으로 접근해야 함.
- 이 책에서는 이 프레임워크를 "1~3개월/3~6개월/6개월 이상"이라는 국내 독자 친화적 구간으로 재구성해 적용(원 자료의 "3개월 완결"보다 다소 보수적인 기간 설정 — SEO/GEO 효과는 사이트 상태에 따라 훨씬 오래 걸릴 수 있다는 점을 반영).
- 출처: [SEO Sherpa 90일 플랜](https://seosherpa.com/seo-90-day-plan/), [Tarun Gehani SEO 로드맵](https://tarungehani.com/seo-guide/seo-roadmap/), [Shortlist.io 90일 체크리스트](https://shortlist.io/blog/seo-new-website-90-day-checklist/)

## 8. 실제로 검증된 경고 사례 — Chegg와 HubSpot

Part 1에서 BMW.de 클로킹 사건, JC Penney 링크 스킴 사건처럼 "제3자 보도로 검증된 실제 사례"를 다뤘던 원칙을 Part 5에서도 유지한다. 아래 두 사례는 벤더의 자체 홍보 자료가 아니라, 기업의 실적 발표·주요 언론 보도로 검증된 사례다.

### 사례 1: Chegg — AI 검색으로 인한 실제 기업 가치 붕괴

- 온라인 교육기업 Chegg는 2021년 초 주가가 113달러를 넘어 시가총액 145억 달러에 달했으나, 2023년 5월 2일 실적 발표에서 당시 CEO 댄 로젠스와이그가 "ChatGPT가 신규 고객 성장에 실질적으로 타격을 주고 있다"고 밝힌 직후 하루 만에 주가가 약 50% 폭락(시가총액 10억 달러 증발).
- 2025년 2월 Chegg는 구글을 상대로 소송을 제기, "구글의 AI Overviews가 자사 트래픽과 매출을 잠식했다"고 주장. 2025년 5월 22%, 10월 45%(388명) 추가 인력 감축을 단행.
- 2026년 초 기준 주가는 약 1달러 수준까지 하락, 39개월 만에 시가총액의 99%가 증발했다고 보도됨.
- 시사점: "AI 검색이 특정 카테고리(숙제 답안처럼 AI가 직접 답을 줄 수 있는 정보성 콘텐츠)에 의존하는 비즈니스 모델에 미치는 충격은 매우 빠르고 클 수 있다"는 것을 보여주는, 언론·기업 실적으로 검증된 사례.
- 출처: [CNBC(2025.2.24, 2025.10.27)](https://www.cnbc.com/2025/02/24/chegg-sues-google-for-hurting-traffic-as-it-considers-alternatives.html), [Forbes(2025.10.29)](https://www.forbes.com/sites/petercohan/2025/10/29/chegg-stock-down-99-learn-whether-ai-45-layoffs-make-chgg-a-buy/), [European Business Magazine](https://europeanbusinessmagazine.com/chegg-stock-collapse-chatgpt-ai-disruption-2026/)

### 사례 2: HubSpot — 최상급 SEO 팀도 예외가 아니다

- 마케팅 소프트웨어 기업 HubSpot의 월간 오가닉 방문자 수가 2024년 11월 약 1,350만에서 2024년 12월 700만 이하로 급감했고 이후 600만까지 추가 하락(Ahrefs 데이터 기준, Search Engine Land·airops 등 보도).
- HubSpot CEO 야미니 랑간은 실적 발표에서 "오가닉 검색 트래픽이 전 세계적으로 감소하고 있다", "AI Overviews가 답을 제공하면서 클릭으로 이어지는 사람이 줄고 있다"고 공식 언급.
- 원인 분석: HubSpot의 콘텐츠 전략이 "SEO 최적화하는 법" 같은 광범위한 주제 키워드에 크게 의존했는데, 이런 유형의 질의야말로 AI Overviews가 사이트 방문 없이 요약으로 충분히 답할 수 있는 영역이었다는 지적.
- 업계 반응: "HubSpot처럼 세계 최고 수준의 SEO 팀을 가진 회사도 이 정도로 타격을 받는다면, 우리 중 누구도 안전하지 않다"는 한 업계 분석가의 반응이 널리 인용됨.
- 시사점: 이 책에서 반복 강조하는 "임프레션·인용 중심 지표로 전환해야 한다"는 원칙(Part 2 5장)이 왜 필요한지 보여주는 실증 사례로 활용.
- 출처: [Search Engine Land](https://searchengineland.com/hubspot-seo-organic-traffic-drop-451096), [Alphametic](https://alphametic.com/hubspots-seo-crash-ai-overviews), [Airops](https://www.airops.com/blog/hubspot-seo)

## 9. 자주 발견되는 SEO/GEO 실수와 오해 (2026년 기준 업계 공통 지적)

- **"SEO는 한 번 하면 끝나는 일"이라는 오해**: 실무 가이드들이 공통적으로 "자동차 유지보수처럼 지속적인 과정"이라고 지적.
- **"AI가 쓴 콘텐츠는 무조건 페널티를 받는다"는 오해**: 구글의 공식 입장은 "콘텐츠가 어떻게 만들어졌는지가 아니라, 유용하고 신뢰할 수 있고 사람을 위한 콘텐츠인지가 기준"이라는 것 — Part 2에서 다룬 헬프풀 콘텐츠 업데이트 원칙과 일맥상통.
- **키워드 스터핑이 여전히 유효하다는 오해**: 여전히 낡은 조언으로 남아있는 경우가 많으나, 실제로는 역효과를 낼 수 있는 구식 전술(Part 1·Part 2에서 이미 다룬 원칙 재확인).
- **기술적 SEO(사이트 속도, 사이트맵, 깨진 링크, 구조화 데이터)를 경시하는 실수**: 콘텐츠에만 집중하고 기술적 기반을 방치하는 경우가 흔하다고 지적됨.
- **측정을 하지 않는 실수**: 서치 콘솔·GA4 같은 무료 도구조차 설치하지 않은 채 "SEO가 알아서 될 것"이라고 기대하는 경우.
- **모바일 최적화 소홀**: 전체 웹 트래픽의 60% 이상이 모바일에서 발생하고 구글이 모바일 우선 색인을 쓰는데도 모바일을 후순위로 미루는 경우.
- 출처: [SEO.com — Busting Common SEO Myths](https://www.seo.com/blog/seo-myths/), [K18 Digital(2026)](https://www.k18digital.com/post/seo-in-2026-what-actually-moves-theneedle-for-small-businesses)

## 리서치 시 유의사항 (Part 5 추가분)

1. AI 인용 모니터링 도구(Otterly.AI, Peec AI, Semrush AI 툴킷, Ahrefs Brand Radar 등)는 2025~2026년 급성장한 신생 카테고리 — 가격·기능이 매우 빠르게 바뀌므로 "본 리서치 시점(2026년 하반기) 기준"이라는 단서를 반드시 붙이고, 독자가 공식 페이지에서 최신 가격을 확인하도록 안내.
2. 구글 서치 콘솔의 생성형 AI 성과 보고서는 2026년 6월 기준 영국 일부 사이트에만 제한적으로 롤아웃된 상태 — 한국 독자 대부분이 아직 이용할 수 없을 가능성을 명시.
3. Chegg·HubSpot 사례는 벤더 자체 홍보가 아닌 언론·실적 발표 기반의 검증된 사례이므로, Part 4에서 다룬 "국내 GEO 사례는 대행사 홍보 자료"라는 주의사항과 대비해 "검증된 사실"로 명확히 구분해 서술 가능.
4. "90일 로드맵" 원자료는 미국 마케팅 블로그 기준의 낙관적 시나리오이므로, 이 책에서는 이를 그대로 옮기지 않고 "1~3개월/3~6개월/6개월 이상"으로 재구성하며 보수적으로 서술.

> 참고: 본 노트는 `research/general_notes.md`, `research/part2_notes.md`(Search Console/PageSpeed/Rich Results 최초 소개), `research/part3_notes.md`(GEO 체크리스트 미리보기, Bing AI Performance 예고)와 함께 사용할 것.
