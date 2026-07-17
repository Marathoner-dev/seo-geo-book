## 부록

이 부록은 본문에서 다룬 핵심 용어와 출처를 한곳에 모아, 필요할 때 사전처럼 찾아볼 수 있도록 정리한 것입니다. 용어집은 본문에서 별도 설명 없이 재등장하는 약어나 개념을 빠르게 확인하는 용도로, 참고문헌은 특정 통계나 주장의 원 출처를 직접 확인하고 싶을 때 쓰시면 됩니다. 마지막 체크리스트 요약본은 Part 5에서 다룬 자가진단·로드맵·도구 선택 기준을 한 장으로 압축한 것으로, 복사해서 실무에 바로 붙여 쓰실 수 있게 구성했습니다.

---

## 1. 용어집

### 한글 가나다순

| 용어 | 설명 | 관련 Part |
|---|---|---|
| 구조화 데이터(Structured Data) | 검색엔진과 AI 엔진이 페이지의 내용(상품·리뷰·FAQ 등)을 기계적으로 이해할 수 있도록 Schema.org 어휘 등으로 표시하는 마크업 | Part 2·3·5 |
| 그라운딩(Grounding) | LLM이 답을 생성할 때 학습된 지식만이 아니라 실시간 검색 결과 등 외부 근거를 함께 참조하도록 하는 기법 | Part 3 |
| 기술적 SEO(Technical SEO) | 검색엔진이 사이트를 잘 찾고 잘 읽을 수 있게 만드는 인프라 작업(크롤링·인덱싱·속도·모바일 대응 등) | Part 1·2 |
| 네이버 메이트 | 네이버가 창작자의 AI 브리핑 인용 실적에 따라 활동비를 지원하는 펠로우십 프로그램 | Part 4 |
| 링크팜/링크 스킴(Link Farm/Link Scheme) | 검색 순위를 인위적으로 높이기 위해 대량으로 링크를 사고팔거나 상호 교환하는 조작 행위 | Part 1·5 |
| 백링크(Backlink) | 다른 사이트가 우리 사이트로 연결해둔 링크. 오프페이지 SEO의 핵심 신호 | Part 1·5 |
| 오프페이지 SEO(Off-page SEO) | 백링크, 브랜드 언급 등 사이트 "밖에서" 신뢰도를 쌓는 활동 | Part 1 |
| 온페이지 SEO(On-page SEO) | 제목 태그, 메타 설명, 콘텐츠 품질 등 페이지 "안에서" 하는 최적화 | Part 1 |
| 임베딩(Embedding) | 텍스트의 의미를 컴퓨터가 계산할 수 있는 벡터(숫자 배열)로 변환한 것. LLM과 검색 시스템이 "의미가 비슷한 글"을 찾는 데 사용 | Part 3 |
| 제로클릭(Zero-click) 검색 | 검색 결과나 AI 요약에서 답을 바로 확인하고 원본 페이지를 클릭하지 않는 검색 형태 | Part 2·6 |
| 청킹(Chunking) | 콘텐츠를 AI가 읽기 좋은 단위로 잘게 나누는 기법. 구글은 2026년 5월 가이드에서 필수는 아니라고 밝힘 | Part 6 |
| 카더라(2차 정보) | 원 출처를 명확히 확인하지 않은 채 업계에 떠도는 주장. 이 책이 "근거"와 구분해 다루는 대상 | 서문 전체 |
| 크롤링(Crawling)/인덱싱(Indexing) | 검색엔진 봇이 웹페이지를 방문해(크롤링) 내용을 읽고 데이터베이스에 등록하는(인덱싱) 과정 | Part 1 |
| 클로킹(Cloaking) | 검색엔진에는 특정 콘텐츠를 보여주고 실제 이용자에게는 다른 콘텐츠를 보여주는 조작 기법 | Part 1 |
| 키워드 스터핑(Keyword Stuffing) | 검색 순위를 높이기 위해 특정 키워드를 부자연스럽게 반복 삽입하는 초기 SEO 조작 기법 | Part 1 |
| 하이퍼클로바X(HyperCLOVA X) | 네이버가 자체 개발한 생성형 AI 모델. AI 브리핑·AI탭의 기반 | Part 4 |
| 에이전틱 브라우징(Agentic Browsing) | AI 에이전트가 브라우저 안에서 검색·비교·거래 등 다단계 작업을 자율적으로 수행하는 방식 | Part 6 |

### 영문 약어 A-Z

