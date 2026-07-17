## 부록

이 책 전체에서 사용한 용어를 다시 찾아볼 수 있는 용어집, 인용한 논문·자료의 출처 목록, 그리고 Part 5에서 다룬 실행 도구를 한 장으로 압축한 체크리스트 요약본을 정리했습니다. 책을 처음부터 다시 읽지 않고도, 필요할 때 이 부록만 펼쳐서 용어를 확인하거나 우리 사이트의 현재 상태를 점검하는 용도로 활용하시길 권합니다.

---

### 1. 용어집

같은 개념이라도 국문 용어와 영문 약어가 혼용되는 경우가 많아, 두 갈래로 나눠 정리했습니다. 국문 고유 용어는 가나다순으로, 영문 약어·용어는 알파벳순으로 배열했습니다. 각 항목 옆에는 본문에서 주로 다룬 Part를 표기했습니다.

#### 국문 용어 (가나다순)

| 용어 | 정의 | 관련 Part |
|---|---|---|
| 구글 폭탄(Google Bombing) | 다수가 조직적으로 같은 앵커 텍스트를 걸어 특정 페이지의 순위를 인위적으로 조작하는 행위. 2003년 "miserable failure" 사례가 대표적 | Part 1 |
| 구조화 데이터(Structured Data) | 검색엔진과 AI 엔진이 콘텐츠의 의미(상품·리뷰·FAQ 등)를 기계적으로 이해하도록 명시하는 마크업. schema.org 어휘, JSON-LD 형식이 대표적 | Part 2, 5 |
| 기술적 SEO(Technical SEO) | 검색엔진이 사이트를 잘 찾고 잘 읽을 수 있게 만드는 인프라 작업. 크롤링·인덱싱 최적화, 속도, 구조화 데이터, robots.txt 등을 포함 | Part 1 |
| 네이버 메이트 | 네이버가 AI 브리핑 인용 실적에 따라 창작자에게 활동비를 지원하는 펠로우십 프로그램 | Part 4 |
| 도어웨이 페이지(Doorway Page) | 검색엔진 상위 노출만을 목적으로 만든, 실제 이용자에게는 별 의미 없는 페이지. BMW.de 클로킹 사건에서 활용됨 | Part 1 |
| 랭크브레인(RankBrain) | 2015년 도입된 구글의 머신러닝 기반 랭킹 요소. 처음 보는 검색어의 의도를 추론하는 역할 | Part 2 |
| 링크팜(Link Farm) | 페이지랭크를 인위적으로 높이기 위해 서로 링크만 걸어주는 목적으로 만들어진 사이트 네트워크 | Part 1 |
| 온페이지 SEO / 오프페이지 SEO | 온페이지는 페이지 내부(제목·구조·콘텐츠), 오프페이지는 페이지 외부(백링크·브랜드 언급) 신호를 다루는 최적화 영역 | Part 1 |
| 이중 최적화 | 한국 시장에서 구글 SEO와 네이버 AI 브리핑 GEO를 동시에 대응해야 한다는 이 책의 핵심 전략 개념 | Part 4 |
| 인용 도메인 교체율 | AI 엔진이 인용하는 출처 도메인이 일정 기간 동안 얼마나 교체되는지를 나타내는 지표. 도구사(Profound) 자체 발표 기준 | Part 5 |
| 임베딩(Embedding) | 단어나 문장의 의미를 컴퓨터가 계산할 수 있는 숫자 벡터로 변환한 것. RAG의 검색 단계에서 활용됨 | Part 3 |
| 제로클릭(Zero-Click) | 이용자가 검색 결과나 AI 요약에서 답을 바로 확인하고 원본 페이지를 클릭하지 않는 현상 | Part 2, 5, 6 |
| 코어 업데이트(Core Update) | 구글이 정기적으로 시행하는 광범위한 랭킹 알고리즘 개편. 2024년부터 헬프풀 콘텐츠 신호가 코어 업데이트에 통합됨 | Part 2 |
| 코어 웹 바이탈(Core Web Vitals) | 페이지의 실사용 성능을 재는 세 가지 지표(LCP·INP·CLS)의 총칭 | Part 2, 5 |
| 클로킹(Cloaking) | 검색엔진 크롤러와 실제 이용자에게 서로 다른 콘텐츠를 보여주는 수법. 구글 가이드라인의 명백한 위반 행위 | Part 1 |
| 크롤 예산(Crawl Budget) | 검색엔진 크롤러가 한 사이트를 방문해 쓸 수 있는 시간·리소스의 한도 | Part 1 |
| 크롤링(Crawling) / 인덱싱(Indexing) | 크롤링은 검색엔진이 웹페이지를 발견하고 방문하는 과정, 인덱싱은 발견한 페이지의 내용을 데이터베이스에 등록하는 과정 | Part 1 |
| 키워드 스터핑(Keyword Stuffing) | 콘텐츠의 자연스러운 흐름과 무관하게 특정 키워드를 반복해서 억지로 삽입하는 초기 SEO 조작 수법 | Part 1 |
| 판다(Panda) | 2011년 도입된 구글 알고리즘 업데이트. 저품질·중복 콘텐츠(콘텐츠 팜)를 걸러내는 것이 목적 | Part 2 |
| 페이지랭크(PageRank) | 링크의 양과 질로 페이지의 신뢰도를 평가하는 구글 창업 초기 알고리즘. 래리 페이지·세르게이 브린이 1996년 고안 | Part 1 |
| 펭귄(Penguin) | 2012년 도입된 구글 알고리즘 업데이트. 부자연스러운 링크 조작(링크팜, 유료 링크)을 걸러내는 것이 목적 | Part 2 |
| 하이퍼클로바X(HyperCLOVA X) | 네이버가 자체 개발한 대규모 언어모델. AI 브리핑·AI탭의 기반 기술 | Part 4 |
| 허밍버드(Hummingbird) | 2013년 도입된 구글 알고리즘. 단어 매칭에서 문장 전체의 의미를 이해하는 방향으로 전환한 update | Part 2 |
| 헬프풀 콘텐츠 업데이트(Helpful Content Update) | 2022년 도입된 구글 업데이트. 검색엔진 순위만을 노린 콘텐츠보다 사람에게 실질적으로 도움이 되는 콘텐츠를 우대 | Part 2 |

