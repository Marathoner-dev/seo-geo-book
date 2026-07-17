## 부록

이 책의 본문은 여기서 끝나지만, 부록은 실무에서 필요할 때마다 사전처럼 펼쳐 보시라고 따로 구성했습니다. 1절은 본문에서 처음 등장할 때마다 정의했던 용어들을 가나다순으로 다시 모은 용어집이고, 2절은 이 책이 인용한 출처 전체를 신뢰도 계층별로 정리한 참고문헌 목록이며, 3절은 Part 3·5에서 각각 소개한 체크리스트와 로드맵을 한 장으로 압축한 요약본입니다. 어느 것도 새로운 내용은 아닙니다. 본문에서 이미 근거와 함께 설명한 것들을 찾아보기 쉽게 재배열했을 뿐입니다.

---

## 1. 용어집 (가나다순)

> 각 항목 뒤 괄호는 이 용어가 본문에서 자세히 다뤄진 Part를 가리킵니다. 정확한 정의와 근거는 해당 Part 본문을 확인하시길 권합니다.

**AI 브리핑** — 네이버가 2025년 3월 하이퍼클로바X 기반으로 도입한 검색 요약 답변 기능. 검색어 요약 + 출처 제시 + 개인화 추천을 결합. (Part 4)

**AI 오버뷰(AI Overviews)** — 구글이 검색 결과 최상단에 보여주는 AI 생성 요약 답변. 2026년 상반기 기준 추적 쿼리의 약 절반 안팎에 노출된다고 보고됨. (Part 2)

**AI 모드(AI Mode)** — 구글의 대화형 검색 기능. 2026년 5월 기준 월간활성이용자 10억 명을 돌파했다고 발표됨. (Part 2)

**AI탭** — 네이버의 대화형 검색 기능. 2026년 4월 베타 → 6월 정식 출시. 검색을 넘어 예약·실행까지 연결하는 에이전틱 검색을 표방. (Part 4, 6)

**AP2(Agent Payments Protocol)** — 구글이 2025년 9월 발표한 AI 에이전트 결제 표준 프로토콜. (Part 6)

**BERT** — 2019년 10월 구글이 도입한 자연어처리 모델. 문장 내 단어를 양방향으로 동시에 고려해 문맥을 이해. (Part 2)

**C-Rank** — 네이버가 2016년 도입한 블로그 신뢰도 평가 알고리즘. 맥락·내용·연결된 활동을 종합해 "출처(블로그)의 신뢰도"를 평가. (Part 4)

**D.I.A(Deep Intent Analysis)** — C-Rank 이후 네이버가 추가한 문서 단위 로직. 개별 문서가 실제 경험에 기반해 검색 의도에 맞게 쓰였는지를 평가. (Part 4)

**E-E-A-T** — 경험(Experience)·전문성(Expertise)·권위성(Authoritativeness)·신뢰성(Trustworthiness)의 약자. 구글 품질 평가자 가이드라인의 핵심 개념이나, 구글 공식 입장상 "그 자체가 직접적인 랭킹 요소는 아니다." (Part 2)

**GEO(Generative Engine Optimization, 생성형 엔진 최적화)** — AI가 답변을 생성할 때 그 답변의 근거로 내 콘텐츠가 인용되도록 최적화하는 것. 2023년 11월 Aggarwal 외(프린스턴大 등) 논문이 학술적으로 명명. (Part 1, 3)

**GEO-BENCH** — GEO 원 논문이 구축한 9개 소스·25개 도메인, 총 1만 개 쿼리로 이루어진 벤치마크. (Part 3)

**Impression Score / Citation Recall / Citation Precision** — GEO 원 논문이 제안한 3대 평가지표. 각각 AI 응답 내 자기 소스가 차지하는 비중(위치 가중), 인용 가능한 콘텐츠 중 실제 인용 비율, 인용된 것 중 정확한 비율을 뜻함. (Part 3)

