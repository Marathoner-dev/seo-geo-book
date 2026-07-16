# Part 5 리서치 노트 — 실전 적용 가이드

> 이 파트는 새로운 이론보다 Part 1~4에서 다룬 원칙들을 실행 가능한 도구·로드맵·체크리스트로 압축하는 것이 목적이다. 따라서 리서치도 "지금 실제로 쓸 수 있는 도구가 무엇인지, 가격이 얼마인지, 최신 변화가 있는지"에 집중했다.

## 1. 기술적 SEO 진단 도구

- **Google Search Console(GSC)**: 구글 공식 무료 웹마스터 도구. URL 검사, 색인 생성 상태, Core Web Vitals 리포트, 모바일 사용성 등을 제공. Part 1·2에서 이미 언급.
- **PageSpeed Insights(pagespeed.web.dev)**: 구글 공식 무료 도구. 실제 방문자 데이터(CrUX, Chrome User Experience Report, 데이터가 충분히 쌓인 사이트에 한함)와 실험실(lab) 데이터를 함께 보여줌. LCP·INP·CLS 확인 가능(Part 2 3장 수치와 동일: LCP 2.5초 이내, INP 200ms 이하, CLS 0.1 이하).
- **Screaming Frog SEO Spider**: 데스크톱 설치형 크롤러. **무료 버전은 500 URL까지 크롤링 가능**하며 기간 제한 없이 영구 무료. 깨진 링크, 제목·메타 설명 중복, 헤딩 구조, 이미지 alt 누락 등 기본적인 기술 SEO 이슈를 진단. 유료 라이선스는 **연 259달러(약 199파운드)**이며 URL 제한 해제, 자바스크립트 렌더링, API 연동 등이 추가된다. 5~9개 라이선스는 개당 245달러, 10~19개는 232달러, 20개 이상은 219달러로 볼륨 할인 제공. 출처: [Screaming Frog 공식 가격 페이지](https://www.screamingfrog.co.uk/seo-spider/pricing/), [thatmarketingbuddy.com](https://thatmarketingbuddy.com/pricing/screaming-frog)
- **Ahrefs Webmaster Tools(AWT)**: Ahrefs가 제공하는 무료 도구. 자기 소유가 확인된(사이트 인증) 사이트에 한해 무제한으로 사용 가능. Site Audit(170개 이상의 기술적·온페이지 SEO 이슈 진단), Site Explorer(유입 키워드·페이지 확인), Web Analytics(트래픽 인사이트)를 신용카드 등록 없이 영구 무료로 제공. 출처: [ahrefs.com/webmaster-tools](https://ahrefs.com/webmaster-tools), [Search Engine Journal](https://www.searchenginejournal.com/ahrefs-webmaster-tools/381755/)
- **네이버 서치어드바이저**: Part 4에서 이미 소개한 네이버 공식 무료 웹마스터 도구. 사이트 등록, 수집(크롤링) 현황, 구조화 데이터 검증 기능 제공.

## 2. 구조화 데이터 검증 도구

- **Schema Markup Validator(validator.schema.org)**: schema.org 표준 자체를 기준으로 마크업 문법이 올바른지 검증. 구글과 무관하게 모든 종류의 스키마를 폭넓게 검사.
- **Google Rich Results Test(search.google.com/test/rich-results)**: "이 마크업으로 구글이 실제 리치 결과를 보여줄 수 있는가"를 검증하는 구글 전용 도구. 과거 이름이 같았던 "Structured Data Testing Tool"에서 구글 특화 검증 기능만 분리되어 별도 도구로 정리됨.
- 권장 워크플로(2026년 기준 업계 가이드 종합): ① Schema Markup Validator로 문법 오류 제거 → ② Rich Results Test로 구글이 실제로 인식하는지 확인 → ③ Search Console의 "향상 기능(Enhancements)" 리포트에서 배포 후 사이트 전체 단위로 회귀(regression) 여부를 주기적으로 모니터링. 출처: [schemavalidator.org 가이드](https://schemavalidator.org/guides/structured-data-testing-tool), [Google Search Central 공식 문서](https://developers.google.com/search/docs/appearance/structured-data)

## 3. AI 인용(GEO) 모니터링 도구

Part 3 4장에서 이미 Profound·Otterly.AI·AthenaHQ를 짧게 언급했다. Part 5에서는 가격대·포지셔닝을 보강한다.

- **Profound**: AI 인용 추적 분야의 "엔터프라이즈 기본값"으로 소개됨. Starter 요금제 월 99달러, Growth 요금제 월 399달러.
- **Otterly.AI**: 프롬프트 모니터링과 AI 인용 추적에 특화된 GEO 플랫폼. 중소사업자 대상 저가형 포지셔닝으로, Lite 요금제가 월 29달러부터 시작.
- **AthenaHQ**: 브랜드가 AI 답변에서 어떻게 언급되는지(인용 소스, 언급의 긍정/부정 평가 등)를 추적하는 GEO/AI 검색 모니터링 플랫폼.
- 이 외에도 Peec AI, Scrunch AI, Goodie, Slate, Rankability 등 유사 서비스가 2025~2026년 사이 빠르게 늘어났다. 시장 자체가 아직 초기 단계라 도구별로 추적하는 인용 데이터셋이 서로 다르다는 점은 Part 3에서 이미 짚었다(툴 간 최대 40% 편차, `research/part3_notes.md` 참고).
- **Semrush "AI Visibility" 애드온**: 기존 종합 SEO 플랫폼인 Semrush도 2026년 기준 AI 가시성 추적을 월 99달러 애드온으로 별도 출시함 — 종합 SEO 툴 업체들도 GEO 모니터링을 정식 상품 라인에 포함시키기 시작했다는 신호로 해석 가능. Semrush 기본 플랜: Pro 월 139.95달러(연간 결제 시 117.33달러), Guru 월 249.95달러(연간 208.33달러), Business 월 499.95달러(연간 416.66달러). 출처: [demandsage.com Semrush 가격](https://www.demandsage.com/semrush-pricing/), [slatehq.com AI 인용 추적 도구 비교](https://slatehq.com/blog/best-ai-citation-tracking-tools), [Radarkit AI 검색 추적 도구 25선](https://radarkit.ai/blog/best-ai-search-rank-tracking-and-visibility-tools/)
- 책에서의 서술 원칙: 이 시장은 2025~2026년 사이 급격히 생겨난 신생 카테고리라 도구 목록과 가격이 매우 빠르게 바뀐다. 특정 툴을 "정답"처럼 추천하기보다, "이런 카테고리의 도구가 존재하고, 이런 가격대에서 시작한다" 정도로 소개하고 독자가 구매 시점에 직접 최신 정보를 확인하도록 안내.

## 4. 2026년 6월, 구글 서치 콘솔의 공식 AI 성과 리포트 출시

- 2026년 6월 3일, 구글은 공식 블로그를 통해 Search Console에 **"생성형 AI 성과 리포트(Search Generative AI performance reports)"**를 새로 도입한다고 발표했다. 검색(Search)과 디스커버(Discover) 각각에 대해 별도 리포트를 제공하며, 자기 사이트의 URL이 AI Overviews·AI Mode 등 생성형 AI 기능에서 얼마나 자주 노출(impression)됐는지를 보여준다.
- **현재 제공 범위의 한계**: 이 리포트는 노출수(impressions)만 보여주며, 클릭 수·클릭률(CTR)·평균 순위·검색어별 세부 데이터는 2026년 6월 시점 버전에는 아직 포함되어 있지 않다.
- **롤아웃 상태**: 전체 사이트 소유자에게 한꺼번에 공개된 것이 아니라, 구글이 충분히 테스트하고 피드백을 받기 위해 **일부 사이트 소유자에게만 순차 공개** 중이며, 2026년 6월 기준으로는 영국(UK) 소재 사이트 소유자 일부를 대상으로 시작됐다.
- **추가 기능**: 이 리포트와 함께, 사이트가 AI Overviews·AI Mode·디스커버의 AI 기능에 자기 콘텐츠가 노출되지 않도록 차단할 수 있는 새 설정 옵션도 함께 도입됐다.
- 책에서의 시사점: Part 3에서 "구글 서치 콘솔의 AI Overviews 임프레션 리포트"라고 언급한 기능이 바로 이것이며, Part 5 시점에서 더 정확히 말하면 **2026년 6월 막 공식 출시되어 아직 일부 국가에만 순차 배포 중인 신생 기능**이다. 한국 사업주 입장에서는 이 리포트가 아직 자신의 서치 콘솔 계정에 보이지 않을 수 있다는 점, 그리고 보이더라도 클릭·CTR 데이터 없이 노출수만 확인 가능하다는 한계를 정확히 알고 있어야 한다.
- 출처: [Google Search Central 공식 블로그(2026.6.3)](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports), [Search Engine 실무 해설(pikaseo.com)](https://pikaseo.com/articles/google-search-console-ai-performance-reports-2026), [실무 해설(theadfirm.net)](https://www.theadfirm.net/google-search-console-now-shows-ai-overview-pages-a-practical-read-on-what-the-data-can-and-cant-tell-you/)
- 참고: Bing 웹마스터 도구의 "AI Performance" 기능(2026년 2월 공개 프리뷰)은 `research/part3_notes.md`·본문 Part 3 4장에 이미 정리되어 있으며, 구글의 이번 리포트와 유사한 포지션이다.

## 5. llms.txt 관련 최신 동향 — "특별한 파일이 필요하다"는 오해에 대한 구글의 공식 입장

- 2026년 구글의 공식 가이드는 "AI Overviews 등 구글의 생성형 AI 기능에 노출되기 위해 llms.txt 파일이나 별도의 머신 판독용 파일, 마크다운 파일이 필요하지 않다"고 명시하고 있다고 보도된다. 이는 `research/general_notes.md`에 이미 정리한 Gary Illyes의 2025년 7월 발언("구글은 llms.txt를 지원하지 않는다")과 일치하는 최신 재확인이다.
- llms.txt를 자동 생성해주는 무료 도구들(llmstxtgenerator.org, Mintlify, Writesonic, SiteSpeakAI, LLMrefs 등)이 다수 등장했지만, "만들면 손해는 없지만 효과가 검증되지 않은 보조 수단"이라는 Part 3의 결론을 Part 5에서도 그대로 유지한다.
- 출처: [Over The Top SEO — GEO 신화 정리](https://www.overthetopseo.com/geo-myths-ai-search-debunked/), [Sona — llms.txt 생성 도구 비교](https://www.sona.com/blog/best-llms-txt-generator-tools-in-2026)

## 6. 2026년 자주 언급되는 SEO/GEO 오해와 실수 (2차 자료 종합)

아래 항목들은 다수의 SEO 마케팅 블로그·에이전시 콘텐츠에서 반복적으로 언급되는 내용을 교차 확인한 것이다. 학술적으로 검증된 사실이라기보다 "업계에서 널리 합의된 실무 상식"에 가까우므로, 책에서는 이 책 자체가 이미 앞선 Part에서 검증한 사실(BERT, E-E-A-T, GEO 논문 등)과 연결해 서술하고, 근거가 약한 항목은 "~라는 지적이 많다" 식으로 서술한다.

- **"SEO는 이제 죽었다"**: 사람들이 계속 정보·상품·서비스를 온라인에서 검색하는 한 SEO라는 활동 자체가 사라지지 않는다는 반박이 일반적. Part 1·6에서 다루는 "채널은 바뀌어도 최적화라는 활동 자체는 계속된다"는 이 책의 관점과 일치.
- **"키워드를 많이 넣을수록(키워드 밀도) 유리하다"**: 키워드 밀도는 구글의 공식 랭킹 요인이 아니며, Part 1 2장에서 다룬 키워드 스터핑처럼 오히려 품질 저하 신호로 작용할 수 있음.
- **"메타 키워드 태그를 채워야 한다"**: 구글은 2009년부터 메타 키워드 태그를 랭킹에 전혀 반영하지 않는다고 공식 확인했음. 지금도 이 태그에 시간을 쓰는 것은 낭비.
- **"백링크는 양이 많을수록 좋다"**: Part 1 4장에서 이미 다룬 원칙(양보다 질, JC Penney 사례)과 일치. 신뢰받는 사이트 링크 1개가 스팸성 링크 수백 개보다 낫다는 것이 업계 공통 의견.
- **"GEO는 SEO를 완전히 대체한다"**: 다수의 2026년 GEO 해설 콘텐츠가 공통으로 지적하는 오해. GEO는 SEO의 대체재가 아니라 확장이며, AI 검색에 노출되는 데 유리한 신호(권위성, 신뢰도, 관련성)는 전통 SEO가 오래전부터 다뤄온 신호와 근본적으로 겹친다는 것이 요지. 구글 AI Overviews도 구글의 기존 핵심 색인 위에서 작동하므로, 전통 SEO 신호가 AI 검색 결과에도 그대로 영향을 준다.
- **"AI 검색 대응을 위해 특수 파일(llms.txt 등)이 반드시 필요하다"**: 위 5번 항목에서 다룬 구글의 2026년 공식 입장으로 반박됨.
- **"모바일 대응은 선택 사항이다"**: 전체 웹 트래픽의 60% 이상이 모바일에서 발생하고, Part 1 5장에서 다룬 모바일 퍼스트 인덱싱이 이미 완료된 지금은 모바일 대응이 사실상 필수. 모바일 경험이 나쁘면 랭킹 자체가 불리해짐.
- **"검색 의도와 무관해도 콘텐츠 양만 많으면 유리하다"**: 실무에서 가장 흔한 실수 중 하나로 반복 언급되는 것이, 검색어를 입력한 사람이 실제로 원하는 것과 콘텐츠가 어긋나는 경우. Part 1 3장에서 다룬 "검색 의도" 개념과 직접 연결됨.
- 출처: [Vocal Media — SEO 신화 2026](https://vocal.media/journal/seo-myths-common-misconceptions-that-still-hurt-rankings-in-2026), [Over The Top SEO — GEO 신화](https://www.overthetopseo.com/geo-myths-ai-search-debunked/), [SEO.com — SEO 신화 반박](https://www.seo.com/blog/seo-myths/), [Red Rattler Creative — 2026 SEO 실수 20가지](https://redrattlercreative.com/seo-mistakes-costing-you-traffic-and-rankings/)

## 리서치 시 유의사항 (Part 5 추가분)

1. 도구 가격·요금제는 원 자체가 매우 빠르게 바뀌는 영역이므로, 책에는 "2026년 기준"이라는 단서를 반드시 남기고, 독자가 실제 구매 전 공식 페이지에서 최신 가격을 확인하도록 안내한다.
2. AI 인용 모니터링 툴 시장은 아직 표준화되지 않은 신생 카테고리이므로 특정 툴을 "최고"라고 단정하지 않고, 카테고리와 가격대 중심으로 소개한다.
3. "오해와 실수" 챕터의 항목들은 대부분 마케팅 블로그의 반복 주장을 교차 확인한 것으로, 학술 논문 수준의 근거는 아니라는 점을 서술 방식(완곡한 인용형 어미)으로 드러낸다.
4. 업종별 케이스 스터디는 Part 4 5장과 마찬가지로 실제 기업명을 특정하지 않은 가상 시나리오로 구성해, 검증되지 않은 성과 수치를 사실처럼 제시하는 실수를 피한다.

> 참고: 본 노트는 `research/general_notes.md`, `research/part2_notes.md`(Core Web Vitals 세부 수치), `research/part3_notes.md`(GEO 체크리스트, AI 크롤러, 인용 추적 툴 기초 정보), `research/part4_notes.md`(네이버 서치어드바이저)와 함께 사용할 것.