#### 영문 약어·용어 (알파벳순)

| 약어/용어 | 정의 | 관련 Part |
|---|---|---|
| AI Mode | 구글의 대화형 AI 검색 인터페이스. 2026년 5월 기준 월간활성이용자(MAU) 10억 명 돌파 | Part 2 |
| AI Overviews | 구글 검색 결과 상단에 AI가 생성한 요약 답변을 제공하는 기능 | Part 2 |
| AI 브리핑 | 네이버가 하이퍼클로바X 기반으로 제공하는 검색어 요약 답변 기능(2025년 3월 도입) | Part 4 |
| AI탭 | 네이버의 대화형 검색 인터페이스(2026년 6월 정식 출시) | Part 4 |
| BERT | 2019년 도입된 구글의 자연어 처리 모델 기반 업데이트. 문장을 양방향으로 이해해 검색어의 맥락을 파악 | Part 2 |
| C-Rank / D.I.A | 네이버의 블로그·콘텐츠 신뢰도 평가 알고리즘(C-Rank)과 문서 만족도 평가 알고리즘(D.I.A) | Part 4 |
| Citation Recall / Citation Precision | GEO 원 논문이 제안한 지표. 인용 가능한 콘텐츠 중 실제 인용된 비율(Recall)과 인용된 것 중 정확한 비율(Precision) | Part 3 |
| E-E-A-T | 경험(Experience)·전문성(Expertise)·권위성(Authoritativeness)·신뢰성(Trustworthiness). 구글 품질 평가자 가이드라인의 핵심 평가 기준 | Part 2 |
| GEO(Generative Engine Optimization) | 생성형 엔진 최적화. AI 엔진이 답변을 생성할 때 자사 콘텐츠가 근거로 인용되도록 만드는 전략. 2023년 프린스턴대 등 연구진이 학술적으로 명명 | Part 3 |
| GEO-BENCH | GEO 원 논문이 구축한 9개 도메인·1만 개 쿼리 규모의 벤치마크 데이터셋 | Part 3 |
| Impression Score | GEO 원 논문의 지표. AI 응답 안에서 특정 소스가 차지하는 비중을 위치 가중치까지 반영해 계산 | Part 3 |
| llms.txt | 사이트 루트에 두어 LLM에게 중요 콘텐츠 위치를 안내하는 비공식 표준 마크다운 파일(2024년 제안) | Part 3 |
| MCP(Model Context Protocol) | AI 모델이 외부 도구·데이터와 상호작용하는 방식을 표준화한 개방형 규격(2024년 11월 앤트로픽 공개) | Part 6 |
| RAG(Retrieval-Augmented Generation) | 검색으로 찾아낸 외부 정보를 근거로 삼아 답을 생성하는 LLM 응답 생성 방식 | Part 3 |
| robots.txt | 검색엔진·AI 크롤러의 접근 허용·차단 규칙을 명시하는 사이트 루트의 표준 파일 | Part 3 |
| Yeti | 네이버 검색의 공식 크롤러 이름 | Part 4 |
| YMYL(Your Money or Your Life) | 이용자의 금전·건강·안전에 직접 영향을 미쳐 특히 엄격하게 평가되는 페이지 범주 | Part 2 |