**JSON-LD** — 구조화 데이터를 웹페이지에 삽입하는 대표적 형식. `<script type="application/ld+json">` 태그로 삽입. (Part 2)

**RAG(Retrieval-Augmented Generation, 검색 증강 생성)** — LLM이 답을 만들기 전 외부 데이터를 검색해 그 내용을 근거로 활용하는 기법. "검색 → 생성"의 2단계로 단순화해 이해할 수 있음. (Part 3)

**Yeti** — 네이버의 공식 웹 크롤러. robots.txt 설정 시 Googlebot과 함께 명시해야 하는 대상. (Part 4)

**YMYL(Your Money or Your Life)** — 건강·금융·안전 등 부정확한 정보가 실제 해를 끼칠 수 있는 주제 범주. 이런 페이지는 품질 평가 기준이 더 엄격하게 적용됨. (Part 2)

**검색 의도(search intent)** — 검색어를 입력한 사람이 진짜로 원하는 것. 정보 탐색형·탐색형·거래형·상업적 조사형 네 가지로 분류. (Part 1)

**구글 폭탄(Google bombing)** — 다수가 조직적으로 특정 앵커 텍스트를 사용한 링크를 걸어 검색 결과를 조작하는 수법. 2003년 부시 대통령 백악관 약력 페이지 사례가 대표적. (Part 1)

**구조화 데이터(structured data)** — schema.org 어휘를 표준으로 삼아 웹페이지 콘텐츠의 의미를 기계가 읽을 수 있는 형식으로 명시하는 것. 리치 리절트 자격 획득과, AI가 콘텐츠를 정확히 파싱하는 데 도움을 준다고 업계는 관찰. (Part 1, 2)

**크롤 예산(crawl budget)** — 크롤러가 한 사이트를 방문해 쓸 수 있는 한정된 시간·리소스. 대규모 사이트에서 특히 중요한 개념. (Part 1)

**크롤링(crawling) / 인덱싱(indexing) / 랭킹(ranking)** — 검색엔진이 페이지를 발견하고(크롤링), 이해해 저장하고(인덱싱), 검색어와 맞는 순서로 줄 세우는(랭킹) 3단계 과정. SEO는 이 세 단계 각각에 개입하는 일. (Part 1)

**클로킹(cloaking)** — 검색엔진과 실제 방문자에게 서로 다른 내용을 보여주는 수법. 2006년 BMW.de 인덱스 제외 사건의 원인. (Part 1)

**콘텐츠 팜(content farm)** — 검색 순위만을 노리고 저품질·중복 콘텐츠를 대량 생산하는 사이트. 2011년 팬더 업데이트의 표적. (Part 2)

**Core Web Vitals(코어 웹 바이탈)** — 구글이 정의한 실사용자 체감 성능 지표 3종(LCP·INP·CLS). 랭킹에 "제한적으로" 반영된다고 구글이 공식 명시. (Part 2)
- **LCP(Largest Contentful Paint)**: 가장 큰 콘텐츠 요소가 렌더링되는 시간. "좋음" 기준 2.5초 이내.
- **INP(Interaction to Next Paint)**: 상호작용 후 다음 화면 갱신까지의 응답 시간. "좋음" 기준 200밀리초 이하. 2024년 3월 기존 FID를 공식 대체.
- **CLS(Cumulative Layout Shift)**: 예기치 않은 레이아웃 이동의 누적량. "좋음" 기준 0.1 이하.

**키워드 스터핑(keyword stuffing)** — 콘텐츠 흐름과 무관하게 특정 키워드를 억지로 반복 삽입하는 초기 SEO 수법. GEO 시대에도 부정적 효과가 보고됨. (Part 1, 3)

**팬더(Panda) / 펭귄(Penguin) / 허밍버드(Hummingbird) / 랭크브레인(RankBrain)** — 구글의 주요 알고리즘 업데이트. 각각 저품질 콘텐츠(2011), 인위적 링크 조작(2012), 의미 기반 검색(2013), 머신러닝 기반 쿼리 이해(2015)를 겨냥. (Part 1, 2)

