# Part 6 리서치 노트 — 미래 전망과 결론 / 부록

## 1. 검색의 미래: 업계 전망 (2026년 중반 기준)

### "답변 엔진"에서 "에이전트"로 — 산업계의 공통된 예측
- 여러 업계 분석(Search Engine Land 2026 예측 특집, Botify, Forbes 등)이 공통적으로 짚는 흐름: 2025~2026년이 "AI가 답을 요약해준다"는 단계였다면, 2026년 하반기 이후는 "AI가 사용자를 대신해 실제 행동(검색→비교→구매)까지 실행한다"는 단계로 넘어가고 있다는 관측.
- 출처: [Search Engine Land, "The future of AI search: What 6 SEO leaders predict for 2026"](https://searchengineland.com/ai-search-visibility-seo-predictions-2026-468042), [Forbes, "Google And The Future Of Search, Maps And AI Agents" (2026.4.24)](https://www.forbes.com/sites/bernardmarr/2026/04/24/google-and-the-future-of-search-maps-and-ai-agents/), [Botify, "6 Predictions for the Future of AI Search in 2026"](https://www.botify.com/blog/future-ai-search-2026)
- ⚠️ 이런 예측은 대부분 마케팅·컨설팅 업계 보고서 기반이며 검증 가능한 실측 데이터가 아니라 "업계 관측/추정"임을 책에 명시.
- 2030년 전망(추정 다수 포함): "구글에서 몇 위인가"라는 질문 자체가 의미를 잃고, 여러 채널(검색+AI 챗봇+에이전트)에 걸친 가시성이 중요해질 것이라는 방향성. 출처: [Futuristicbug, "Search in 2030: How AI Agents Will Control Online Discovery"](https://www.futuristicbug.com/search-in-2030-ai-agents-as-gatekeepers/)
- 시장 점유율 관련 유의사항: 일부 2차 보고서는 "구글 점유율이 2024년 처음 90% 아래로 내려간 뒤 그 근방에 머물고 있다"고 서술하나, `research/general_notes.md`에 정리된 StatCounter 수치(2026.4 기준 90.02%)와는 집계 시점·방법이 달라 미묘하게 배치될 수 있음 → 책에서는 general_notes.md의 StatCounter 수치를 1차 기준으로 삼되, "점유율 자체보다 시장이 여러 채널로 파편화되는 추세"라는 방향성 언급에는 이 자료도 참고.

### 에이전틱 커머스(Agentic Commerce) — 검색에서 구매까지 AI가 대행
- **AP2(Agent Payments Protocol)**: 구글이 2025년 9월 16일 발표한 AI 에이전트 결제 프로토콜. 마스터카드·페이팔·코인베이스·아멕스 등 60여 개 파트너와 함께 출시. 에이전트가 "사용자가 실제로 이 구매를 승인했다"는 것을 가맹점·결제망에 증명하는 서명된 "Mandate"(Intent/Cart/Payment) 구조. 2026년 4월 v0.2.0에서는 "사람이 자리에 없어도" 되는 결제(한정판 티켓 등 즉시 구매) 기능 추가. 출처: [Google Cloud Blog](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol), [GitHub google-agentic-commerce/AP2](https://github.com/google-agentic-commerce/AP2)
- 2026년 1월 구글이 UCP(Universal Commerce Protocol)를 AP2와 함께 오픈 표준으로 공개, 월마트·타겟·쇼피파이 등 20여 개 파트너 참여. Gemini에 실시간 가격·재고 반영, Google Pay 인앱 결제 적용. 2026년 3월 Gap이 챗 안에서 결제를 완결한 첫 주요 패션 리테일러, 4월 Ulta Beauty도 동참.
- OpenAI는 ChatGPT의 "Instant Checkout"(인앱 결제) 기능을 2026년 3월경 축소, 현재는 상품 발견 중심으로 이용자가 쇼핑몰로 이동해 결제하는 방식.
- Perplexity는 "Buy with Pro"/페이팔 연동 체크아웃 지원.
- 아마존은 이런 AI 에이전트의 자사 플랫폼 구매 대행에 반발 — 2026년 3월 미국 샌프란시스코 연방판사가 Perplexity의 Comet 브라우저가 아마존에서 구매를 대행하지 못하도록 가처분 명령.
- 시장 규모 추정: McKinsey는 2030년까지 이 채널이 전 세계 3~5조 달러 규모로 성장할 것으로 전망(추정치). eMarketer(2025.12 발표 추정)는 2026년 AI 플랫폼發 리테일 지출을 209억 달러로 추산(2025년 대비 약 4배).
- 출처: [Fast Company, "Shop 'til you bot"](https://www.fastcompany.com/91533534/shop-til-you-bot-google-openai-and-the-race-to-build-agentic-commerce), [Elogic Commerce, ChatGPT Commerce Statistics 2026](https://elogic.co/blog/chatgpt-commerce-statistics/)
- 책에서의 시사점: 이 흐름이 실제로 자리 잡으면 GEO의 다음 단계는 "AI 답변에 인용되는가"를 넘어 "AI 에이전트가 실제로 우리 상품을 추천·구매 후보에 올리는가"로 한 번 더 확장될 가능성. 다만 2026년 중반 현재도 초기 단계(법적 분쟁, 프로토콜 경쟁 중)이므로 단정적 서술은 피하고 "이런 방향으로 가고 있다"는 관측으로 서술.

### 규제·법적 리스크: 구글 반독점 소송과 출판사 소송
- **미 DOJ 대 구글 반독점 소송**: 2024년 8월 Mehta 판사가 구글의 검색 독점을 불법으로 판결. 2025년 9월 구제조치 판결에서 크롬 강제 매각이나 기본 검색 계약 전면 금지 같은 구조적 조치는 기각, 대신 데이터 공유·신디케이션 등 행위적 구제조치만 부과. 구글은 2026년 6월까지 애플·삼성 등과의 배타적 기본 검색 계약을 종료해야 하며, 이에 따라 아이폰·삼성폰·파이어폭스에서 검색엔진을 사용자가 직접 선택하는 화면이 뜨게 됨.
- DOJ와 38개 주는 구조적 조치(크롬 분리 등)를 요구하며 2026년 2월 3일 교차 항소, 구글도 2026년 5월 22일 자체 항소장 제출(반독점 판결 자체와 데이터 공유 구제조치 철회 요청). 항소법원(DC 순회) 구두변론은 2026년 하반기~2027년 초 예상, 최종 판결(대법원까지 갈 경우)은 2028년까지 걸릴 수 있다는 전망.
- 출처: [Search Engine Land, "DOJ and states appeal Google search antitrust remedies ruling"](https://searchengineland.com/doj-states-appeal-google-search-antitrust-remedies-ruling-468230), [Tech Times, "Google Antitrust Appeal Filed" (2026.6.20)](https://www.techtimes.com/articles/318733/20260620/google-antitrust-appeal-filed-dc-circuit-can-strengthen-data-rules-even-without-chrome-sale.htm), [Congress.gov CRS 자료](https://www.congress.gov/crs-product/LSB11362)
- **뉴욕타임스 대 OpenAI/마이크로소프트 소송**: 2023년 12월 제소, 2026년 중반 현재도 뉴욕 남부지방법원에서 증거개시(discovery) 단계 진행 중. 2026년 7월, 뉴욕타임스를 비롯한 여러 매체가 OpenAI가 학습 데이터셋·출력 로그 검색 능력을 2년 넘게 숨겼다며 제재를 요청하는 상황까지 벌어짐. 일부 법률 전문가는 2026년 내 합의 가능성을 거론(추정 합의금 20억~50억 달러 수준이라는 추측도 있으나 이는 추측성 수치). 재판 일정은 2027년으로 예상되나 확정되지 않음.
- 출처: [AIBusiness, "AI Lawsuits in 2026"](https://aibusiness.com/generative-ai/ai-lawsuits-in-2026-settlements-licensing-deals-litigation), [Variety(2026)](https://variety.com/2026/digital/news/new-york-times-news-outlets-accuse-openai-of-lying-lawsuit-1236805648/), [Wikipedia: The New York Times v. Microsoft and OpenAI](https://en.wikipedia.org/wiki/The_New_York_Times_v._Microsoft_and_OpenAI)
- 책에서의 시사점: 이런 규제·소송 리스크는 "AI 검색이 어떻게 발전할지"의 방향 자체를 좌우할 수 있는 변수. 구글의 기본 검색 계약이 실제로 해체되면 시장 구도 자체가 흔들릴 수 있고, 출판사 소송 결과에 따라 AI 기업의 콘텐츠 학습·인용 관행(및 라이선싱 비용 지불 여부)이 크게 달라질 수 있음. 다만 두 소송 모두 확정판결까지는 시간이 걸리므로, "지금 확정된 사실"과 "진행 중인 절차"를 구분해서 서술.

### GEO 자체의 진화: 학술 후속 연구
- **IF-GEO 논문** (arXiv:2601.13938, 2026.1.20 공개, Heyang Zhou 외): 한 문서가 서로 다른 여러 검색어(쿼리)에 동시에 최적화되어야 할 때 발생하는 "상충하는 수정 요구사항" 문제를 다룸. "다양한 잠재 쿼리에서 서로 다른 최적화 선호를 추출 → 충돌을 조율한 '글로벌 수정 청사진'을 만들어 편집에 반영"하는 2단계(diverge-then-converge) 프레임워크 제안. 교차 쿼리 안정성을 정량화하는 지표도 도입.
  - 출처: [arXiv:2601.13938](https://arxiv.org/abs/2601.13938)
  - 책에서의 시사점: 실무자 입장에서 "한 페이지로 모든 검색어에 대응하려 하면 오히려 최적화 효과가 상충할 수 있다"는 학술적 근거. Part 3에서 다룬 "9가지 콘텐츠 전략"이 단일 쿼리 기준이었다면, 이 연구는 "여러 쿼리를 동시에 만족시키는 일"이 그 자체로 다음 단계의 연구 주제가 되고 있음을 보여줌.
- **GEO 거버넌스 포지션 논문** (arXiv:2606.12439, 2026.5.18 공개, Yizhu Wen 외, "Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots"): Part 3 6장에서 다룬 리스크 논의의 후속. 세 가지 리스크를 지적:
  1. **집중된 영향력**: 낮은 이의제기 가능성(contestability)과 시스템 민감성 때문에 소수의 소스에 영향력이 집중되는 문제
  2. **미공시 상업적 영향력**: 근거(evidence)와 추론 과정에 상업적 영향이 드러나지 않은 채 섞여 들어가는 문제
  3. **학계-산업 간 사각지대**: 오프라인 실험 환경과 실제 배포된 서비스 사이의 가시성·평가 방식 괴리로 인해 학계 연구가 실제 서비스 작동 방식을 놓치는 문제
  - 거버넌스 제안: 답변 단위(answer-level)의 이의제기 강화, 고정밀 공시(disclosure) 의무화, 블랙박스 감사(auditing) 체계.
  - 출처: [arXiv:2606.12439](https://arxiv.org/abs/2606.12439)
  - 책에서의 시사점: Part 3 6장에서 예고한 "6장에서 후속 연구를 다룬다"는 약속을 여기서 완결. GEO가 여전히 성장기 분야이며, 학계 스스로도 "이걸 어떻게 규율해야 하는가"를 고민 중이라는 균형 잡힌 결론을 뒷받침.

### GEO를 파이프라인으로 보는 시각 — 비판적 서베이 논문
- **"Optimizing Visibility in Generative Engines: A Critical Survey of GEO (2023–2026)"** (arXiv:2607.14035, 2026.7.15 공개, Olivier Martinez): Part 3 리서치 단계에서 이미 확인된 논문으로, 2023년 11월~2026년 7월 사이 GEO 관련 연구 45편을 검토. 핵심 주장은 GEO가 단일 "랭킹 문제"가 아니라 검색 활성화 → 크롤링/색인 → 검색(retrieval) → 재정렬 → 인용 → 노출도 → 사실 흡수 → 충실도 → 이용자 행동까지 이어지는 "확률적이고 부분적으로만 관측 가능한 파이프라인"이라는 것.
- 이 논문은 Schulte 외(2026)의 관찰, 즉 특정 테스트 환경에서 ChatGPT 응답의 57.8%가 애초에 웹 검색 자체를 발동하지 않았다는 발견을 인용하며 "찾아지지 않으면 최적화도 소용없다"는 이 책의 반복 원칙과 정확히 통하는 지적을 한다.
- 출처: [arXiv:2607.14035](https://arxiv.org/html/2607.14035v1)
- 책에서의 시사점: Part 6의 "앞으로 3~5년" 챕터에서 "GEO가 더 정교한 다단계 파이프라인으로 이해되어 갈 것"이라는 방향성을 뒷받침하는 학술적 근거로 사용. 저자의 결론 챕터("순위가 아니라 왜 오르는지")와도 직결 — 파이프라인의 각 단계를 이해해야 "왜 인용되는지"를 알 수 있다는 논리.

### 용어 경쟁: AEO vs GEO
- 업계 일각(Profound 등 AI 인용 모니터링 도구사)은 "GEO"라는 용어가 지리(geo-) 관련 용어와 혼동된다는 이유로 "AEO(Answer Engine Optimization)"라는 용어를 선호한다고 주장. 다만 학술적으로 먼저 정의되고 KDD에 발표된 용어는 GEO(Aggarwal 외, 2023)이며, 이 책은 학술적 원류를 따라 GEO를 기본 용어로 사용해왔음을 재확인.
- 실무적으로는 SEO(검색 결과 목록 노출) / AEO(구글 AI Overviews 등 "답변형" 노출 최적화) / GEO(ChatGPT·Perplexity 등 생성형 엔진의 인용 대상 최적화)를 3단 계층으로 구분해 설명하는 업계 자료도 존재.
- 출처: [Profound, "AEO vs. GEO: Why they're the same thing"](https://www.tryprofound.com/blog/aeo-vs-geo), [Jasper, "GEO vs AEO vs SEO Guide 2026"](https://www.jasper.ai/blog/geo-aeo)
- 책에서의 시사점: 용어 자체보다 "무엇을 최적화하는가"가 중요하다는 저자의 원칙을 재확인하는 소재로 짧게 언급. 독자가 다른 자료에서 "AEO"라는 용어를 만났을 때 혼란스럽지 않도록 정리.

## 2. 한국 시장의 향후 방향 (참고용, Part 4 보강)

- 네이버클라우드는 2026년 하반기 하이퍼클로바X의 성능을 대폭 개선하고 멀티모달·VLM(비전언어모델)·옴니모델 라인업을 선보일 계획이라고 밝힘(2026 DTW 발표). 출처: [전자신문, "[DTW 2026] 네이버클라우드 하이퍼클로바X 하반기 성능 대폭 개선"](https://www.etnews.com/20260520000317)
- 네이버는 검색을 넘어 "AI 통합 에이전트" 구현을 목표로 내세우고 있으며, 6월 말 카메라 촬영 기반으로 정보 확인부터 실행까지 연결하는 신규 '스마트렌즈' 버전도 예고. 출처: 위 전자신문 기사
- 네이버의 방향은 글로벌 빅테크와의 벤치마크 경쟁보다 "실제 서비스 적용과 비용 효율"을 우선하는 실용주의 노선으로 보도됨.
- 다만 일부 매체는 네이버의 AI 투자 대비 수익화가 아직 뚜렷하지 않다는 점, AI 경쟁력에 대한 시장의 우려도 함께 보도 — 균형 잡힌 시각 필요. 출처: [프레스맨, "AI에 투자했는데 수익은 안 보인다"](https://www.pressman.kr/news/articleView.html?idxno=100988), [인베스트조선(2026.1.20)](https://www.investchosun.com/site/data/html_dir/2026/01/20/2026012080102.html)
- 책에서의 시사점: 미국 쪽 에이전틱 커머스 흐름과 마찬가지로, 네이버도 "검색"에서 "에이전트"로 확장하려는 방향성은 같으나 아직 초기 단계 — 3~5년 전망 챕터에서 미국과 한국을 같은 방향으로 가되 속도·규모가 다른 흐름으로 병렬 서술.

## 3. 부록 구성을 위한 메모

- 용어집은 Part 1~5 본문에서 처음 정의된 용어를 발췌해 가나다순으로 재정리하고, 영문 원어를 병기한다. 새로운 리서치가 필요한 항목이 아니라 기존 본문에서 정의된 내용을 그대로 재사용하는 편집 작업.
- 참고문헌은 각 파트의 research/partN_notes.md와 general_notes.md에 이미 정리된 출처 URL을 모아 arXiv 논문 → 공식 발표/가이드라인 → 언론 보도 → 업계 2차 자료(마케팅 블로그 등) 순으로 신뢰도 계층을 구분해 배치한다.
- 체크리스트 요약본은 Part 5의 자가진단 체크리스트(1장)와 로드맵(2장) 표, Part 3 7장의 GEO 실무 체크리스트를 한 장으로 압축한다. 새로운 항목을 추가하지 않고 기존 체크리스트를 재구성하는 것이 원칙(중복 리서치 불필요).

## 리서치 시 유의사항 (Part 6 관련 추가)
- 3~5년 앞을 내다보는 전망은 태생적으로 불확실하다. 모든 전망 서술은 "~라는 전망이 있다", "~로 예상된다"는 잠정적 어조를 사용하고, 확정된 사실(예: 구글이 2026년 6월까지 기본 검색 계약을 종료해야 한다는 법원 명령)과 명확히 구분해서 서술한다.
- 소송·규제 상황은 이 책 집필 시점(2026년 7월) 기준 스냅샷일 뿐이며, 이후 진행 상황이 바뀔 수 있음을 본문에 명시한다.