---

### 2. 참고문헌·자료 목록

이 책에서 인용한 자료 중 여러 Part에 걸쳐 공통으로 참고했거나 핵심적인 근거로 사용된 자료를 정리했습니다. Part별 세부 출처 전체 목록은 각 `research/partN_notes.md` 파일에 정리되어 있으므로, 특정 주장의 원출처를 더 자세히 확인하고 싶다면 해당 파일을 참고하시길 권합니다.

**학술 논문**

- Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., Deshpande, A. (2023). *GEO: Generative Engine Optimization*. arXiv:2311.09735. KDD '24 발표
- *Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots*. arXiv:2606.12439
- *IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query GEO*. arXiv:2601.13938
- *Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026)*. arXiv:2607.14035

**Part 1 — 역사적 사건**

- Wikipedia, *Timeline of web search engines*; *Political Google bombs in the 2004 U.S. presidential election*
- Forbes, The Register (BMW.de 클로킹 사건, 2006)
- Search Engine Land, Fortune (JC Penney 링크 스킴 사건, 2011)

**Part 2 — 구글 알고리즘·E-E-A-T·Core Web Vitals·구조화 데이터**

- Google Search Central 공식 블로그(헬프풀 콘텐츠 업데이트, E-E-A-T 가이드라인, Core Web Vitals 정의)
- Search Engine Land, Search Engine Journal(팬더·펭귄·허밍버드·랭크브레인·BERT·코어 업데이트 연혁)
- web.dev(Core Web Vitals 임계값, INP 지표 교체)
- Google 품질 평가자 가이드라인 원문(PDF)

**Part 3 — GEO·LLM·AI 크롤러**

- OpenAI, Anthropic, Google, Microsoft/Bing 공식 개발자 문서(각 엔진의 검색·크롤러 동작 방식)
- llmstxt.org(llms.txt 표준 제안), SE Ranking 등의 llms.txt 채택률 조사
- Search Engine Land(AI 검색엔진의 출처 인용 경향 연구)

**Part 4 — 한국 검색 시장·네이버**

- StatCounter(한국 검색엔진 시장 점유율)
- 네이버 공식 뉴스룸(navercorp.com) 보도자료(AI 브리핑, AI탭, 네이버 메이트)
- AI타임스, 지디넷코리아, 전자신문 등 국내 IT 전문 매체

**Part 5 — 실전 도구·업종별 사례**

- Google Search Console 공식 문서(생성형 AI 성과 리포트)
- Ahrefs, Semrush 공식 요금 페이지 및 블로그(브랜드 언급-AI 인용 상관관계 연구 포함)
- Otterly, Peec AI, Profound 등 AI 인용 모니터링 도구 공식 자료

**Part 6 — 시장 전망**