**페이지랭크(PageRank)** — 1996년 래리 페이지·세르게이 브린이 고안한 알고리즘. 링크의 양과 질로 페이지의 신뢰도를 평가. 구글 창립(1998)의 기술적 토대. (Part 1)

**하이퍼클로바X** — 네이버클라우드가 개발한 자체 대규모 언어모델. AI 브리핑·AI탭의 기반 기술. (Part 4)

**헬프풀 콘텐츠 업데이트(Helpful Content Update)** — 2022년 구글이 도입한, "검색엔진이 아니라 사람을 위해 쓴" 콘텐츠를 우대하는 알고리즘. 2024년 3월 core update 안으로 통합됨. (Part 2)

**형태소 분석(morphological analysis)** — 한국어처럼 조사·어미가 단어에 결합하는 교착어를 처리하기 위한 자연어처리 기법. 한국어 SEO·GEO 실무에서 영어와 다른 접근이 필요한 이유. (Part 4)

**E-E-A-T의 확장판, GEO의 리스크 관련 개념**: **집중된 영향력(concentrated influence)**, **선택 편향(selection bias)** 등은 Part 3 6장·Part 6에서 다룬 GEO 거버넌스 논의의 핵심 개념으로, "AI 인용이 소수 출처에 쏠리고 검증하기 어려운 구조"를 가리킴.

**llms.txt / robots.txt** — robots.txt는 크롤러의 접근 허용·차단 규칙을 지정하는 파일, llms.txt는 LLM에게 "중요한 콘텐츠가 어디 있는지" 안내하는 비공식 표준 파일. 성격이 다르며, llms.txt는 채택률이 낮고 구글도 지원하지 않는다고 공식 밝힘. (Part 3)

**제로클릭 검색(zero-click search)** — 검색 결과에서 어떤 링크도 클릭하지 않고 검색이 끝나는 현상. 2026년 상반기 기준 조사에 따라 64.82~68.01% 수준으로 보고됨. (Part 2)

---

## 2. 참고문헌 (전체 출처, 신뢰도 계층별 정리)

이 책은 서문에서부터 "카더라와 근거를 구분한다"는 원칙을 강조해왔습니다. 아래 목록도 그 원칙에 따라, 학술 논문 → 기업 공식 발표·가이드라인 → 언론 보도·판결 → 업계 2차 자료(마케팅 블로그·도구사 리포트) 순으로 신뢰도 계층을 구분해 정리했습니다. 각 출처의 상세 인용 맥락은 `research/` 폴더의 파트별 노트 파일에 URL과 함께 기록되어 있습니다.

### 학술 논문 (arXiv)
- Aggarwal, P. 외, "GEO: Generative Engine Optimization," arXiv:2311.09735 (2023.11) — GEO의 원 논문, KDD '24 발표
- Wen, Y. 외, "Position: Generative Engine Optimization Creates Underexamined Risks...," arXiv:2606.12439 (2026.5) — GEO 거버넌스·리스크 논의
- Zhou, H. 외, "IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query GEO," arXiv:2601.13938 (2026.1) — 다중 쿼리 최적화의 상충 문제
- Martinez, O., "Optimizing Visibility in Generative Engines: A Critical Survey of GEO (2023–2026)," arXiv:2607.14035 (2026.7) — GEO 연구 45편의 비판적 서베이
- "GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization," arXiv:2605.29107 — GEO 조작·어뷰징 벤치마크

### 기업 공식 발표·가이드라인 문서
- Google Search Central 공식 블로그·문서(Helpful Content Update, Core Web Vitals, E-E-A-T 가이드라인 개정, AI Features and Your Website, 생성형 AI 성과 리포트 등 다수)
- Google Search Quality Rater Guidelines(공개 PDF)
- OpenAI 공식 문서·발표(ChatGPT Search, developers.openai.com/api/docs/bots)
- Google Cloud Blog(AP2 프로토콜 발표), google-agentic-commerce/AP2 GitHub
- 네이버 공식 보도자료(AI 브리핑, AI탭, 네이버 메이트, 에어서치)
- Cloudflare 공식 블로그(Pay Per Crawl, Pay Per Use)
- llmstxt.org(llms.txt 공식 스펙)

