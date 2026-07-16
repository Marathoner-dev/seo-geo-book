# Part 5 리서치 노트 — 실전 적용 가이드

> Part 1~4에서 이미 다룬 개념(E-E-A-T, Core Web Vitals, 구조화 데이터, GEO 콘텐츠 전략, robots.txt/llms.txt, 한국형 이중 최적화 등)은 여기서 재설명하지 않고, Part 5에 필요한 "도구·로드맵·사례·오해" 관련 신규 사실만 정리한다.

## 1. 자가진단에 활용할 근거 — 크롤 예산·인덱스 커버리지 등 Part 1~4에서 예고된 개념

- Part 1 3장에서 "크롤 예산(crawl budget)" 개념을 소개하며 "Part 5 체크리스트에서 다시 다룬다"고 예고함 — Google Search Console의 "페이지" 리포트(구 색인 생성 커버리지 리포트)에서 크롤링됨/인덱싱 제외 사유를 확인 가능. 공식 문서: [Google Search Central: Crawl budget management for large sites](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget)
- Part 3 7장에서 "GEO 실무 체크리스트 요약본"을 제시하며 "확장판은 Part 5에서" 예고 — 콘텐츠(통계·인용구·출처·키워드 자연스러움), 엔진 전략(엔진별 인용 확인), 크롤러 접근(robots.txt/llms.txt), 리스크 관리(투명성·과잉투자 경계) 4개 영역
- Part 3에서 Bing Webmaster Tools "AI Performance" 기능(2026.2 공개 프리뷰)을 "Part 5 도구 총정리에서 재론" 예고함 (출처: `research/part3_notes.md` 참고, [Bing Webmaster Blog 2026.2](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview))

## 2. 2026년 구글 서치 콘솔의 신규 AI 리포트 — "Search Generative AI 성과 보고서"

