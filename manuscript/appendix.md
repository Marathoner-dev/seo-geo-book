## 부록

이 부록은 세 부분으로 구성됩니다. 먼저 이 책 전체에서 등장한 전문 용어를 가나다순으로 정리한 용어집, 다음으로 Part 1~6에서 인용한 논문·공식 자료·통계 출처를 모은 참고문헌, 마지막으로 Part 5의 로드맵과 도구를 한 장으로 압축한 체크리스트 요약본입니다. 각 항목은 처음 등장한 Part와 장을 함께 표기했으니, 더 깊은 맥락이 필요하면 해당 본문으로 돌아가 확인하시길 권합니다.

---

### 부록 1. 용어집

| 용어 | 설명 | 최초 등장 |
|---|---|---|
| AI Mode | 구글이 제공하는 대화형 검색 기능. 여러 차례 검색을 대신 수행하고 종합된 답을 제공 | Part 2 5장 |
| AI Overviews | 구글 검색 결과 상단에 AI가 생성한 요약 답변을 보여주는 기능. 2024년 정식 출시 | Part 2 5장 |
| AI 브리핑 | 네이버가 하이퍼클로바X 기반으로 2025년 3월 도입한 검색 요약 답변 기능 | Part 4 2장 |
| C-Rank / D.I.A | 네이버의 콘텐츠 신뢰도·품질 평가 알고리즘 체계 | Part 4 2장 |
| Core Web Vitals | 구글이 정의한 페이지 사용자 경험 측정 지표군(LCP·INP·CLS) | Part 2 3장 |
| E-E-A-T | 경험(Experience)·전문성(Expertise)·권위성(Authoritativeness)·신뢰성(Trustworthiness). 구글 품질평가자 가이드라인의 콘텐츠 평가 기준 | Part 2 2장 |
| GEO(생성형 엔진 최적화) | Generative Engine Optimization. AI가 생성하는 답변에 콘텐츠가 근거로 인용되도록 최적화하는 활동. 2023년 프린스턴대 연구팀이 학술적으로 명명 | Part 1 6장, Part 3 1장 |
| GEO-BENCH | GEO 원 논문이 구축한 9개 도메인·1만 개 쿼리 규모의 벤치마크 | Part 3 1장 |
| INP(Interaction to Next Paint) | 사용자 상호작용에서 다음 화면 반응까지 걸리는 시간을 측정하는 Core Web Vitals 지표 | Part 2 3장 |
| LCP(Largest Contentful Paint) | 페이지에서 가장 큰 콘텐츠 요소가 렌더링되기까지 걸리는 시간 | Part 2 3장 |
| CLS(Cumulative Layout Shift) | 페이지 로딩 중 레이아웃이 예기치 않게 이동하는 정도를 측정하는 지표 | Part 2 3장 |
| RAG(검색 증강 생성) | Retrieval-Augmented Generation. LLM이 답변 생성 전 외부 문서를 검색해 근거로 활용하는 방식 | Part 3 2장 |
| robots.txt | 사이트가 크롤러의 접근 허용 범위를 지정하는 표준 파일 | Part 3 5장 |
| llms.txt | 사이트 루트에 두어 LLM에게 핵심 콘텐츠 위치를 안내하는 비공식 마크다운 표준(2024년 제안) | Part 3 5장 |
| PageRank | 백링크의 양과 질을 기반으로 페이지 중요도를 계산하는 구글의 초기 핵심 알고리즘 | Part 1 3장 |
| 스키마 마크업(구조화 데이터) | schema.org 어휘를 이용해 페이지 콘텐츠의 의미를 기계가 이해할 수 있게 표시하는 코드 | Part 2 4장 |
| 에이전틱 커머스 | AI 에이전트가 상품 탐색부터 결제까지 사람을 대신해 수행하는 거래 방식 | Part 6 1장 |
| 온페이지 SEO | 웹페이지 자체(콘텐츠, 태그, 구조)를 최적화하는 SEO 영역 | Part 1 4장 |
| 오프페이지 SEO | 백링크, 브랜드 언급 등 페이지 외부 신호를 다루는 SEO 영역 | Part 1 4장 |
| 기술적 SEO | 크롤링·색인·사이트 속도 등 검색엔진이 사이트를 처리하는 기술적 조건을 다루는 영역 | Part 1 4장 |
| 인용 회수율(Citation Recall) / 인용 정확도(Citation Precision) | GEO 원 논문이 제안한 AI 답변 내 인용 성과 측정 지표 | Part 3 1장 |
| 제로클릭(Zero-click) 검색 | 이용자가 검색 결과나 AI 요약만 보고 원본 페이지를 클릭하지 않는 현상 | Part 2 6장 |
| 클로킹(Cloaking) | 검색엔진과 실제 이용자에게 서로 다른 콘텐츠를 보여주는 스팸 기법 | Part 1 2장 |
| 하이퍼클로바X | 네이버가 개발한 자체 대규모 언어모델. AI 브리핑·AI탭의 기반 모델 | Part 4 2장 |
| 헬프풀 콘텐츠 업데이트(Helpful Content Update) | 2022년 구글이 도입한, 이용자 우선 콘텐츠를 평가하는 알고리즘 업데이트 | Part 2 1장 |