| 약어 | 원어 | 설명 | 관련 Part |
|---|---|---|---|
| AEO | Answer Engine Optimization | AI 답변 엔진에 노출·인용되도록 최적화하는 활동. 구글은 "GEO와 마찬가지로 기초 SEO의 연장"이라 설명(2026.5) | Part 6 |
| CLS | Cumulative Layout Shift | Core Web Vitals 중 페이지 로딩 중 레이아웃이 갑자기 움직이는 정도를 측정하는 지표 | Part 2·5 |
| CTR | Click-Through Rate | 검색 결과나 광고가 노출된 횟수 대비 실제로 클릭된 비율 | Part 2·5 |
| E-E-A-T | Experience, Expertise, Authoritativeness, Trustworthiness | 구글 품질평가자 가이드라인의 콘텐츠 신뢰도 평가 기준(경험·전문성·권위성·신뢰성) | Part 2·5 |
| GEO | Generative Engine Optimization | 생성형 엔진 최적화. AI 답변 엔진이 답을 만들 때 내 콘텐츠가 근거로 인용되도록 최적화하는 활동. 2023년 Aggarwal 외 논문이 학술적으로 명명 | Part 1·3·5·6 |
| INP | Interaction to Next Paint | Core Web Vitals 중 이용자 상호작용에 대한 응답 속도를 측정하는 지표(2024년 FID를 대체) | Part 2·5 |
| LCP | Largest Contentful Paint | Core Web Vitals 중 페이지에서 가장 큰 콘텐츠 요소가 로딩되는 시점을 측정하는 지표 | Part 2·5 |
| LLM | Large Language Model | 대규모 텍스트 데이터를 학습해 자연어를 이해·생성하는 인공지능 모델(ChatGPT, Gemini, Claude 등의 기반) | Part 3 |
| RAG | Retrieval-Augmented Generation | 검색으로 찾은 외부 문서를 근거 삼아 LLM이 답을 생성하는 방식. AI 검색엔진의 핵심 작동 원리 | Part 3 |
| SEO | Search Engine Optimization | 검색엔진 결과에서 더 잘 노출되도록 웹사이트를 최적화하는 활동 | Part 1 전체 |
| YMYL | Your Money or Your Life | 금융·의료·법률 등 이용자의 삶에 큰 영향을 줄 수 있는 주제의 콘텐츠. 구글이 E-E-A-T를 특히 엄격히 적용하는 영역 | Part 2 |

> 이 용어집은 본문에서 실제로 반복 사용된 핵심 용어만 추렸습니다. 각 용어가 처음 등장할 때의 상세한 정의와 맥락은 해당 Part 본문을 참고하시길 권합니다.

---

## 2. 참고문헌 및 출처 정리

아래 목록은 이 책 전체에서 인용한 출처 중 특히 중요한 것들을 Part별·유형별로 정리한 것입니다. 전체 상세 출처는 각 Part의 `research/partN_notes.md` 파일에 더 촘촘히 정리되어 있습니다.

### 학술 논문

