# Part 6 리서치 노트 — 미래 전망과 결론 (+ 부록)

> 이 파일은 Part 6(미래 전망과 결론)에서 사용할 전망·예측 자료를 정리한다. 공통 통계는 `research/general_notes.md`, GEO 원 논문과 거버넌스 후속 연구는 `research/part3_notes.md` 참고. 부록(용어집·참고문헌·체크리스트)은 새 리서치보다 Part 1~5 리서치 노트를 재구성하는 성격이 강해 이 파일에서는 별도 절로 요약만 남긴다.

## 1. 에이전트형 커머스(Agentic Commerce) — 검색에서 "구매 대행"으로

- **정의**: 사람이 검색·비교·구매를 직접 하는 대신, AI 에이전트가 상품을 탐색·비교하고 대금 정보를 전달해 구매까지 완료하는 방식. 챗봇이 상품을 추천하고 사람이 클릭해서 사는 기존 방식과는 "AI가 구매자 역할까지 수행한다"는 점에서 구분됨.
- **OpenAI**: Stripe와 공동 개발한 **에이전틱 커머스 프로토콜(Agentic Commerce Protocol, ACP)**이 2025년 9월부터 ChatGPT에 적용. 다만 2026년 3월 5일 "즉시 결제(Instant Checkout)" 기능은 셧다운(약 30개 Shopify 입점사가 연동했던 상태). 2026년 1월 말 확인된 바로는 Shopify 판매자에게 완료된 거래 건당 4%의 수수료를 부과.
- **Perplexity**: 미국 이용자 대상 무료 에이전틱 쇼핑 기능 출시, PayPal 연동, 5,000개 이상 가맹점 접근 지원. 수익화 방식은 아직 공개하지 않음(OpenAI의 수수료 모델과 대조적으로 무료 전략을 택함).
- **Google**: 월마트·타겟·Shopify·Etsy 등 20개 이상 기업과 파트너십을 맺은 **UCP(Universal Commerce Protocol)**를 오픈 프로토콜로 추진. 의도 기반(intent-based) 탐색이 특징.
- **시장 영향**: 어도비의 2026년 2분기 AI 트래픽 리포트에 따르면 미국 소매업체로 유입되는 AI 추천 트래픽이 2026년 1분기 기준 전년 대비 **+393%** 성장했고, 2026년 3월 기준 AI 추천 트래픽의 전환율이 비-AI 트래픽보다 **42% 높았다**고 보고됨.
- 출처: [Techbuzz.ai — Perplexity 쇼핑 에이전트](https://www.techbuzz.ai/articles/perplexity-ai-launches-free-shopping-agent-to-challenge-openai), [Ask Phill — Shopify 에이전틱 커머스 가이드](https://askphill.com/blogs/blog/agentic-commerce-for-shopify-protocols-platforms-and-what-to-prioritize-in-2026), [Digital Applied — 이커머스 AI 에이전트](https://www.digitalapplied.com/blog/ecommerce-ai-agents-discovery-to-checkout-2026)
- ⚠️ 위 수치(전환율, 트래픽 성장률)는 어도비·업계 매체가 자체 집계·보도한 것으로, 책에는 "~로 보고된다"는 인용 형태로 서술.

## 2. AI 브라우저(에이전틱 브라우저)의 부상

- 2026년 상반기 기준 ChatGPT **Atlas**가 독립형 에이전틱 브라우저 중 월간활성이용자(MAU) 약 1,000만~1,500만 명으로 가장 빠르게 성장 중이라고 보고. Perplexity **Comet**은 MAU 약 300만~500만 명, Dia는 200만~300만 명 수준으로 추정(모두 2차 업계 자료 기준, 공식 발표 수치 아님).
- 크롬(Chrome)은 여전히 전 세계 브라우저 시장의 **65~70%**를 점유하며 지배적 위치를 유지하고 있으나, "AI 기능 확장" 측면에서는 구글의 제미나이 통합이 반응적(reactive) 수준에 그친다는 평가가 있음 — 즉 트래픽 점유율에서는 크롬이 압도적이지만, 에이전틱 브라우저라는 "새로운 전장"에서는 도전받는 구도.
- 이런 브라우저들의 공통점은 여러 출처를 종합해 답을 합성한 뒤 이용자에게 보여준다는 것 — 즉 "1위 노출"보다 "ChatGPT·Perplexity·제미나이가 인용하는 출처가 되는 것"이 승패를 가르는 기준으로 재확인됨(GEO의 핵심 논지와 직결).
- 출처: [Digital Applied — AI 브라우저 지형 2026](https://www.digitalapplied.com/blog/ai-browser-landscape-2026-atlas-comet-arc-dia), [No Hacks — 에이전틱 브라우저 지형](https://nohacks.co/blog/agentic-browser-landscape-2026)
- ⚠️ MAU 수치는 여러 출처가 서로 다른 추정치를 제시하며 공식 집계가 아님 — 책에는 "~로 추정된다" 수준으로만 서술.

## 3. 콘텐츠 유료화·크롤러 경제 — Cloudflare Pay Per Crawl

- **Cloudflare**가 2025년 하반기 "Pay Per Crawl" 비공개 베타를 시작. 참여 퍼블리셔 사이트에 접근하는 AI 크롤러는 사전에 결제 의사를 표명하고 서명된 요청으로 인증하지 않으면 **HTTP 402(Payment Required)** 응답을 받음. 최소 단가는 요청당 **$0.01**.
- 2026년 들어 "Pay Per Use"로 진화 — 단순 크롤링이 아니라 콘텐츠가 실제로 AI 검색 결과에 활용(가치 창출)될 때 퍼블리셔에게 지급하는 방식. 초기 파트너로 Ceramic.ai, You.com이 공개됨. OpenAI·Anthropic·Google DeepMind·Meta는 아직 이 프로그램에 참여를 공식 발표하지 않음.
- 2026년 9월 15일부터 Cloudflare는 광고가 게재된 페이지에 대해 "혼합 용도(mixed-use)" AI 크롤러(학습·검색 겸용 봇)를 기본적으로 차단하는 정책으로 전환 예정이라고 발표.
- 출처: [Forbes — Cloudflare AI 콘텐츠 유료화](https://www.forbes.com/sites/sandycarter/2026/07/01/cloudflare-moves-to-make-ai-pay-for-the-content-it-consumes/), [TechCrunch](https://techcrunch.com/2026/07/01/cloudflares-new-policy-pushes-ai-companies-to-pay-for-publishers-content/), [Martech Edge](https://martechedge.com/news/cloudflare-unveils-ai-content-controls-aeo-analytics-and-pay-per-use-model-for-the-agentic-web)
- 책에서의 시사점: Part 3에서 다룬 llms.txt·robots.txt 논의의 연장선 — "콘텐츠 접근을 어떻게 설계할 것인가"의 문제가 이제 "누가 비용을 낼 것인가"라는 경제적 문제로 확장되는 초기 단계. 2026년 상반기 기준 아직 소수 사례에 불과하지만, Part 6에서는 "지켜볼 만한 초기 신호"로 소개.

## 4. 퍼블리셔 대 AI 기업 소송전

- 뉴욕타임스가 주도하는 언론사 연합(데일리뉴스, Center for Investigative Reporting, The Intercept, Ziff Davis 등)이 OpenAI·마이크로소프트를 상대로 저작권 침해 소송 진행 중. 2026년 7월 뉴욕타임스 측은 OpenAI가 소송 초기 "학습 데이터셋과 출력 로그를 검색할 수 없다"고 주장했으나 실제로는 첫 소송 제기 이전부터 검색이 가능했다는 사실을 숨겼다며 법원에 제재(sanction)를 요청.
- 뉴욕타임스는 별도로 Perplexity도 저작권 침해로 제소 — 주요 언론사가 AI 기업을 상대로 소송을 제기한 최초 사례 중 하나로 평가됨.
- 뉴욕타임스는 2026년 1분기에만 소송 비용으로 **420만 달러**를 지출했으며, 누적 소송 비용은 **2,800만 달러**를 넘어섰다고 보고됨.
- 핵심 쟁점: AI 챗봇이 저널리즘 취재 비용을 부담하지 않으면서도 정보 출처로서 언론사와 불공정하게 경쟁하고, 언론사 웹사이트로 가는 트래픽을 흡수하고 있는가.
- 출처: [Variety](https://variety.com/2026/digital/news/new-york-times-news-outlets-accuse-openai-of-lying-lawsuit-1236805648/), [Axios](https://www.axios.com/2026/06/22/new-york-times-ai-lawsuits), [Al Jazeera](https://www.aljazeera.com/economy/2026/7/9/nyt-led-group-asks-court-to-sanction-openai-in-us-copyright-dispute), [Bloomberg Law](https://news.bloomberglaw.com/ip-law/news-outlets-perplexity-ai-suits-strike-at-existential-threat)
- 책에서의 시사점: Part 3~5에서 다룬 "AI 검색의 제로클릭 논쟁"이 산업 차원의 소송전으로 격화되고 있다는 것을 보여주는 사례. 결론이 아직 나지 않은 진행형 이슈이므로 "~로 보고된다"는 인용 형태 유지, 소송 결과를 예단하지 않음.

## 5. "검색 트래픽 25% 감소" 예측의 검증 — Gartner 2024년 예측의 현재 시점 재평가

- **원 출처**: Gartner가 2024년 2월 19일 발표한 보도자료 "Gartner Predicts Search Engine Volume Will Drop 25 Percent by 2026, Due to AI Chatbots and Other Virtual Agents" — 애널리스트 Alan Antin 발언 인용. "생성형 AI 솔루션이 기존에 전통적 검색엔진에서 수행되던 질의를 대체하는 답변 엔진(answer engine)이 되고 있다"는 것이 핵심 논지.
- 이 예측은 2024~2026년 사이 업계에서 매우 자주 인용되며 "검색은 곧 사라진다"는 식의 위기감을 확산시킨 대표적 사례.
- 그러나 2026년 시점에 이 예측을 되짚어보는 매체들은 "25% 하락"이 문자 그대로 실현되지는 않았다고 지적 — `research/general_notes.md`에 정리했듯 2026년 4월 기준 구글은 여전히 전체 검색엔진 시장의 90.02%를 점유하고 있으며, AI Overviews 노출이 확대된 이후에도 구글의 시장 점유율 자체는 크게 흔들리지 않음.
- 책에서의 활용: 이 사례를 Part 6의 도입부에서 "미래 예측을 다룰 때 취해야 할 태도"의 예시로 사용 — 업계의 극적인 예측(숫자 하나)과 실제 관찰된 변화(질적인 행동 변화)를 구분해서 봐야 한다는 이 책의 일관된 원칙을 마지막 Part에서도 재확인.
- 출처: [Gartner 공식 보도자료(2024.2.19)](https://www.gartner.com/en/newsroom/press-releases/2024-02-19-gartner-predicts-search-engine-volume-will-drop-25-percent-by-2026-due-to-ai-chatbots-and-other-virtual-agents), [Search Engine Land — 예측 재검토](https://searchengineland.com/search-engine-traffic-2026-prediction-437650), [futurefactors.ai — "Gartner Said Search Would Drop 25% in 2026. It Didn't."](https://futurefactors.ai/gartner-search-traffic-drop-prediction-2026-reality/)

## 6. GEO 거버넌스·리스크 논의 (Part 3에 이어 심화)

- **논문**: "Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots" (arXiv:2606.12439, 2026년 공개)
- **핵심 주장**: GEO는 전통적 SEO와 달리 "AI가 근거로 삼는 증거 풀(evidence pool)과 답변 생성 과정 자체"에 개입해 최종 답변에 등장하는 상품·브랜드를 조작할 수 있다는 점에서 질적으로 다른 위험을 가짐. AirOps, Profound 같은 GEO 도구 기업들이 대규모 투자를 유치하고 있다는 점도 이 시장이 이미 실질적 영향력을 갖췄다는 근거로 제시.
- **3대 리스크 범주**:
  1. **집중된 영향력(concentrated influence)**: 소수 행위자가 낮은 경쟁 구도(low contestability)와 시스템 민감성을 이용해 결과에 과도한 영향을 미칠 수 있음
  2. **불투명한 상업적 개입**: 증거·추론 과정에 광고성 정보가 드러나지 않게 섞여 들어갈 수 있음 — LLM 출력은 명확한 출처 표시(attribution)와 랭킹 근거 없이 제시되는 경우가 많아 조작에 취약
  3. **학계-산업 간 사각지대**: 오프라인 벤치마크 환경과 실제 배포 환경 사이의 가시성 비대칭 때문에 학계 연구가 실제 위험을 충분히 포착하지 못할 가능성
- **실제 사례**: 마이크로소프트가 2026년 "AI로 요약하기(Summarize with AI)" 링크에 특정 기업을 추천하도록 유도하는 숨겨진 프롬프트가 발견됐다고 보고. OECD AI 인시던트 모니터(2026)는 중국에서 발생한 GEO식 "포이즈닝(poisoning)" 사건 — LLM이 존재하지 않거나 품질이 낮은 상품을 추천하도록 조작된 사례 — 를 기록.
- **규제 시사점**: GEO는 전통적 광고 규범을 우회해 "편집 콘텐츠"와 "광고"의 경계를 흐리게 만들 수 있어 규제 공백(grey zone) 상태에 있다는 지적.
- 관련 후속 연구: "GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization" (arXiv:2605.29107, 랭킹 조작 실태를 벤치마크로 정량화하려는 시도)
- 출처: [arXiv:2606.12439](https://arxiv.org/abs/2606.12439)
- 책에서의 활용: Part 3 6장에서 다룬 "GEO의 리스크와 한계"를 Part 6에서 산업 전체의 미래 전망 맥락으로 확장 — "GEO를 잘하는 것"과 "GEO를 윤리적으로 하는 것"이 항상 일치하지는 않는다는 균형 잡힌 시각을 결론부에서 다시 강조.

## 7. 종합 — Part 6 "앞으로 3~5년" 서술에 반영할 5가지 축

1. **에이전트가 검색하고 구매까지 한다**: 사람이 결과를 클릭하는 모델에서, AI 에이전트가 탐색·비교·구매를 대행하는 모델로 이동 중(에이전틱 커머스, 에이전틱 브라우저)
2. **콘텐츠 접근에 값이 매겨지기 시작한다**: robots.txt·llms.txt 같은 "허용/안내" 수준을 넘어, Cloudflare Pay Per Crawl처럼 "누가 얼마를 낼 것인가"의 경제 문제로 진화
3. **소송과 규제가 뒤따른다**: 뉴욕타임스 등 언론사의 소송전과 GEO 거버넌스 논문이 보여주듯, 기술 변화가 법·제도 논쟁을 촉발하는 단계에 접어듦
4. **"검색이 사라진다"는 예측은 반복적으로 과장됐다**: Gartner의 2024년 예측이 문자 그대로 실현되지 않은 것처럼, 극적인 숫자보다 "행동이 어떻게 바뀌는가"를 봐야 함(구글은 여전히 검색 시장의 90%)
5. **승패 기준이 "순위"에서 "인용·언급"으로 이동한다**: 이 책 전체를 관통하는 결론과 직결 — Part 1~5의 원칙이 그대로 미래에도 유효한 이유

## 리서치 시 유의사항 (Part 6 적용)

1. 미래 예측 관련 수치(MAU 추정치, 트래픽 성장률 등)는 특히 근거가 약하고 변동성이 크므로 전부 "~로 보고된다/추정된다" 형태로 서술한다.
2. Gartner 예측 사례처럼, "극적인 예측이 실제로는 그대로 실현되지 않았다"는 사례를 의도적으로 포함해 이 책의 "카더라와 근거를 구분한다"는 원칙을 마지막까지 일관되게 유지한다.
3. 진행 중인 소송(뉴욕타임스 대 OpenAI/Perplexity 등)은 결과가 아직 나오지 않았으므로 결론을 예단하지 않고 "진행 중"이라는 상태를 명시한다.
4. 부록(용어집·참고문헌·체크리스트)은 새로운 리서치가 아니라 Part 1~6 리서치 노트 전체를 재구성하는 작업이므로, 각 항목을 원 출처가 있는 파트로 역참조한다.