- Gartner 공식 보도자료(2024년 검색 트래픽 감소 예측)
- Visa, Mastercard 공식 발표(에이전틱 커머스), Anthropic 공식 발표·Wikipedia(MCP)
- Precedence Research, SNS Insider(AI 검색 시장 규모 전망), Semrush(SEO 채용시장 리포트)

> **일러두기**: 이 책에 인용된 통계 중 상당수는 SEO 마케팅 기업·에이전시·도구사가 자체적으로 집계·발표한 자료입니다. 학술 논문이나 기업의 공식 발표(구글, 네이버, Gartner 등)와는 신뢰 수준이 다르므로, 본문에서도 "~로 보고된다", "~라는 추정이 있다"는 식으로 구분해 서술했습니다. 특히 AI 검색 관련 수치는 변동이 매우 빠르므로, 중요한 의사결정에 사용하기 전에는 반드시 원출처에서 최신 수치를 다시 확인하시길 권합니다.

---

### 3. 체크리스트 요약본

Part 5에서 다룬 자가진단·로드맵·도구 선택·실수 점검 체크리스트를 한 장으로 압축했습니다. 분기마다 한 번씩 훑어보는 용도로 활용하시길 권합니다.

**자가진단 (4개 영역, Part 5 1장)**

| 영역 | 핵심 점검 항목 |
|---|---|
| 기술적 기반 | 서치 콘솔·서치어드바이저 등록 / 색인·크롤링 오류 없음 / Core Web Vitals 양호 / robots.txt에 AI 크롤러 규칙 명시 |
| 콘텐츠 | 통계·인용구·외부 출처 포함 / E-E-A-T 관점의 작성자 정보·근거 명시 |
| 구조화 데이터 | 페이지 유형별 스키마 적용 / Rich Results Test·Schema Markup Validator 통과 |
| AI 검색 대응 | ChatGPT·Perplexity·구글 AI Overviews에서 우리 브랜드 언급 여부 확인 / 네이버 AI 브리핑·AI탭에서 인용 출처 확인 |

**단계별 로드맵 (Part 5 2장)**

| 구간 | 핵심 목표 |
|---|---|
| 1~3개월 | 서치 콘솔·서치어드바이저 등록, 색인·크롤링 오류 수정, Core Web Vitals 개선, robots.txt 재설계 |
| 3~6개월 | 통계·인용구·외부 출처 보강, E-E-A-T 신호 강화, 리스크 낮은 백링크(깨진 링크·미링크 언급 회수) 확보 |
| 6개월 이상 | AI 인용 모니터링 정례화, 이중 최적화(구글 SEO + 네이버 GEO) 점검, 자가진단부터 순환 반복 |

**도구 선택 (Part 5 3장)**

- 예산이 없다면: 서치 콘솔, PageSpeed Insights, Screaming Frog 무료 버전, 네이버 서치어드바이저부터 시작
- 유료 도구는 무료 체험판으로 필요성을 먼저 확인한 뒤 도입
- AI 인용 모니터링은 유료 도구 없이도 ChatGPT·Perplexity·AI Overviews·AI 브리핑에 수동으로 질문해보는 것만으로 시작 가능
- 모든 요금 정보는 도입 직전 공식 홈페이지에서 재확인

**자주 하는 실수 여섯 가지 (Part 5 5장)**

1. "AI 검색이 뜨니 SEO는 안 해도 된다"는 오해로 예산을 줄이고 있지 않은가
2. 키워드를 여전히 기계적으로 반복하거나, 반대로 아예 무시하고 있지 않은가
3. 몇 주 안에 순위·인용 변화를 기대하며 조급해하고 있지 않은가
4. 마지막 점검이 3개월을 넘기지 않았는가
5. 브랜드 권위를 한두 채널에만 의존해 쌓으려 하고 있지 않은가
6. 도구 도입 자체를 목표로 삼고, 무엇을 측정할지는 정하지 않은 채 예산부터 쓰고 있지 않은가

> **참고자료**: `research/part6_notes.md`(용어 매핑 근거), `research/general_notes.md`, `research/part1_notes.md` ~ `research/part5_notes.md`(Part별 세부 출처 전체 목록) 참고