- Aggarwal, P. et al., "GEO: Generative Engine Optimization," arXiv:2311.09735 (2023.11), KDD '24 게재. [arxiv.org/abs/2311.09735](https://arxiv.org/abs/2311.09735)
- Wen, Y. et al., "Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots," arXiv:2606.12439 (2026.5). [arxiv.org/abs/2606.12439](https://arxiv.org/abs/2606.12439)
- "Optimizing Visibility in Generative Engines: A Critical Survey of Generative Engine Optimization (2023–2026)," arXiv:2607.14035 (2026.7). [arxiv.org/html/2607.14035v1](https://arxiv.org/html/2607.14035v1)
- "GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization," arXiv:2605.29107. [arxiv.org/pdf/2605.29107](https://arxiv.org/pdf/2605.29107)
- Zhou, H. et al., "IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query Generative Engine Optimization," arXiv:2601.13938 (2026.1) — Part 3에서 다룬 콘텐츠 최적화 전략을 다중 질의 상황으로 확장한 후속 연구. [arxiv.org/abs/2601.13938](https://arxiv.org/abs/2601.13938)

### 구글 공식 문서·발표

- Google Search Central, "A new resource for optimizing for generative AI" (2026.5). [developers.google.com/search/blog/2026/05](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing)
- Google Search Central, "Google Raters Guidelines: E-E-A-T" (2022.12). [developers.google.com/search/blog/2022/12](https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t)
- Google Search Central, "Helpful Content Update" 공식 안내(2022.8). [developers.google.com/search/blog/2022/08](https://developers.google.com/search/blog/2022/08/helpful-content-update)
- Google web.dev, "Defining Core Web Vitals thresholds." [web.dev/articles/defining-core-web-vitals-thresholds](https://web.dev/articles/defining-core-web-vitals-thresholds)
- Google Search Central, "생성형 AI 성과 리포트" 안내(2026.6.3). [developers.google.com/search/blog/2026/06](https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports)
- Google 한국 블로그, "AI 개요"·"AI 모드" 한국어 출시 공지(2024.12, 2025.9). [blog.google/intl/ko-kr](https://blog.google/intl/ko-kr/products/explore-get-answers/aio_kr/)

### 네이버·국내 공식 자료

- 네이버 서치어드바이저 공식 안내. [searchadvisor.naver.com](https://searchadvisor.naver.com/)
- AI타임스, 하이퍼클로바X·AI 브리핑 관련 보도. [aitimes.com](https://www.aitimes.com/news/articleView.html?idxno=211020)
- ZDNet Korea, 클로바X 서비스 종료 관련 보도(2026.2.25). [zdnet.co.kr](https://zdnet.co.kr/view/?no=20260225180559)
- Korea Times, 네이버 국내 검색 점유율 보도(2026.1.4). [koreatimes.co.kr](https://www.koreatimes.co.kr/business/companies/20260104/naver-tops-60-in-koreas-search-market-data)

### 주요 통계·업계 리포트 (2차 자료 — 시점·발행 주체 확인 필수)

- SparkToro(Rand Fishkin), "In 2026, Less than One Third of Google Searches Still Send a Click" (2026.6.8). [sparktoro.com](https://sparktoro.com/blog/in-2026-less-than-one-third-of-google-searches-still-send-a-click/)
- Gartner, "Search Engine Volume Will Drop 25% by 2026" 보도자료(2024.2.19)와 2026년 중반 시점의 재검증 자료. [gartner.com](https://www.gartner.com/en/newsroom/press-releases/2024-02-19-gartner-predicts-search-engine-volume-will-drop-25-percent-by-2026-due-to-ai-chatbots-and-other-virtual-agents)
- StatCounter, Search Engine Market Share(전 세계·대한민국). [gs.statcounter.com](https://gs.statcounter.com/search-engine-market-share/all/south-korea)
- SE Ranking, llms.txt 채택률 조사(30만 도메인 기준). — 상세 출처는 `research/general_notes.md` 참고
- Ahrefs, Semrush 등 SEO 도구사의 자체 통계 및 사례 발표 — 각 Part 본문에서 "도구사 자체 발표"임을 명시하고 인용

### 주요 언론·사례 보도

- Forbes(2006.2.6), The Register(2006.2.6) — BMW.de 클로킹 사건. [forbes.com](https://www.forbes.com/2006/02/06/bmw-google-panke-cx_po_0106autofacescan02.html)
- Search Engine Land, Fortune(2011.2) — JC Penney 링크 스킴 사건. [searchengineland.com](https://searchengineland.com/new-york-times-exposes-j-c-penney-link-scheme-that-causes-plummeting-rankings-in-google-64529)
- Digiday, "How publishers are modeling... a future with significantly less Google search traffic." [digiday.com](https://digiday.com/media/how-publishers-are-modeling-and-mitigating-a-future-with-significantly-less-google-search-traffic/)
- Wikipedia, "Timeline of web search engines" — 검색엔진 초기 역사 교차 확인용. [en.wikipedia.org](https://en.wikipedia.org/wiki/Timeline_of_web_search_engines)

> **일러두기**: 이 책에 인용된 URL은 2026년 상반기~7월 기준으로 확인된 것입니다. 웹 문서 특성상 이후 페이지가 이동하거나 삭제될 수 있습니다. 특히 업계 블로그·마케팅 회사가 발행한 통계 자료는 시간이 지나면 수치가 갱신되는 경우가 많으므로, 중요한 의사결정에 활용하실 때는 반드시 발행 시점을 확인하고 가능하면 최신 자료를 직접 찾아보시길 권합니다. Part별 전체 출처 목록은 `research/` 폴더의 각 노트 파일에 더 상세히 정리되어 있습니다.

---

## 3. 체크리스트 요약본 (1페이지 압축판)

Part 5에서 다룬 자가진단·로드맵·도구를 실무에서 바로 쓸 수 있도록 한 장으로 압축했습니다.

### ① 자가진단 — 10개 항목 중 "예"는 몇 개인가

| 영역 | 점검 항목 | 예/아니오 |
|---|---|---|
| 기술적 기반 | 구글 서치 콘솔·네이버 서치어드바이저 모두 등록했는가 | |
| 기술적 기반 | 색인 생성 오류·크롤링 차단 이슈가 없는가 | |
| 기술적 기반 | Core Web Vitals(LCP·INP·CLS)가 "양호" 구간인가 | |
| 기술적 기반 | robots.txt에 주요 AI 크롤러 규칙을 의도적으로 설정했는가 | |
| 콘텐츠 | 핵심 페이지에 통계·인용구·외부 출처가 포함돼 있는가 | |
| 콘텐츠 | E-E-A-T 관점에서 작성자 정보·근거가 명시돼 있는가 | |
| 구조화 데이터 | 주요 페이지 유형에 맞는 스키마 마크업이 적용돼 있는가 | |
| 구조화 데이터 | Rich Results Test·Schema Markup Validator를 통과하는가 | |
| AI 검색 대응 | ChatGPT·Perplexity·구글 AI Overviews에서 우리 브랜드 언급을 확인해봤는가 | |
| AI 검색 대응 | 네이버 AI 브리핑·AI탭에서 우리 업종 관련 인용 출처를 확인해봤는가 | |

**판정**: "예" 8개 이상 → 로드맵의 "3~6개월" 단계부터 집중 / 4~7개 → 기술적 기반과 콘텐츠를 함께 보강 / 3개 이하 → "1~3개월" 단계(기초 진단·크롤링 문제 해결)부터 시작.

### ② 단계별 로드맵 한눈에 보기

| 구간 | 핵심 목표 | 주요 실행 항목 |
|---|---|---|
| 1~3개월 | 치명적 걸림돌 제거 | 서치 콘솔·서치어드바이저 등록, 색인·크롤링 오류 수정, Core Web Vitals 개선, robots.txt 재설계 |
| 3~6개월 | 콘텐츠·권위 쌓기 | 통계·인용구·외부 출처 보강, E-E-A-T 신호 강화, 리스크 낮은 백링크(깨진 링크·미링크 언급 회수) 확보, AI 인용 추적 시작 |
| 6개월 이상 | 지속 운영 체제 전환 | 인용 모니터링 정례화, 구글 SEO·네이버 GEO 이중 최적화 점검, 자가진단부터 다시 순환 |

### ③ 도구 선택 기준 요약

- **예산이 없다면**: 구글 서치 콘솔, PageSpeed Insights, Rich Results Test, Schema Markup Validator, Screaming Frog(무료 버전), 네이버 서치어드바이저 — 이 6가지만으로 기술적 SEO 진단의 상당 부분을 커버할 수 있습니다.
- **AI 인용 확인은 도구 없이도 시작 가능**: ChatGPT·Perplexity·구글 AI Overviews·네이버 AI 브리핑에 핵심 질문을 주기적으로(주 1회 권장) 직접 입력해 어떤 출처가 인용되는지 스프레드시트에 기록하는 것만으로 최소한의 추적이 가능합니다.
- **유료 도구 도입 전 확인할 것**: 무료 체험판으로 우리 사이트에 실제로 필요한 기능인지 먼저 검증했는가, 요금은 도입 직전 공식 홈페이지에서 재확인했는가.
- **AI 인용 모니터링 도구 카테고리**(2026년 기준 보고, 요금 변동 잦음): Otterly(소규모 진입형) / Peec AI(중견기업형) / Rankscale·Rankshift(예산 절약형) / Profound(엔터프라이즈형). 상세 요금은 `research/part5_notes.md` 참고.

### ④ 반복되는 6가지 오해 — 실행 전 마지막 점검

1. "AI 검색이 뜨니 SEO는 안 해도 된다" → GEO는 SEO 위에 얹히는 것이지 대체가 아님
2. "키워드는 이제 의미 없다" → 기계적 반복은 무효화됐지만 엔티티·의도 중심 키워드는 여전히 신호
3. "SEO·GEO는 즉각 효과가 난다" → 몇 주가 아니라 몇 달 단위로 봐야 함
4. "한 번 최적화해두면 끝난다" → AI 인용 도메인은 한 달 사이에도 상당 부분 바뀔 수 있음
5. "권위는 콘텐츠 하나로 완성된다" → 여러 채널에 걸쳐 반복적으로 쌓이는 패턴에 가까움
6. "비싼 도구를 쓰면 저절로 오른다" → 도구는 측정·진단 도구일 뿐, 실행은 결국 사람의 몫

---

> **참고자료**: `research/part6_notes.md`, `research/general_notes.md`, `research/part1_notes.md`~`research/part5_notes.md`(이 책 전체에서 인용한 모든 출처의 상세 목록과 확인 시점) 참고. 이 부록은 Part 1~6 본문 내용을 재구성한 것으로 별도의 신규 리서치를 수행하지 않았습니다.
</content>