- **2026년 6월 3일**, 구글은 서치 콘솔에 **"Search Generative AI 성과 보고서(Search Generative AI performance reports)"**를 새로 도입한다고 공식 발표. 기존에 "성과" 리포트 안에서 필터 형태로만 볼 수 있던 AI Overviews 임프레션 데이터를, **별도의 전용 탭**으로 분리해 더 상세히 보여주는 방식으로 개편.
- 제공 범위: Search의 AI Overviews·AI Mode, Discover의 생성형 AI 기능까지 포함해 **임프레션**을 페이지별·국가별·기기별·날짜별(시간 단위~월 단위)로 세분화해 보여줌.
- **중요한 한계**: 2026년 7월 현재, 이 리포트는 **클릭·CTR·검색어(쿼리) 데이터는 아직 제공하지 않음** — "얼마나 노출됐는지"는 보여주지만 "그게 실제 트래픽으로 얼마나 이어졌는지"는 아직 알 수 없다는 뜻. 데이터도 **2026년 5월 18일 이후 구간부터만** 제공(과거 데이터 소급 불가).
- **롤아웃 상태**: 전체 사이트가 아니라 **일부 사이트를 대상으로 단계적으로 출시 중**이며, 2026년 6월 기준 영국(UK) 소재 일부 웹사이트 소유자부터 우선 확대되고 있는 것으로 파악됨. 즉 이 책을 쓰는 시점(2026년 7월) 기준 한국 사업자 대다수는 아직 이 기능에 접근하지 못할 가능성이 높음 — 책에는 "곧 전체 확대 예정이나 아직 제한적 롤아웃 중"이라고 균형 있게 서술.
- 출처: [Google Search Central Blog(2026.6.3) — Introducing Search Generative AI performance reports](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)(1차, 공식 발표. 2026.7.16 확인), 2차 해설: [pikaseo.com](https://pikaseo.com/articles/google-search-console-ai-performance-reports-2026), [theadfirm.net](https://www.theadfirm.net/google-search-console-now-shows-ai-overview-pages-a-practical-read-on-what-the-data-can-and-cant-tell-you/), [senswit.com](https://senswit.com/blog/search-generative-ai-performance-reports-search-console-2026)

## 3. 무료 기술적 SEO 진단 도구

- **Google Search Console(무료, 공식)**: 색인 생성 커버리지(어떤 페이지가 인덱싱/제외됐는지, 제외 사유), URL 검사 도구(구글봇이 실제로 페이지를 어떻게 렌더링하는지, 차단된 리소스·자바스크립트 오류 확인), Core Web Vitals 리포트(실사용자 데이터 기반 LCP/INP/CLS, 모바일·데스크톱 구분). "구글이 실제로 우리 사이트를 어떻게 보는지" 확인할 수 있는 유일한 1차 데이터 소스라는 점이 다른 유료 도구와의 결정적 차이.
- **PageSpeed Insights(무료, 공식)**: 실제 크롬 사용자 데이터(필드 데이터) 기반으로 페이지 로딩 성능을 측정하고, Core Web Vitals 개선을 위한 구체적 권장사항을 제시.
- **Screaming Frog SEO Spider(무료 버전: URL 500개까지 크롤링 가능, 유료 버전 연 259파운드)**: 사이트 전체를 크롤링해 깨진 링크, 중복 콘텐츠, 누락된 메타 태그 등을 찾아내는 업계 표준 데스크톱 크롤러. 소규모 사이트(500페이지 이하)는 무료 버전만으로 충분.
- **네이버 서치어드바이저(무료, 공식)**: Part 4에서 다룬 대로 사이트 등록·사이트맵 제출·검색 반영 현황 확인용 (한국 특화, 반드시 별도 등록 필요)
- 출처: [Screaming Frog 공식](https://www.screamingfrog.co.uk/seo-spider/), [Google Search Console 공식 문서](https://developers.google.com/search/docs), 2차 종합: [ighenatt.es(2026)](https://ighenatt.es/en/blog/seo-audit-tools-2026/), [joinindexed.com](https://www.joinindexed.com/blog/best-seo-audit-tools-in-2026-free-paid-compared), 2026.7.16 확인

## 4. 구조화 데이터 검증 도구

- **Google Rich Results Test(무료, 공식)**: 페이지가 구글의 리치 결과(별점, FAQ, 상품 정보 등)로 노출될 자격을 갖췄는지 확인하는 구글 공식 도구. 구조화 데이터 점검의 출발점으로 구글이 직접 권장.
- **Schema Markup Validator(schema.org 산하, 무료)**: 구글이 예전 자체 운영하던 구조화 데이터 테스트 도구를 스키마닷오르그(Schema.org) 쪽으로 이관해 만든 범용 검증 도구. 구글 전용 검증이 아니라 Schema.org 문법 자체의 정합성(JSON-LD, 마이크로데이터, RDFa 모두 지원)을 확인.
- **권장 점검 순서(2026 기준 실무 워크플로)**: ① Schema.org 문법 오류부터 Schema Markup Validator로 제거 → ② Rich Results Test로 구글이 실제로 어떤 리치 결과 자격을 인식하는지 확인 → ③ Search Console에서 실제 노출 현황(향상 리포트)을 주기적으로 재확인. 세 단계를 순서대로 거치는 "체이닝(chained check)" 방식이 권장됨.
- 출처: [Google Search Central: Schema Markup Testing Tool 안내](https://developers.google.com/search/docs/appearance/structured-data), 2차: [schemavalidator.org 가이드](https://schemavalidator.org/guides/structured-data-testing-tool), 2026.7.16 확인

## 5. AI 인용 모니터링(GEO 전용) 도구 — 유료 중심 신흥 시장

⚠️ 이 카테고리는 2024~2026년 사이 급성장한 신생 시장으로, 아직 업계 표준 측정 방법론이 없다(Part 2 4장 "논쟁 3" 참고). 가격·기능은 벤더 자체 공개 자료 기준이며 빠르게 바뀔 수 있다는 점을 책에 명시.

| 도구 | 성격 | 가격대(2026년 기준, 벤더 공개가) | 비고 |
|---|---|---|---|
| Otterly.AI | 입문형, ChatGPT·Google AI Overviews·Perplexity·Copilot 등 다중 엔진 추적 | Lite $29/월(프롬프트 15개)~Premium $489/월 | 소상공인·1인 마케터 진입 장벽이 상대적으로 낮음 |
| Peec AI | 중견기업형 분석 플랫폼 | Starter €89/월(프롬프트 25개)~Pro €199/월 | 유럽계 스타트업, 빠른 성장(투자 유치 보도 있음) |
| Profound | 엔터프라이즈급 | $499/월~ (Starter·Growth 요금은 비공개) | 대기업·대행사 대상, 카테고리 리더로 소개되는 경우多 |
| Rankscale | 크레딧 기반, 저가형 | Essentials $20/월~ | 가격 경쟁력 강조, 무료 체험 제공 |
| Bing Webmaster Tools "AI Performance" | **무료·공식** | 무료 | Copilot/Bing AI 요약 인용 빈도 확인 (2026.2 공개 프리뷰, Part 3 참고) |
| Google Search Console "Search Generative AI 성과 보고서" | **무료·공식** | 무료 | 위 2번 항목 참고, 2026.7 기준 제한적 롤아웃 |

- 핵심 시사점: 소상공인·중소사업자는 **무료 공식 도구(GSC, Bing Webmaster Tools)부터 먼저 활용**하고, 예산 여유가 있을 때 Otterly.AI 같은 입문형 유료 도구로 확장하는 순서를 권장. "AI 인용 추적 도구마다 추적하는 데이터셋이 최대 40%까지 차이 난다"는 지적도 있어(Part 3 4장 참고), 도구 하나의 수치만으로 전체를 판단하지 않는 것이 중요.
- 출처: [otterly.ai 자체 비교 블로그](https://otterly.ai/blog/10-best-ai-search-monitoring-and-llm-monitoring-solutions/), [surmado.com](https://www.surmado.com/blog/best-ai-visibility-tools-2026), [tryanalyze.ai](https://www.tryanalyze.ai/blog/peec-ai-vs-otterly-ai), [geoptie.com](https://geoptie.com/blog/best-rankscale-ai-alternatives) — 모두 벤더 비교 블로그(2차, 상업적 편향 가능성 유의), 2026.7.16 확인

## 6. 국내(한국) 키워드 조사 도구

- **블랙키위(blackkiwi.net)**: 네이버 키워드 검색량, 월간 콘텐츠 발행량, 콘텐츠 포화 지수 등을 조회하는 국내 서비스. 무료 조회 + 유료 플랜 병행.
- **웨어이즈포스트(whereispost.com)**: 네이버 키워드 검색량(PC/모바일 구분), 블로그 포스트 수, 경쟁도, 블로그 검색 노출 순위를 함께 조회. 형태소 분석기 기반 키워드 빈도·세부 키워드 조합 기능 포함.
- 시사점: 구글 키워드 도구(Google Keyword Planner 등)는 네이버 검색량을 반영하지 않으므로, 네이버 비중이 높은 국내 사업자는 이런 국내 특화 도구를 별도로 병행해야 함(Part 4의 이중 최적화 원칙과 연결).
- 출처: [blackkiwi.net](https://blackkiwi.net/), [whereispost.com](https://whereispost.com/keyword), 2026.7.16 확인

## 7. 구조화 데이터 도입 효과 — 구글 공식 사례 모음

구글 공식 문서(Google Search Central, 구조화 데이터 소개 문서)에 소개된 사례들. 모두 대형 퍼블리셔·플랫폼 기업 사례이며, 소상공인에게 동일한 수치가 재현된다고 볼 수는 없으나 "구조화 데이터가 실제로 CTR·트래픽에 영향을 줄 수 있다"는 방향성을 뒷받침하는 근거로 인용 가능:

- **Rotten Tomatoes**: 약 10만 개 페이지에 구조화 데이터 적용 후, 미적용 페이지 대비 **CTR 25% 상승**
- **Food Network**: 페이지의 80%에 검색 기능(리치 결과)을 활성화한 결과 **방문자 35% 증가**
- **Nestlé**: 리치 결과로 노출된 페이지가 그렇지 않은 페이지보다 **CTR 82% 높음**
- **Rakuten**: 레시피 페이지 트래픽 **2.7배 증가**, 평균 체류시간 **1.5배 증가**
- **Jobrapido**: Google for Jobs 도입 후 오가닉 유입 신규 가입 **270% 증가**(스페인·나이지리아·남아공 등 복수 국가에서 오가닉 트래픽 115% 증가)
- 서술 원칙: 이 수치들은 구글이 자사 문서에서 소개하는 사례로, **표본 선정 편향(구글이 성공 사례만 선별해 소개했을 가능성)**을 감안해서 읽어야 한다. "구조화 데이터를 적용하면 반드시 이만큼 오른다"가 아니라 "일부 대형 사례에서 이 정도 효과가 보고된 바 있다"는 톤으로 서술.
- 출처: [Google Search Central: Intro to structured data markup](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)(1차, 구글 공식), 2026.7.16 확인 — ※ developers.google.com/search/case-studies 원 사례 페이지는 접근 제한(403)으로 직접 확인 불가, 위 구조화 데이터 소개 문서에 인용된 수치를 사용

## 8. AI Overviews로 인한 트래픽 변화 — 최근 데이터(주의해서 인용)

- Ahrefs 자체 데이터 기준, AI Overviews가 노출되는 검색 결과 비율이 **2025년 12월 34.5% → 2026년 3월 48%**로 3개월 새 58% 급증했다고 보도됨(2차 인용, Ahrefs 원 자료 직접 확인은 못함).
- AI Overviews가 노출되는 검색어에서는 클릭률이 15~89%까지 하락한다는 조사가 있는 반면, **AI Overviews 안에서 실제로 인용된 브랜드는 그렇지 않은 브랜드보다 오가닉 클릭 35%, 유료 클릭 91% 더 받는다**는 조사도 존재 — 두 수치를 함께 봐야 "AI 검색 시대에는 인용 여부 자체가 승부처"라는 이 책의 핵심 메시지(Part 2, Part 3)와 일관되게 연결됨.
- ⚠️ "AI Overview 노출 지면에서 유입된 방문자의 전환율이 일반 검색 대비 23배"라는 식의 수치나, 특정 지역 소매업체의 "트래픽 72% 하락 후 120일 만에 118% 회복" 같은 개별 사례는 **대행사·마케팅 블로그의 자체 홍보성 사례로, 제3자 검증이 확인되지 않아 이 책 본문에는 직접 인용하지 않기로 함**(Part 4의 "국내 GEO 성공사례를 읽는 법" 박스와 동일한 원칙 적용).
- 출처: [digitalapplied.com(2026)](https://www.digitalapplied.com/blog/google-ai-overviews-surge-58-percent-queries-seo-impact), [loamly.ai State of AI Traffic 2026](https://www.loamly.ai/blog/state-of-ai-traffic-2026-benchmark-report) — 모두 마케팅 대행사·SaaS 벤더 발행 2차 자료, 인용 시 "~라는 조사·보도가 있다"는 톤 유지, 2026.7.16 확인

## 9. AI 크롤러 관리 실무 — Part 3 robots.txt 논의의 실행 체크리스트용 보강

- 학습용 크롤러(모델 훈련 목적)와 검색·답변용 크롤러(실시간 답변 생성 목적)를 구분해서 robots.txt를 설계하는 것이 2026년 기준 실무 표준으로 자리잡는 중: 예) GPTBot(OpenAI 학습용) vs OAI-SearchBot·ChatGPT-User(OpenAI 검색·답변용), ClaudeBot(Anthropic 학습용) vs Claude-SearchBot·Claude-User(Anthropic 검색·답변용)
- 실무 함정: robots.txt를 수정해도 **CDN(콘텐츠 전송 네트워크) 설정이 이를 무시하고 있는 경우**가 실제로 AI 검색 노출 실패의 상당 부분을 차지한다는 지적 — robots.txt 파일 수정 후 반드시 CDN단에서 실제로 반영되는지 별도 확인 필요.
- 다수 AI 크롤러 중 일부(예: 중국계 Bytespider)는 disallow 지시를 사실상 무시한다는 보고가 있어(2024년 HAProxy 조사 인용), robots.txt만으로 완벽한 차단을 담보할 수 없다는 한계도 균형 있게 서술.
- 출처: [mersel.ai(2026)](https://www.mersel.ai/blog/how-to-block-or-allow-ai-bots-on-your-website), [witscode.com](https://witscode.com/blogs/robots-txt-strategy-2026-managing-ai-crawlers) — 모두 2차 해설 블로그, 2026.7.16 확인. HAProxy Bytespider 관련 원 데이터는 2024년 발표로 다소 오래된 자료임을 명시.

## 10. 일반적인 SEO/GEO 오해 — 2026년 업계 논의 정리

- **"AI가 SEO를 완전히 대체했다"는 주장**: 다수 업계 해설은 이를 과장으로 지적 — AI가 정보 제공 방식을 바꾸고 있을 뿐, 검색 자체가 사라지는 것은 아니라는 시각이 우세. (Part 1 6장, Part 2 6장에서 이미 다룬 "제로클릭 논쟁"과 같은 맥락)
- **"키워드는 더 이상 중요하지 않다"는 오해**: 검색엔진·AI 모두 여전히 키워드를 주제 파악의 신호로 사용하므로, "키워드를 억지로 반복하는 것"과 "키워드 자체가 무의미해진 것"을 혼동하면 안 됨
- **"AI가 쓴 콘텐츠는 무조건 페널티를 받는다"는 오해**: 구글은 콘텐츠 생성 방식(사람/AI)이 아니라 품질·독창성·유용성을 기준으로 평가한다고 공식적으로 밝혀왔음(Part 2 1장 Helpful Content 관련 서술과 연결)
- **"콘텐츠는 한 번 발행하면 끝"이라는 오해**: 알고리즘·이용자 기대·트렌드가 계속 바뀌므로 콘텐츠를 발행 후 방치하면 빠르게 낡아짐. 정기적인 업데이트·성과 측정이 필요
- **"AI 검색 최적화는 기존 SEO의 더 빠른 버전일 뿐"이라는 오해**: 순위 확보 전술이 AI 인용을 자동으로 보장하지 않는다는 것이 2026년 업계의 공통된 지적 — 키워드 랭킹과 AI 인용은 서로 다른 게임이라는 인식이 확산 중(Part 3의 GEO vs SEO 구분과 직접 연결)
- **"권위는 한 채널만 잘 관리하면 쌓인다"는 오해**: AI 시스템은 여러 출처에 걸친 반복·일관성을 신뢰 신호로 보는 경향이 있다는 지적 — 한 채널 집중보다 여러 채널에 걸친 일관된 메시지가 중요
- 출처: [forbes.com(2026.3.9) — Council Post: The Biggest Mistake Companies Make With AI Search Is Treating It Like SEO](https://www.forbes.com/councils/forbesbusinesscouncil/2026/03/09/the-biggest-mistake-companies-make-with-ai-search-is-treating-it-like-seo/), [poddigital.co.uk](https://www.poddigital.co.uk/digital-marketing-news/the-most-popular-seo-myths-you-should-ignore/), [onefirefly.com](https://onefirefly.com/expertise/blog/seo-myths-2026-whats-true-about-ai) — 2차 업계 해설, 2026.7.16 확인

## 11. 단계별 로드맵 구성 원칙 (책 자체 구성, 별도 출처 불요)

- 1~3개월(즉시 실행 가능·저비용): 자가진단 체크리스트 완료, GSC·네이버 서치어드바이저 등록, 명백한 기술적 오류(깨진 링크, 누락된 메타 태그, 모바일 미대응) 수정, 구조화 데이터 기초 마크업 적용
- 3~6개월(콘텐츠·구조 투자): E-E-A-T 신호 보강(저자 정보, 출처 명시), 핵심 페이지에 통계·인용구·외부출처 보강(Part 3 GEO 전략), robots.txt/llms.txt 재설계, Core Web Vitals 개선
- 6개월 이상(지속·고도화): AI 인용 모니터링 도구 도입 검토, 업종별 버티컬 전략 고도화, 정기적 콘텐츠 갱신 사이클 구축, 구글·네이버 이중 최적화 체계 정착
- 이 구성은 Part 5 본문에서 저자가 앞선 Part 1~4의 내용을 실행 우선순위 순으로 재배열한 것으로, 별도의 외부 출처가 필요한 통계적 주장이 아님을 명시.

> **참고**: 위 항목 중 유료 도구 가격·기능은 벤더가 직접 공개한 자료 기준이며, 출간 후 변동 가능성이 높음 — 최종 원고에는 "2026년 기준"이라는 시점을 명시하고 최신 가격은 각 서비스 공식 홈페이지 확인을 권장하는 문구를 포함할 것.