### 언론 보도·법원 판결·소송 관련 자료
- Forbes(2006) — BMW.de 클로킹 사건 최초 보도
- New York Times(2011.2) — JC Penney 링크 스킴 폭로 보도
- CNBC(2023.12) — 뉴욕타임스 대 OpenAI 소송 제소 보도
- Search Engine Land — 구글 알고리즘 업데이트 히스토리 라이브러리, 반독점 소송 항소 보도
- Congress.gov CRS 자료 — 구글 반독점 소송 구제조치 판결 요약
- Wikipedia — Timeline of web search engines, Google Penguin/Hummingbird/Mobilegeddon, The New York Times v. Microsoft and OpenAI (교차 확인용 2차 정리)

### 업계 리서치·2차 자료 (마케팅 블로그, 도구사 자체 발표 — "~로 보고된다" 형태로만 인용)
- SparkToro/Similarweb — 제로클릭 검색 통계
- Ahrefs, Semrush — SEO 도구 요금 및 브랜드 언급-AI 인용 상관관계 연구
- Profound, Otterly, Peec AI — AI 인용 모니터링 도구 요금 및 "인용 도메인 교체율" 자체 조사
- digitalapplied.com, sqmagazine.co.uk 등 — AI 검색 시장 통계 집계
- 어센트코리아 등 국내 GEO 대행사 — 국내 GEO 사례 소개(제3자 미검증)

> 전체 URL 목록은 `research/general_notes.md`, `research/part1_notes.md`부터 `research/part6_notes.md`까지 각 파일에 상세히 기록되어 있습니다. 수치가 빠르게 바뀌는 분야인 만큼, 실무에 활용하실 때는 반드시 원문 링크를 직접 열어 최신 정보를 재확인하시길 권합니다.

---

## 3. 체크리스트 요약본

### 우리 사이트 자가진단 (Part 5 1장 발췌)

| 영역 | 점검 항목 |
|---|---|
| 기술적 기반 | 구글 서치 콘솔·네이버 서치어드바이저에 모두 등록했는가 |
| 기술적 기반 | 색인 생성 오류나 크롤링 차단 이슈가 없는가 |
| 기술적 기반 | Core Web Vitals(LCP·INP·CLS)가 "양호" 구간인가 |
| 기술적 기반 | robots.txt에 Googlebot·Yeti·주요 AI 크롤러 규칙을 의도적으로 설정했는가 |
| 콘텐츠 | 핵심 페이지에 통계·인용구·외부 출처가 포함되어 있는가 |
| 콘텐츠 | E-E-A-T 관점에서 작성자 정보와 근거가 명시되어 있는가 |
| 구조화 데이터 | 주요 페이지 유형에 맞는 스키마 마크업이 적용되어 있는가 |
| 구조화 데이터 | Rich Results Test·Schema Markup Validator를 통과하는가 |
| AI 검색 대응 | ChatGPT·Perplexity·구글 AI Overviews에서 우리 브랜드 언급을 확인해본 적 있는가 |
| AI 검색 대응 | 네이버 AI 브리핑·AI탭에서 우리 업종 인용 출처를 확인해본 적 있는가 |

> "예"가 8개 이상이면 기반이 탄탄한 상태, 4~7개면 기술과 콘텐츠를 함께 보강할 중간 단계, 3개 이하면 아래 로드맵의 "1~3개월" 단계부터 시작하시길 권합니다.

### 단계별 로드맵 (Part 5 2장 발췌)