> 이 용어집은 본문에 처음 등장한 순서를 기준으로 선별한 핵심 용어만 담았습니다. 더 세부적인 기술 용어는 각 Part의 본문과 인용된 공식 문서를 참고하시길 권합니다.

---

### 부록 2. 참고문헌 및 출처

#### 학술 논문

- Aggarwal, P., Murahari, V., Rajpurohit, T., Kalyan, A., Narasimhan, K., Deshpande, A. "GEO: Generative Engine Optimization." arXiv:2311.09735 (2023.11.16 공개, KDD '24 발표). [arxiv.org/abs/2311.09735](https://arxiv.org/abs/2311.09735)
- "Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots." arXiv:2606.12439 (2026). [arxiv.org/abs/2606.12439](https://arxiv.org/abs/2606.12439)
- "IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query GEO." arXiv:2601.13938.
- "GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization." arXiv:2605.29107.

#### 공식 기관·기업 자료

- Google Search Central 공식 블로그 및 문서 (developers.google.com/search) — 알고리즘 업데이트 공지, 구조화 데이터 가이드라인, 생성형 AI 성과 리포트 안내
- Gartner 보도자료, "Gartner Predicts Search Engine Volume Will Drop 25 Percent by 2026" (2024.2.19)
- Cloudflare 공식 발표, Pay Per Crawl / Pay Per Use 정책
- 네이버 서치어드바이저 공식 안내, AI타임스 등 국내 매체의 네이버 AI 브리핑·AI탭·하이퍼클로바X 보도

#### 업계 통계·2차 자료 (인용 시 "~로 보고된다" 형태로 서술한 자료)

- digitalapplied.com, thestacc.com, sqmagazine.co.uk, sedestral.com — AI 검색 시장 점유율 통계
- SE Ranking — llms.txt 채택률 조사
- Ahrefs, Semrush, Screaming Frog, Otterly, Peec AI, Profound, Rankscale 등 도구사 공식 블로그 — 요금·기능 정보 및 자체 사례 연구
- Adobe 2026 Q2 AI 트래픽 리포트 — 에이전틱 커머스 트래픽 통계

> 모든 통계는 각 Part 본문과 `research/` 폴더의 파트별 리서치 노트에 원문 URL과 함께 정리되어 있습니다. 특히 변동성이 큰 시장 점유율·요금·MAU 수치는 출간 시점과 독자가 실제로 읽는 시점 사이에 달라질 수 있으므로, 중요한 의사결정 전에는 반드시 공식 출처에서 최신 수치를 재확인하시길 권합니다.

---

### 부록 3. 체크리스트 요약본 (Part 5 도구 한 장 요약)

#### 자가진단 체크리스트 (Part 5 1장)

- [ ] 구글 서치 콘솔과 네이버 서치어드바이저에 모두 등록했는가
- [ ] 색인 생성 오류나 크롤링 차단 이슈가 없는가
- [ ] Core Web Vitals(LCP·INP·CLS)가 "양호" 구간인가
- [ ] robots.txt에 주요 AI 크롤러 규칙을 의도적으로 설정했는가
- [ ] 핵심 페이지에 통계·인용구·외부 출처가 포함되어 있는가
- [ ] E-E-A-T 관점의 작성자 정보와 근거가 명시되어 있는가
- [ ] 주요 페이지 유형에 맞는 스키마 마크업이 적용되어 있는가
- [ ] Rich Results Test와 Schema Markup Validator를 통과하는가
- [ ] ChatGPT·Perplexity·구글 AI Overviews에서 우리 브랜드 언급 여부를 확인해봤는가
- [ ] 네이버 AI 브리핑·AI탭에서 우리 업종 관련 인용 출처를 확인해봤는가

#### 단계별 로드맵 요약 (Part 5 2장)

| 구간 | 핵심 목표 | 주요 실행 항목 |
|---|---|---|
| 1~3개월 | 치명적 걸림돌 제거 | 서치 콘솔·서치어드바이저 등록, 색인·크롤링 오류 수정, Core Web Vitals 개선, robots.txt 재설계 |
| 3~6개월 | 콘텐츠·권위 쌓기 | 통계·인용구·외부 출처 보강, E-E-A-T 신호 강화, 리스크 낮은 백링크 확보, AI 인용 추적 시작 |
| 6개월 이상 | 지속 운영 체제 전환 | 인용 모니터링 정례화, 이중 최적화 점검, 자가진단부터 다시 순환 |

#### 도구 빠른 참조 (Part 5 3장)

| 목적 | 무료 도구 | 유료 도구(참고) |
|---|---|---|
| 기술적 SEO 진단 | 구글 서치 콘솔, PageSpeed Insights, 네이버 서치어드바이저, Screaming Frog(500 URL) | Screaming Frog 유료판 |
| 구조화 데이터 검증 | Rich Results Test, Schema Markup Validator | — |
| 키워드·백링크 분석 | Ahrefs Webmaster Tools(소유 인증 시 일부 무료) | Ahrefs, Semrush |
| AI 인용(GEO) 모니터링 | 엔진별 수동 확인(스프레드시트 기록) | Otterly, Peec AI, Rankscale, Profound |
| llms.txt 생성·검증 | Context.dev, Firecrawl, Mintlify 등 | — |

#### 자주 하는 실수 자가 점검 (Part 5 5장)

- [ ] "AI 검색이 뜨니 SEO 예산을 줄이자"는 결정을 내리고 있지 않은가
- [ ] 키워드를 기계적으로 반복하거나, 반대로 아예 신경 쓰지 않고 있지 않은가
- [ ] 몇 주 안에 순위·인용 변화를 기대하며 조급해하고 있지 않은가
- [ ] 마지막 SEO·GEO 점검이 3개월을 넘기지 않았는가
- [ ] 브랜드 권위를 한두 채널에만 의존해 쌓으려 하고 있지 않은가
- [ ] 도구 도입 자체를 목표로 삼고 있지 않은가

> 이 체크리스트 요약본은 실무에서 바로 펼쳐볼 수 있도록 Part 5의 표와 체크리스트를 그대로 압축한 것입니다. 각 항목의 배경과 근거는 `manuscript/part5_practical_guide.md`와 해당 리서치 노트를 참고하시길 권합니다.

> **참고자료**: 이 부록은 새로운 리서치가 아니라 `research/general_notes.md`, `research/part1_notes.md`~`research/part6_notes.md`에 정리된 내용을 요약·재구성한 것입니다. 각 항목의 원 출처는 해당 파트의 리서치 노트에서 확인할 수 있습니다.
