# Part 6 리서치 노트 — 미래 전망과 결론 (+ 부록)

> 이 파일은 Part 6(미래 전망과 결론)과 부록(용어집·참고문헌·체크리스트 요약)에서 사용할 자료를 정리한다. 공통 통계는 `research/general_notes.md`, GEO 원 논문 후속 연구의 상세 내용은 `research/part3_notes.md` 5절을 함께 참고. 이 파트는 성격상 "예측"을 다루므로, 모든 전망성 서술은 반드시 "~로 전망된다/예측된다"는 인용 형태를 유지하고 확정적 단언을 피한다.

## 1. 에이전틱 검색(Agentic Search)으로의 전환

- 업계 다수 자료가 공통적으로 지적하는 흐름: "AI가 답변만 해주는 시대(answer engine)"에서 "AI가 대신 실행까지 해주는 시대(agentic web/executive assistant)"로의 전환. 예: "AI won't just tell you which running shoes are best. It will actually find your size, apply a coupon, and execute the checkout."
- **구글의 에이전틱 커머스 행보(2026년)**: 구글 I/O 2026에서 통합 장바구니(Universal Cart)와 UCP(Universal Commerce Protocol, 범용 커머스 프로토콜) 확장을 발표. UCP는 Shopify, Etsy, Wayfair, Target, Walmart 등과 공동 개발했고 Adyen·아멕스·마스터카드·비자·스트라이프 등 20여 개사가 지지 선언. "에이전틱 체크아웃(agentic checkout)" 기능이 미국 내 Wayfair·Chewy·Quince 등 일부 판매자를 대상으로 검색(AI Mode 포함)에서 순차 출시 시작. "비즈니스 에이전트(Business Agent)"라는, 브랜드 목소리로 상품 문의에 답하는 가상 판매 도우미 기능도 함께 공개.
- 출처: [Google Blog: Google Shopping Universal Cart](https://blog.google/products-and-platforms/products/shopping/google-shopping-cart/), [Google Blog: Agentic checkout](https://blog.google/products-and-platforms/products/shopping/agentic-checkout-holiday-ai-shopping/), [Forbes: What Google's Universal Cart Launch Means](https://www.forbes.com/sites/claraludmir/2026/05/20/what-googles-universal-cart-launch-means-for-ai-led-shopping/)
- **에이전틱 브라우저 경쟁**: OpenAI가 2025년 10월 'ChatGPT Atlas'(맥OS 전용, Agent Mode로 다단계 작업 자동 수행)를 출시했고, Perplexity의 'Comet'은 2025년 7월 데스크톱 출시 이후 2025년 11월 안드로이드, 2026년 3월 iOS까지 크로스플랫폼 확장을 완료. 2026년 6월 기준 Atlas는 전용 에이전틱 브라우저 중 월간활성이용자(MAU) 약 1,000만~1,500만 명으로 선두, Comet은 약 300만~500만 명으로 추정 보고. 2025년 7월 이후 AI 에이전트·에이전틱 브라우저발 웹 요청이 6,900% 급증했다는 보고도 있음(출처 다양, 집계 방식 불명확 — "급증했다는 보고"로만 서술).
- 출처: [No Hacks: The Agentic Browser Landscape in 2026](https://nohacks.co/blog/agentic-browser-landscape-2026), [Human Security: ChatGPT Atlas vs Perplexity Comet](https://www.humansecurity.com/learn/blog/chatgpt-atlas-vs-perplexity-comet-agentic-browsers/)
- **책에서의 시사점**: 에이전틱 검색·커머스는 2026년 현재 "출시·확산 초기 단계"이며, 국내에는 아직 본격 상륙하지 않았다는 점을 분명히 해야 함. 그러나 구조화 데이터(Part 2 4장)와 상품 스키마, 재고·가격 정보의 기계 판독 가능성이 에이전틱 커머스 시대에는 "리치 리절트를 위한 선택 사항"이 아니라 "에이전트가 우리 상품을 아예 카트에 담을 수 있는가"를 가르는 필수 인프라가 될 가능성이 높다는 방향으로 Part 2~5 원칙과 연결.

## 2. "검색 트래픽이 사라진다"는 예측과 그에 대한 반박 — 균형 잡힌 서술 필요

- **Gartner의 예측(2024년 2월 19일 발표)**: 전통 검색엔진 쿼리량이 **2026년까지 25% 감소**할 것이라는 예측을 공식 보도자료로 발표. 이후 일부 2차 자료는 "2028년까지 50% 감소"라는 후속 예측도 인용하고 있으나, 이 50% 수치의 1차 출처(공식 Gartner 리포트)는 이번 세션에서 직접 확인하지 못함 — 책에는 25% 예측(공식 확인됨)을 중심으로 서술하고, 50% 수치는 "일부 2차 자료가 인용하는 후속 전망"이라고 신중하게 표기.
- 출처: [Gartner 공식 보도자료(2024.2.19)](https://www.gartner.com/en/newsroom/press-releases/2024-02-19-gartner-predicts-search-engine-volume-will-drop-25-percent-by-2026-due-to-ai-chatbots-and-other-virtual-agents)
- **반박·재검토**: Search Engine Journal 등은 이 예측에 대해 여러 논점을 제기 — (1) AI 언어모델은 뉴스·소셜미디어처럼 초 단위로 갱신되는 색인을 만들기 어렵다는 기술적 한계, (2) 예측 발표 이후에도 뚜렷한 감소 신호가 관측되지 않았다는 지적, (3) 챗봇 이용 급증이 "신기함(novelty)" 효과일 수 있고 지속적 행동 변화로 이어질지는 불확실하다는 지적.
- **2026년 중반 현재 실제 상황(교차 확인)**: `general_notes.md`에 정리했듯 Google은 2026년 4월 기준 전체 검색 시장의 **90.02%**(StatCounter, 전 기기 기준)를 유지하고 있음 — 즉 "검색 자체가 사라진다"는 예측은 2026년 중반 시점까지는 실현되지 않은 것으로 보이나, 동시에 Google도 AI Overviews·AI Mode를 통해 스스로 "AI 답변형 검색"으로 진화하고 있다는 점이 예측이 단순히 "틀렸다"고 보기도 어렵게 만드는 지점. 책에서는 "쿼리량 자체는 예측만큼 줄지 않았지만, 검색 결과의 형태와 트래픽이 웹사이트로 흘러가는 방식은 이미 근본적으로 바뀌었다"는 절충적 결론으로 서술 권장.
- 출처: [Search Engine Journal: 7 Reasons To Be Skeptical](https://www.searchenginejournal.com/why-prediction-of-25-search-volume-drop-due-to-chatbots-fails-scrutiny/511270/), [Future Factors: Gartner Said Search Would Drop 25%. It Didn't.](https://futurefactors.ai/gartner-search-traffic-drop-prediction-2026-reality/)
- **Forrester의 B2B 관련 관측**: B2B 시장에서 AI 기반 검색이 이미 오가닉 트래픽의 2~6%를 차지하며, 전월 대비 약 40%씩 성장 중이라는 관측(2차 인용, 원 리포트 미확인 — "~로 관측된다"로 서술).

## 3. 용어 정리: SEO vs AEO vs GEO — 부록 용어집에도 반영

- **AEO(Answer Engine Optimization, 답변 엔진 최적화)**: 구글이 특성 스니펫(featured snippets)·지식 패널을 도입하던 시기(2010년대 중후반)부터 쓰이기 시작한 개념. "검색엔진이 내 콘텐츠를 이용해 질문에 직접 답하도록" 콘텐츠를 구성하는 최적화.
- **GEO(Generative Engine Optimization)**: Part 3에서 다룬 대로 2023년 학계에서 명명된, ChatGPT·Perplexity 같은 생성형 AI가 답변을 만들 때 내 콘텐츠를 인용하도록 만드는 최적화.
- 업계 다수 자료가 정리하는 구분: "AEO는 답을 추출하기 쉽게 만드는 것(포맷의 문제), GEO는 그 답을 얻어내는 것(신뢰의 문제)"라는 표현이 반복 등장. 실무적으로는 GEO가 AEO라는 큰 우산 안의 "생성형 AI 특화 하위 분야"로 취급되는 경우가 많음. 다만 업계 자체에서도 "AEO·GEO·GSO 등 용어가 난립하고 있고 실질적으로 같은 것을 가리키는 경우가 많다"는 자성의 목소리도 존재.
- **책에서의 서술 원칙**: 이 책 전체에서는 GEO를 핵심 용어로 유지해왔으므로(Part 3 근거), Part 6에서는 "AEO라는 용어도 업계에서 함께 쓰이고 있으며 사실상 GEO와 상당 부분 겹치는 개념"이라고 짧게 언급하고, 독자가 다른 자료에서 AEO를 접했을 때 혼란스럽지 않도록 다리를 놓는 역할만 수행. 용어 전쟁 자체에 깊이 들어가지 않음.
- 출처: [Profound: AEO vs. GEO](https://www.tryprofound.com/blog/aeo-vs-geo), [Digiday: WTF are GEO and AEO?](https://digiday.com/media/wtf-are-geo-and-aeo-and-how-they-differ-from-seo/)

## 4. GEO 학술 연구의 최신 흐름 — IF-GEO (arXiv:2601.13938)

- **논문**: "IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query Generative Engine Optimization" (arXiv:2601.13938, 2026년 1월 20일 제출)
- **저자**: Heyang Zhou, JiaJia Chen, Xiaolu Chen, Jie Bao, Zhen Chen, Yong Liao
- **문제의식**: 실제 웹페이지 하나는 서로 다른 여러 질문(query)에 대한 답으로 인용될 수 있는데, 어떤 질문에 최적화된 수정이 다른 질문에는 오히려 불리하게 작용하는 "상충하는 수정 요구(conflicting revision requirements)"가 발생한다는 것. 콘텐츠에 넣을 수 있는 분량(budget)은 한정돼 있으므로, 이는 일종의 제약 최적화 문제.
- **제안 방법**: "발산 후 수렴(diverge-then-converge)" 2단계 프레임워크. ① 대표성 있는 잠재 질문들에서 서로 다른 최적화 선호를 추출하고, ② 이 선호들을 "충돌을 인식하는 지시 융합(conflict-aware instruction fusion)"으로 조율해 하나의 통합 수정 청사진(Global Revision Blueprint)을 만들어 편집을 가이드하는 방식. 여러 질문에 걸친 안정성을 정량화하는 별도의 위험 인식 안정성 지표(risk-aware stability metrics)도 함께 제안.
- **책에서의 시사점**: 원 GEO 논문(2311.09735)이 "어떤 전략을 쓰면 인용이 늘어나는가"라는 1차원적 질문에 답했다면, 후속 연구들은 "실제 웹페이지 하나가 수십·수백 개의 서로 다른 질문에 응답해야 하는 현실"을 반영해 훨씬 정교한 문제로 나아가고 있음을 보여주는 사례. 이는 GEO가 학술적으로도 여전히 활발히 발전 중인 분야라는 근거로 Part 6 1장에 활용.
- 출처: [arXiv:2601.13938](https://arxiv.org/abs/2601.13938), [arXiv HTML 전문](https://arxiv.org/html/2601.13938v1)

## 5. 콘텐츠 품질 백래시 — "AI 슬롭(AI Slop)"과 구글의 대응

- 2025~2026년 사이 AI로 대량 생산된 저품질·독창성 없는 콘텐츠를 가리키는 "AI 슬롭(AI slop)"이라는 표현이 업계에서 널리 쓰이기 시작. 기존 상위 검색결과를 그대로 재조합해 새로운 가치를 더하지 않는 글이 대표적 사례로 지목됨.
- **구글 2026년 3월 스팸 업데이트**(2026.3.24~3.25 진행으로 보고): AI 콘텐츠를 대량 생산하는 사이트들이 2주 사이 오가닉 트래픽의 50~80%를 잃었다는 보고. 구글은 특정 콘텐츠가 "동일한 템플릿 콘텐츠를 대량 생산하는 계정 클러스터에 속하는가"를 스팸 판정의 핵심 신호로 활용한다고 알려짐. 이후 2026년 6월에도 추가 스팸 업데이트가 있었다는 보고.
- 구글 서치 리에종(Search Liaison)의 공식 입장으로 자주 인용되는 표현: "우리는 AI에 반대하는 것이 아니라, 저품질(crap)에 반대하는 것"이라는 취지의 언급 — AI로 콘텐츠를 보조 작성하는 것 자체가 문제가 아니라, 실질적 전문성·근거 없이 대량 생산되는 획일적 콘텐츠가 문제라는 구분.
- **원본성(originality)이 새로운 해자(moat)**: 업계 다수가 공통적으로 강조하는 조언 — "모델은 페이지 순위를 매기는 것이 아니라 답을 조합한다. 당신의 역할은 가져오고 검증하고 종합하기 가장 쉽고 신뢰할 수 있는 조각이 되는 것"이라는 표현, 그리고 "복제 불가능한 원본 데이터, 새로운 프레임워크, 모델이 기존 세 페이지에서 종합해낼 수 없는 1차 경험"이 유일하게 누적되는 경쟁 우위라는 관점.
- **책에서의 시사점**: 이는 Part 3에서 다룬 GEO 원 논문의 원칙(통계·인용구·외부 출처)과, Part 2에서 다룬 E-E-A-T(경험·전문성)가 결국 "AI 시대에도 통하는 동일한 원칙"이라는 결론으로 수렴한다는 것을 보여주는 근거로 Part 6 2장(저자의 결론)에 연결.
- 출처: [NoGood: How Google Is Killing AI Slop At Scale](https://nogood.io/blog/google-ai-slop/), [TrueRanker: Google February 2026 Core Update](https://trueranker.com/blog/google-discover-core-update-february-2026-ai-slop/)

## 6. 네이버의 중장기 전략 (general_notes.md 보완, Part 6용 최신 확인)

- 네이버는 'AI 검색'을 넘어 'AI 통합 에이전트' 구현을 목표로 제시(2026년 실적 발표 기준). 자사 강점으로 (1) 서비스 시나리오에 최적화된 프로덕트 네이티브 LLM, (2) 100억 건 규모 자체 데이터·API 도구, (3) 안정적 서비스 운영을 위한 "하네스 엔지니어링" 역량을 꼽음.
- 콘텐츠 생태계 활성화에 향후 5년간 1조 원 투입 계획 발표 — AI 브리핑·AI탭 인용에 대한 보상(네이버 메이트, `general_notes.md` 참고)이 장기적으로 확대될 가능성을 시사.
- 쇼핑 에이전트를 "검색·탐색에서 구매 전환까지 잇는 수익 모델"로 육성한다는 방향 — 앞서 1절에서 다룬 구글의 에이전틱 커머스 흐름과 유사한 방향으로, 국내에서도 에이전틱 커머스가 몇 년 내 본격화될 가능성을 시사하는 근거로 활용 가능.
- 출처: [디지털데일리 컨콜 종합](https://m.ddaily.co.kr/page/view/2026043010325149023), [딜사이트: 네이버 AI 검색 경쟁력](https://dealsite.co.kr/articles/164726)
- **주의**: 네이버의 AI 수익화·리더십에 대한 국내 언론의 회의적 시선(투자 대비 수익 불투명 지적)도 함께 보고되고 있어("네이버, 성장 기대 꺼지나…AI 전략 물음표" 등), Part 6에서는 네이버의 공식 전략 발표와 이에 대한 시장의 엇갈린 평가를 균형 있게 함께 언급.

## 7. 리서치 시 유의사항 (Part 6 적용)

1. 이 파트는 특성상 예측·전망을 다루므로, general_notes.md의 원칙(수치는 "~로 보고된다" 인용 형태 유지)을 가장 엄격하게 적용해야 한다.
2. Gartner 예측처럼 "발표된 예측"과 "실제 결과"를 구분해 서술하고, 예측이 빗나갔다고 단정하지 말고 "2026년 중반 현재까지는 확인되지 않았다" 정도로 신중하게 서술한다.
3. 에이전틱 커머스·브라우저 관련 수치(MAU 등)는 특히 출처마다 편차가 크므로 범위(예: "1,000만~1,500만 명으로 추정")로 서술한다.
4. 부록의 참고문헌 목록은 Part 1~6 리서치 노트에 등장한 학술 논문(arXiv 번호 포함)과 핵심 1차 출처(구글 공식 블로그, Gartner 공식 자료, 네이버 공식 발표 등)를 우선순위로 정리하고, 2차 마케팅 블로그는 "참고 통계 출처"로 별도 구분한다.