| 구간 | 핵심 목표 | 주요 실행 항목 |
|---|---|---|
| 1~3개월 | 치명적 걸림돌 제거 | 서치 콘솔·서치어드바이저 등록, 색인·크롤링 오류 수정, Core Web Vitals 개선, robots.txt 재설계 |
| 3~6개월 | 콘텐츠·권위 쌓기 | 통계·인용구·외부 출처 보강, E-E-A-T 신호 강화, 리스크 낮은 백링크 확보, AI 인용 추적 시작 |
| 6개월 이상 | 지속 운영 체제 전환 | 인용 모니터링 정례화, 이중 최적화 점검, 자가진단부터 다시 순환 |

### GEO 실무 체크리스트 (Part 3 7장 발췌)

| 영역 | 점검 항목 |
|---|---|
| 콘텐츠 | 핵심 주장에 통계·수치를 뒷받침하고 있는가 |
| 콘텐츠 | 전문가·당사자의 직접 인용구를 포함하고 있는가 |
| 콘텐츠 | 신뢰할 수 있는 외부 출처를 명시하고 있는가 |
| 콘텐츠 | 키워드를 기계적으로 반복하고 있지 않은가 |
| 엔진 전략 | 우리 콘텐츠 성격에 맞는 엔진(ChatGPT/Perplexity/Gemini/Copilot)을 파악했는가 |
| 엔진 전략 | 각 엔진에서 우리 사이트가 실제로 인용되는지 확인했는가 |
| 크롤러 접근 | robots.txt에서 학습용 봇과 검색용 봇을 구분해 설정했는가 |
| 크롤러 접근 | llms.txt 도입 여부와 형식을 검토했는가(필수는 아님) |
| 리스크 관리 | 콘텐츠가 상업적으로 영향받았다면 이를 투명하게 표시하고 있는가 |
| 리스크 관리 | "GEO 만능론"에 휩쓸려 검증되지 않은 전략에 과잉 투자하고 있지 않은가 |

### 한국형 이중 최적화 체크리스트 (Part 4 4장 발췌)

- 구글 서치 콘솔과 네이버 서치어드바이저에 모두 사이트를 등록했는가
- robots.txt에 Googlebot과 Yeti를 모두 명시했는가
- 우리 업종의 주 고객층이 구글·네이버 중 어느 쪽에 더 가까운지 파악했는가
- 콘텐츠의 핵심 메시지(통계·인용·출처)는 공통으로 유지하되, 구조화 데이터·메타데이터는 두 플랫폼 규격에 맞춰 각각 점검했는가

### 이 책을 덮은 뒤 스스로에게 물어야 할 질문 (Part 6 발췌)

- 어떤 전술을 도입할 때 "왜 이게 통하는가"를 스스로 설명할 수 있는가
- 순위·인용이 떨어졌을 때 "무엇이 바뀌었길래"를 먼저 묻는가
- 우리 콘텐츠가 실제로 신뢰할 근거를 주고 있는지, 신뢰받는 것처럼 보이는 형식만 흉내 내고 있는지 구분할 수 있는가
- 검색의 규칙이 또 바뀌어도 지금 쌓아온 것들이 여전히 의미가 있을지 답할 수 있는가

---

이것으로 이 책의 모든 내용을 마칩니다. 서문에서 약속드린 대로, 이 책은 "카더라"가 아니라 근거로 말하려 노력했습니다. 다만 검색과 AI라는 분야 자체가 워낙 빠르게 바뀌는 만큼, 이 책에 담긴 개별 사실 하나하나보다 그 사실에 도달한 방식 — 원 출처를 확인하고, 공식 입장과 업계 추정을 구분하고, 결과보다 이유를 먼저 묻는 습관 — 이 여러분께 남기를 바랍니다.

> **참고자료**: 이 부록은 `research/general_notes.md`, `research/part1_notes.md`부터 `research/part6_notes.md`까지 전체 리서치 노트, 그리고 `manuscript/part1_seo_basics.md`부터 `manuscript/part6_future_outlook.md`까지 본문 전체를 압축·재정리한 것입니다.
