# Part 5 리서치 노트 — 실전 적용 가이드

> 리서치 시점: 2026년 7월. 도구 가격·기능은 변동이 빠른 영역이므로 책에는 "2026년 상반기 기준"을 명시하고, 출간 전 편집 단계에서 벤더 공식 페이지 재확인을 권장.

## 1. 무료 SEO/기술 진단 도구 (2026년 기준)

- **구글 서치 콘솔(Google Search Console, GSC)**: 무료, 구글 공식 도구. 검색어별 노출수·클릭수·CTR·평균 순위(퍼포먼스 리포트), URL 검사 도구(색인 상태·정규 URL·렌더링 확인), Core Web Vitals 리포트, 사이트맵 제출/크롤링 통계, 수동 조치·보안 이슈 확인. 데이터는 사이트 인증 이후부터 최대 16개월 보관.
  - **2026년 신규 기능 — "생성형 AI 검색 성과 보고서"**: 2026년 6월 3일, 구글이 공식 발표. AI Overviews·AI Mode·생성형 Discover 노출을 일반 검색과 분리해서 별도로 보여주는 최초의 기능. 노출수, 노출된 페이지, 국가, 기기, 기간을 확인 가능. 다만 **클릭수·CTR·검색어별 세부 데이터는 아직 제공하지 않음**(구글은 "피드백에 따라 지표를 추가할 수 있다"고만 언급, 확정 로드맵 없음). 데이터는 2026년 5월 18일부터 집계 시작, 과거 데이터 소급 제공 없음. 일부 사이트(영국 소재 사이트부터)부터 단계적으로 롤아웃 중, 2026년 7월 현재 전면 적용 아님. 동시에 AI Overviews/AI Mode/생성형 Discover에서 콘텐츠를 제외할 수 있는 **발행자용 옵트아웃 토글**도 함께 도입(기존 Google-Extended, nosnippet과는 별개 설정). 출처: [Google Search Central Blog, 2026.6](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [Search Engine Land](https://searchengineland.com/google-search-console-ai-performance-reports-and-controls-to-block-your-content-in-ai-responses-479298), [Search Engine Roundtable](https://www.seroundtable.com/google-ai-performance-report-blocking-controls-41443.html)

- **빙 웹마스터 도구(Bing Webmaster Tools)**: 무료, 마이크로소프트 공식. 색인/크롤링 관리, XML 사이트맵, 백링크 분석, 키워드 데이터 등 전통 기능에 더해, **2026년 2월 "AI Performance" 리포트**(퍼블릭 프리뷰)를 도입해 코파일럿과 빙 AI 요약에서 어떤 URL이 얼마나 인용되는지 추적 가능. 2026년 6월에는 **Intents(정보/상업/탐색/학습·해결/리서치/생성/로컬 등 검색 의도 분류), Topics(주제별 인용 클러스터), Citation Share(특정 검색어에서 경쟁사 대비 내 인용 점유율), Compare(시간대별 인용 추이 비교)** 4개 기능이 추가되어, 2026년 중반 기준 구글 GSC의 AI 리포트보다 오히려 더 세밀한 경쟁 비교 기능을 갖춘 상태. 출처: [Bing Webmaster Blog, 2026.2](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview), [Bing Search Blog, 2026.6](https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare)

- **PageSpeed Insights(PSI) / Core Web Vitals 리포트**: 무료(pagespeed.web.dev), 로그인 불필요. 실사용자 데이터(CrUX 필드 데이터, 트래픽이 충분한 URL/도메인만 제공)와 실험실 진단(Lighthouse 기반) 두 가지를 함께 보여줌. LCP·CLS·INP(2024년 FID를 대체한 반응성 지표, 2026년 현재도 표준) 세 지표를 측정. 실제 랭킹 시스템이 참고하는 CrUX 데이터를 직접 확인할 수 있는 유일한 무료 도구. 출처: [Search Console 고객센터 – Core Web Vitals 보고서](https://support.google.com/webmasters/answer/9205520)

- **리치 결과 테스트(Rich Results Test) / 스키마 마크업 검증기**: 무료, 구글. 리치 결과 테스트(search.google.com/test/rich-results)는 구글이 지원하는 약 30개 리치 결과 유형 적합성만 검사하고, 스키마 마크업 검증기는 800개 이상의 schema.org 전체 어휘 기준으로 범용 검증. JSON-LD·RDFa·Microdata 형식 모두 지원. "오류(리치 결과 자격 자체를 막음)"와 "경고(있으면 좋지만 필수는 아닌 속성 누락)"를 구분해서 표시. 출처: [Google Search Central – 구조화 데이터 문서](https://developers.google.com/search/docs/appearance/structured-data)

- **스크리밍 프로그(Screaming Frog SEO Spider)**: 무료 버전은 **크롤당 500개 URL로 제한**, 크롤 저장·자바스크립트 렌더링·예약 실행·GA/GSC 연동·고급 설정 불가(기간 제한 없이 영구 무료, 소규모 사이트 점검용). 유료는 라이선스당 연 **£199/약 259달러**(JS 렌더링, 예약 실행, GA/GSC 연동, 커스텀 추출, AI 크롤링 기능 포함), 5개 이상 구매 시 개당 약 245달러, 10개 이상 약 232달러, 20개 이상 약 219달러로 할인. 출처: [Screaming Frog 공식 가격 페이지](https://www.screamingfrog.co.uk/seo-spider/pricing/) (자동 접근이 차단되어 2차 가격 비교 사이트로 교차 확인)

- **에이렙스 웹마스터 도구(Ahrefs Webmaster Tools, 무료)**: 유료 Ahrefs와 별개의 무료 도구. 소유권 인증된 사이트에 한해 사이트 감사(170개 이상 기술·온페이지 점검), 사이트 익스플로러(본인 도메인의 백링크·키워드 최대 1,000개까지 확인), Ahrefs 웹 분석 제공. 인증된 프로젝트당 월 5,000 크롤 크레딧, 인증 사이트 수 제한 없음, 카드 등록 불필요. 경쟁사 백링크·키워드는 유료 플랜에서만 확인 가능. 출처: [Ahrefs Webmaster Tools](https://ahrefs.com/webmaster-tools)

- **어버서제스트(Ubersuggest)**: 2026년 기준 영구 무료 플랜은 사실상 없고, 7일 무료 체험 + 일부 무료 일일 검색만 제공. 유료는 개인 월 29달러, 비즈니스 49달러, 엔터프라이즈/에이전시 99달러, 평생 이용권(일회성)은 각각 290/490/990달러. 2차 가격비교 사이트 기준 수치로, 정식 출간 전 벤더 페이지 재확인 권장.

## 2. 유료 SEO 도구 지형 (2026년, 대표 4종)

| 도구 | 2026년 가격대(추정) | 가장 강한 용도 |
|---|---|---|
| Ahrefs | Starter $29/월(크레딧 100) ~ Lite $129/월 ~ Standard $249/월 ~ Advanced $449/월 ~ Enterprise $1,499/월. 연간 결제 시 약 2개월분 할인 | 백링크 분석 — 업계에서 가장 방대하고 최신성 높은 백링크 데이터베이스로 평가받음 |
| SEMrush | Pro $129.95/월, Guru $249.95/월, Business $499.95/월(연간 결제 시 약 17% 할인) | SEO+PPC+콘텐츠 마케팅+소셜 추적까지 아우르는 올인원 스위트, 경쟁사 분석에 강점 |
| Moz Pro | 등급별 상이(예: Medium 약 $143/월, Large 약 3,000개 키워드 추적) | 도메인 오소리티(DA) — 구글의 공식 랭킹 요소는 아니지만 업계 표준처럼 쓰이는 사이트 권위 지표를 만든 원조. SEMrush/Ahrefs보다 단순해 초심자·소상공인에 적합 |
| Screaming Frog(유료) | 연 $259(라이선스당) | 심층 기술/온페이지 크롤링 — 깨진 링크, 리다이렉트 체인, 중복 콘텐츠, 구조화 데이터 검증, 로그파일 분석. SaaS가 아닌 데스크톱 설치형 |

> 주의: 위 가격은 벤더 자체 공식 페이지가 아닌 2차 가격비교 블로그(ThatMarketingBuddy 등)로 교차 확인한 추정치. SaaS 가격은 자주 바뀌므로, 출간 전 편집 단계에서 각 벤더 공식 페이지 재확인 필요.

## 3. AI 인용/GEO 모니터링 도구 (가장 새롭고 가장 미성숙한 카테고리)

**책에 반드시 담아야 할 균형 잡힌 시각**: 이 카테고리("AI 가시성", "AEO", "GEO 추적" 도구)는 2024년 이전에는 사실상 존재하지 않았고, 2026년 현재도 방법론이 벤더마다 표준화되어 있지 않다.

- Digiday 보도(2026): "마케터들이 값비싼 AI 가시성 도구에 의문을 제기한다 — 일관되지 않은 결과가 회의론을 부추긴다"는 제목으로, 이 분야가 2025년 여름~2026년 봄 사이 3억 달러 이상의 투자를 유치했지만 벤더 간 측정 방법론이 통일되어 있지 않다고 지적. 출처: [Digiday, 2026](https://digiday.com/marketing/marketers-question-expensive-ai-visibility-tools-as-inconsistent-results-fuel-skepticism/)
- Search Engine Journal 보도(2026): ChatGPT·Claude·Google AI를 대상으로 약 3,000회에 걸쳐 동일 프롬프트를 반복 실행한 연구에서, 같은 프롬프트가 같은 브랜드 목록을 다시 반환할 확률이 "100번 중 1번도 안 될 정도"로 낮았고, 같은 데이터라도 측정 방법(언급 기반 20%, 위치가중 16.8%, 인용 기반 31.4%)에 따라 "점유율" 수치가 크게 달라졌다고 보고. 결론적으로 AI 가시성 순위는 "대부분 통계적 잡음"에 가깝다는 것. 출처: [Search Engine Journal, 2026](https://www.searchenginejournal.com/ai-visibility-rankings-arent-stable-new-research-shows-its-mostly-statistical-noise/581905/)
- 책에서의 시사점: 이런 도구는 "정밀한 측정기"가 아니라 "방향성 참고 자료"로 다뤄야 하며, 단발성 측정이 아니라 반복 샘플링을 통한 추세 관찰이 중요하다고 명확히 안내.

**개별 도구(이름과 실제 측정 대상, 확인된 가격)**:

- **Profound**: 엔터프라이즈 대상, 약 1,550억 원(1.55억 달러) 투자 유치, 기업가치 약 10억 달러 추정, 포춘 500대 기업 다수 고객. 공개 가격 없음(영업 문의 전용), 3자 추정 기준 월 200만~500만 원 이상. ChatGPT·Perplexity·Claude·Gemini·Grok·코파일럿·Meta AI·DeepSeek·구글 AI Overviews를 모두 추적, AI 크롤러 행동 분석("Agent Analytics")과 SOC 2 Type II 인증 포함.
- **Peec AI**: 미드마켓 대상 급성장 도구로 소개됨(투자 유치 약 3,900만 달러, 10개월 만에 연환산매출 400만 달러 이상이라는 보도). 정확한 가격은 이번 리서치에서 확인되지 않음, 출간 전 벤더 사이트 확인 필요.
- **Otterly.AI**: 가장 접근성 높은 자가서비스형. Lite $29/월(프롬프트 15개, 4개 엔진, 50개국 이상 추적, GEO 감사 1,000건), Standard $189/월(프롬프트 100개, API, MCP 서버, Looker Studio 연동), Premium $489/월(프롬프트 400개, 감사 10,000건, API 요청 5,000건). 구글 AI Mode/Gemini 추적은 등급별 별도 부가요금($9~149/월). ChatGPT·Perplexity·구글 AI Overviews·Gemini·코파일럿에서 AI 응답 전문, 인용된 도메인, 브랜드 언급 위치·감성까지 캡처. 개별 페이지의 인용 가능성을 점수화하는 "GEO 감사" 기능 포함. 출처: [Otterly.AI 공식 가격 페이지](https://otterly.ai/pricing)
- **에이렙스 브랜드 레이더(Ahrefs Brand Radar)**: 별도 회사가 아니라 Ahrefs 내 부가 기능. 무료 체크 도구(가입 불필요) + 유료 상시 모니터링. 자체 키워드 데이터베이스(추적 키워드 287억 개)를 구글 "관련 질문(PAA)" 데이터로 확장한 "Fanout" 방식으로 약 4억 500만 개의 "검색 기반 프롬프트"를 모델링했다고 주장(벤더 자체 발표, 독립 검증 없음). 구글 AI Overviews·AI Mode·ChatGPT·Perplexity·Gemini·코파일럿 커버.
- **Semrush AI Visibility Toolkit**: 벤더 발표 기준 2억 8,900만 건 이상의 AI 검색어를 커버한다는 "프롬프트 데이터베이스" 보유(역시 벤더 자체 발표치). 구글 AI Overviews·AI Mode·Gemini·ChatGPT 커버("추가 플랫폼 예정"). 경쟁사 중앙값 대비 브랜드 언급 빈도를 점수화한 "AI Visibility Score" 및 ChatGPT Search·구글 AI Mode 대상 일일 "프롬프트 추적" 기능 제공. 무료 제한형 체커도 있음.

> **책에서의 결론**: 도구 이름과 기능은 정확히 소개하되, (1) 상위권 도구(Profound 등)는 가격이 비공개·영업 게이트 방식이고, (2) 벤더마다 방법론이 달라 같은 브랜드도 도구별로 전혀 다른 "가시성 점수"가 나올 수 있으며, (3) 단발 측정은 잡음에 가까우므로 반복 측정이 필수라는 점을 명확히 캐비어트로 붙인다.

## 4. 자주 하는 실수와 오해

1. **상관관계를 인과관계로 착각**: "이미지가 많은 사이트일수록 순위가 높다" 같은 대규모 상관관계 연구가 마치 "이렇게 하면 순위가 오른다"는 인과 공식처럼 소비되는 경우가 많음. 실제로는 숨은 제3의 변수(예: 이미지 최적화를 신경 쓰는 사이트는 콘텐츠 품질도 함께 높은 경향)가 진짜 원인일 수 있음. 구글이 밝힌 200개 이상의 랭킹 요소를 고려하면 단일 변수 상관관계 연구는 본질적으로 불완전. 출처: [Search Engine Journal](https://www.searchenginejournal.com/correlation-causation-seo/382735/)

2. **AI 생성 콘텐츠를 무편집으로 대량 게시**: 구글 공식 입장은 "AI 생성 콘텐츠 자체를 금지하지 않는다"이며, 실제 정책 대상은 **"스케일드 콘텐츠 남용(scaled content abuse)"** — 사람이 만들었든 AI가 만들었든 "이용자에게 가치를 거의 주지 않으면서 순위 조작을 목적으로 대량 페이지를 생성하는 행위"임. 출처: [Google Search Central – 생성형 AI 콘텐츠 가이드](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content), [2023년 원 정책 발표](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content). 별도로 **"사이트 평판 남용(site reputation abuse, 일명 parasite SEO)"** 정책이 2024년 11월 공식화되어, 신뢰도 높은 사이트가 관리 감독 없는 제3자 콘텐츠를 호스팅해 순위 신뢰도를 빌리는 행위를 단속. 2025년 8월 스팸 업데이트를 거치며 수동 조치에서 알고리즘 기반 단속으로 확대.

3. **여전한 키워드 스터핑**: 10년 넘게 알려진 문제임에도 2026년까지 실무 현장에서 반복적으로 발견된다는 업계 실무자들의 공통된 지적(다수 실무 블로그 취합, 단일 연구는 아님).

4. **백링크 관련 통설**: (a) "링크는 많을수록 좋다" — 틀림, 신뢰도 높은 사이트의 링크 하나가 저품질 디렉토리 수백 개보다 강력함. (b) "이제 백링크는 의미 없다" — 틀림, 여전히 가장 강력한 랭킹 신호 중 하나로 꼽힘. (c) "아무 백링크나 도움이 된다" — 틀림, 펭귄(현재는 코어 알고리즘에 통합)이 조작성 링크 스킴에 페널티를 부과. (d) 백링크만으로는 순위를 보장하지 못하며 콘텐츠 품질·페이지 경험·주제 권위와 함께 작동함.

5. **llms.txt: 채택은 늘고 있지만 효과는 미검증**: 2026년 6월 기준 상위 1,000개 사이트 중 llms.txt를 실제로 게시한 비율은 **8.7%**에 불과하며, 흥미롭게도 고트래픽 사이트(8.27%)가 중간 트래픽 사이트(1,001~5,000위, 10.54%)보다 오히려 채택률이 낮음. 출처: [Rankability 데이터 연구, 2026.6](https://www.rankability.com/data/llms-txt-adoption/). 더 중요한 것은, llms.txt 존재 여부가 AI 인용 빈도를 예측하는 데 도움이 되는지 머신러닝(XGBoost)으로 분석한 결과, **이 변수를 모델에서 제거했을 때 오히려 예측 정확도가 올라갔다** — 즉 신호가 아니라 잡음을 더한다는 뜻. 주요 LLM 크롤러들이 2026년 중반 기준 llms.txt 파일을 안정적으로 읽어가지 않는다는 보고도 있음. 실제 채택은 개발자 도구 플랫폼(Cloudflare, Vercel, 오픈소스 문서 사이트) 중심이고 일반 기업으로는 확산이 더딤. 출처: [aeo.press "State of llms.txt in 2026"](https://www.aeo.press/ai/the-state-of-llms-txt-in-2026), [OrganiKPI](https://organikpi.com/blog/distribution/llms-txt-adoption-impact/). ※ general_notes.md의 SE Ranking 채택률(10.13%, 30만 도메인 조사)과 이 수치(8.7%, 상위 1천 사이트)는 표본이 달라 직접 비교는 어려우나, 방향성(낮은 채택률, 미검증 효과)은 일치. 책에서는 두 수치를 모두 "낮은 한 자릿수~10% 초반대"로 서술하고 표본 차이를 각주로 명시.

6. **허영 지표 추종**: 순위, 노출수, 단순 트래픭, 키워드 개수는 "추적하기는 쉽지만 잘못 해석하기는 더 쉬운" 지표라는 지적이 다수 실무 블로그에서 반복됨 — 트래픽이 두 배로 늘었는데 문의는 그대로였거나, 트래픽은 소폭 줄었는데 매출은 늘어난 실제 사례들이 존재. 교훈은 SEO/GEO 지표를 노출량이 아니라 전환·매출 기여로 연결해서 봐야 한다는 것.

7. **모바일/Core Web Vitals 여전히 방치**: 검색 트래픽의 70% 이상이 모바일에서 발생한다는 것이 업계에서 통용되는 수치이며, 모바일 성능이나 Core Web Vitals가 나쁜 사이트는 랭킹과 전환 모두에서 손해를 보고, 이는 AI 크롤러의 렌더링 호환성 문제와도 점점 연결되고 있음(다수 실무자 컨센서스, 특정 단일 연구는 아님).

## 5. 검증 가능한 실제 사례 (언론·재무 보도 기반, 벤더 자체 사례와 구분)

- **체그(Chegg) vs. 구글 — AI Overviews 충격과 소송**: 체그의 비구독자 트래픽이 2025년 1월 기준 **전년 대비 49% 감소**(2024년 2분기의 8% 감소에서 급격히 가속, 2024년 5월 미국 내 구글 AI Overviews 확대 시점과 맞물림). 2025년 4분기 매출 24% 감소, 구독자 21% 감소, 주가는 고점 대비 약 90% 하락. 2025년 2월, 체그는 구글을 상대로 **연방 반독점 소송**을 제기해 AI 생성 요약이 학생 질문에 검색 결과 안에서 직접 답하며 체그 사이트로의 트래픽을 빼앗는다고 주장. 출처: [Washington Post](https://www.washingtonpost.com/technology/2025/02/25/chegg-google-ai-lawsuit/), [CNBC](https://www.cnbc.com/2025/02/24/chegg-sues-google-for-hurting-traffic-as-it-considers-alternatives.html), [MediaPost](https://www.mediapost.com/publications/article/403684/chegg-sues-google-alleges-ai-overviews-destroyed.html)
- **허브스팟(HubSpot) 트래픽 급감과 재피어(Zapier)의 상대적 선전**: 허브스팟의 오가닉 검색 클릭 점유율이 **2023년 12월 7%에서 2024년 12월 3%로 하락**, 독립 트래픽 추정으로는 월 방문자가 약 2,440만(2023.3)에서 약 610만(2025.1)으로 약 70~75% 감소 — 클릭 없이 답이 끝나는 정보성 콘텐츠(AI Overviews가 직접 답하는 유형) 의존도가 높았던 것이 주원인으로 지목됨. 같은 기간 경쟁사 재피어의 오가닉 클릭 점유율은 1%에서 2%로 상승 — 트래픽이 업계 전체에서 사라지는 게 아니라 더 전문적/권위적으로 인식되는 사이트로 재분배되고 있다는 시사점. 허브스팟 스스로도 자사 블로그에서 이 현상을 인정("Is AI Killing Web Traffic?"). 출처: [HubSpot 블로그](https://blog.hubspot.com/marketing/is-ai-killing-web-traffic), [Search Engine Land](https://searchengineland.com/hubspot-seo-organic-traffic-drop-451096), [Aleyda Solis 분석](https://www.aleydasolis.com/en/search-engine-optimization/hubspot-blog-rankings-drop-analysis/)
- **ChatGPT 인용 패턴 연구(Kevin Indig, Search Engine Land)**: AI 응답 120만 건과 검증된 인용 18,012건을 분석한 결과, **ChatGPT 인용의 44.2%가 페이지 상단 30% 콘텐츠에서 나온다** — 앞부분에 직접적인 답을 배치하는 구조가 인용에 유리함을 시사. 별도로 15개 도메인(월 오가닉 세션 약 200만 건 규모) 분석에서는 질문형 H2 뒤에 120~150자 분량의 "정답 캡슐(answer capsule)"을 배치하는 구조가 ChatGPT 인용의 가장 강력한 예측 변수였고, 인용은 특정 주제당 약 30개 도메인이 전체 인용의 67%를 차지할 만큼 전통 검색보다도 더 집중되는 경향을 보임. 출처: [Search Engine Land](https://searchengineland.com/chatgpt-citations-content-study-469483), [Search Engine Land](https://searchengineland.com/chatgpt-citations-domains-study-472349)
- **주의 — 에이전시/벤더 자체 GEO "성공 사례"**: Go Fish Digital의 "리드 3배 증가" 등 SEO 대행사가 자체 홍보한 GEO 사례들이 존재하나, 이는 서비스를 판매한 대행사가 스스로 보고한 수치로 독립 검증 감사 절차가 없음. 위 체그·허브스팟 사례(언론·소송·독립 분석가로 교차 검증됨)와 명확히 구분해서 다뤄야 함.

## 6. GSC의 AI Overviews 리포팅 — 요약 (1번 항목과 교차 참조)

- 2026년 6월 3일 공식 발표, "생성형 AI 검색 성과 보고서"라는 이름으로 별도 섹션 신설.
- 노출수, 노출 페이지, 국가, 기기, 기간 필터 제공.
- 클릭수·CTR·평균 순위·검색어별 세부 데이터는 출시 시점 기준 미제공. 구글은 "피드백에 따라 지표 추가 검토"라고만 언급, 확정 로드맵 없음.
- 데이터는 2026년 5월 18일부터 집계, 과거 데이터 소급 불가.
- 일부 사이트(영국 소재 사이트 우선)부터 단계적 롤아웃, 2026년 7월 현재 전면 적용 아님.
- 새로운 옵트아웃 토글: 사이트 단위로 AI Overviews/AI Mode/생성형 Discover에서 콘텐츠를 제외할 수 있는 기능, 기존 Google-Extended/nosnippet과는 별도.

## 출처 신뢰도 메모

- **1등급(가장 신뢰도 높음, 자신 있게 인용)**: developers.google.com(Search Central 블로그/문서), blogs.bing.com, Washington Post, CNBC, MediaPost, Digiday, Search Engine Journal, Search Engine Land(특히 Kevin Indig의 데이터 기반 기사), HubSpot 자사 블로그의 자기 인정.
- **2등급(합리적이나 2차 집계 성격)**: ThatMarketingBuddy, Trakkr, CostBench 등 가격비교 블로그 — 도구 가격 정보에 사용, 2~3개 출처 교차 확인은 했으나 벤더 공식 페이지는 아님. **출간 전 벤더 공식 사이트(ahrefs.com, semrush.com, moz.com, screamingfrog.co.uk, otterly.ai)로 재확인 권장.**
- **3등급(벤더 마케팅으로 명시 표기 필요)**: Ahrefs의 "4억 500만 프롬프트", Semrush의 "2억 8,900만 AI 검색어" 등 자체 발표 수치, 에이전시 GEO "성공 사례"(Go Fish Digital 등) — 독립 검증 없는 자기 보고 수치이므로 책에서 사용 시 반드시 "벤더 발표에 따르면"이라는 단서 부착.
