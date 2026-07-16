# Part 3 리서치 노트 — GEO(생성형 엔진 최적화) 심층 분석

> Part 2가 "구글이 지금까지 무엇을 바꿔왔는가"를 다뤘다면 Part 3은 이 책의 제목이기도 한 핵심 개념, GEO를 정면으로 다룬다. 이 파트의 리서치는 두 갈래로 진행했다. 하나는 GEO 원 논문(arXiv:2311.09735)과 후속 학술 연구를 더 깊이 파고드는 것, 다른 하나는 LLM/RAG의 작동 원리와 엔진별 실무 차이, AI 크롤러 관리를 다루는 것이다.

## 0. 이번 파트 리서치의 특이사항 (반드시 먼저 읽을 것)

이번 리서치 과정에서 조사 환경의 네트워크 정책상 `arxiv.org`, `semanticscholar.org`, `openreview.net`, `google.com` 등 일부 사이트에 대한 **직접 접속(WebFetch)이 차단**되는 문제가 있었다. 이 때문에 GEO 원 논문과 거버넌스 논문(arXiv:2606.12439)의 세부 내용 중 상당 부분은 논문 원문을 직접 읽지 못하고, 검색 엔진에 노출된 여러 2차 자료(GitHub 저장소, 블로그 분석, 논문 인용 사이트)를 교차 확인하는 방식으로 재구성했다. 아래 노트에서:
- **원문 직접 확인 필요(⚠️ 원문 미확인)**로 표시된 항목은 집필 전 반드시 저자가 arXiv 원문 PDF를 직접 열어 재확인해야 한다.
- 특히 **Citation Recall/Precision 수치(51.5%/74.5%)는 GEO 원 논문이 아니라 다른 논문(arXiv:2304.09848, Liu et al. "Evaluating Verifiability in Generative Search Engines")의 수치일 가능성이 높다** — 절대 원 논문 수치로 단정해서 인용하지 말 것.
- 이런 조사 환경의 한계는 최종 원고에는 드러내지 않되, 원고에 넣을 구체적 수치·인용은 이 노트의 신뢰도 표시를 참고해 신중하게 선별한다.

---

## 1. GEO 원 논문 심층 해설 (arXiv:2311.09735)

### 서지 정보
- 제목: "GEO: Generative Engine Optimization"
- 저자: Pranjal Aggarwal, Vishvak Murahari, Tanmay Rajpurohit, Ashwin Kalyan, Karthik Narasimhan, Ameet Deshpande
- 소속: Princeton University, Allen Institute for AI(AI2), Georgia Tech, IIT Delhi
- 발표: KDD 2024 (ACM SIGKDD, 제30회)
- 최초 arXiv 게재: 2023.11.16 (⚠️ 정확한 개정판 날짜는 원문 확인 필요)
- 코드 저장소: `github.com/GEO-optim/GEO` (접속 확인됨) — README에 "약 40%의 가시성 향상"을 목표로 한 최적화 기법 연구라고 소개
- 데이터셋: HuggingFace `GEO-Optim/geo-bench`
- 후속 연구 큐레이션 목록: `github.com/DavidHuji/Awesome-GEO`

### 연구 방법론 (⚠️ 원문 미확인, 2차 자료 교차 확인)
- "생성형 엔진"을 시뮬레이션하기 위해 **GPT-3.5-turbo**로 답변을 생성 — 쿼리당 **temperature 0.7로 5회 응답을 샘플링**
- Impression Score 산정에도 GPT-3.5 기반 평가(judge) 요소가 사용된 것으로 보임 — 즉 답변 생성과 평가에 유사한 모델을 함께 쓴 셈인데, 이는 평가의 자기참조적(self-referential) 한계로 볼 수 있어 책에서 균형 있게 언급할 가치가 있음
- GEO-BENCH는 실제 사용자 쿼리 데이터셋 **MS MARCO, ORCAS-1, Natural Questions**(익명화된 실제 Bing/Google 검색어)와, 여러 공개 데이터셋을 재가공해 구성: **AllSouls**(옥스퍼드 올소울즈 칼리지의 에세이 문제 — 여러 출처를 종합해야 답할 수 있는 추론형 질문), **LIMA** 추론 데이터셋, 토론형 질문("Davinci-Debate"), **Perplexity.ai의 인기 검색어**, **레딧(Reddit)** 질문, **GPT-4가 생성한 질문**
- **총 9개 소스 데이터셋에서 뽑은 10,000개 쿼리**, 정보성/거래성/탐색성 쿼리 유형을 아우르며 법률·정부, 사람과 사회, 역사, 비즈니스, 건강 등 **약 25개 주제 카테고리**를 포괄한다고 보고됨
  - ⚠️ **용어 주의**: 기존 general_notes.md에 "9개 도메인"이라고 적어둔 것은 정확히는 "9개 소스 데이터셋"을 가리키는 것으로 보이며, 실제 주제 카테고리 수는 이보다 많은 약 25개로 추정됨. 집필 시 "9개 도메인"이라는 표현 대신 "9개 소스 데이터셋을 조합해 약 25개 주제 카테고리를 포괄"이라는 식으로 더 정확하게 서술 필요

### 논문이 실제로 테스트한 콘텐츠 전략 전체 목록

| 전략 | 보고된 효과 | 신뢰도 |
|---|---|---|
| 출처 인용(Citing Sources) | **+115%**(순위가 낮았던 콘텐츠 기준) | 높음 — 기존 노트와 일치, 여러 자료에서 교차 확인 |
| 통계 추가(Statistics Addition) | **+41%** | 높음 — 교차 확인됨 |
| 인용구 추가(Quotation Addition) | **+28~40%** | 높음 — 교차 확인됨(자료마다 28~40% 사이로 약간 편차) |
| 유창성 개선(Fluency Optimization) | 대략 +15~30%(추정) | 중간 — 명확한 단일 수치를 찾지 못함, 근사치로 취급 |
| 이해하기 쉬운 언어 사용 | 긍정적 효과(모델이 정보를 요약·귀속하기 쉬워짐) | 중하 — 깔끔한 %를 찾지 못함 |
| 전문 용어 추가 | 테스트된 전략 중 하나로 언급되나 개별 수치 불명 | 낮음 — 원문 확인 필요 |
| 어휘 다양성(Unique Words) | "거의 무의미한 수준"의 효과 | 중간 — 단일 출처 주장 |
| 권위적 어조(Authoritative Tone) | **유의미한 개선 없음** — 생성형 엔진이 설득적 어조 변화에는 이미 어느 정도 강건하다는 해석 | 중간 |
| **키워드 스터핑** | 측정 가능한 효과가 거의 없거나 미미 — 전통 SEO 기법 중 GEO로 "이전되지 않는" 대표 사례로 반복 인용됨 | 중상 — 방향성은 여러 자료에서 일치, 정확히 "역효과"인지 "무효과"인지는 자료마다 프레이밍이 다름 |

### 지표 정의 (⚠️ 원문 미확인 — 특히 Citation Recall/Precision 수치 주의)
- **Impression Score**: 단어 수(word count)와 인용 위치(citation position)를 결합한 지표로, 소스 콘텐츠가 생성된 답변에 얼마나 많이, 얼마나 앞쪽/눈에 띄는 위치에 반영되는지를 "위치 가중 단어 수(Position-Adjusted Word Count)"로 측정한다고 알려짐. GPT-3.5 기반 정성 평가를 더한 "주관적 임프레션 점수(Subjective Impression Score)" 변형도 있는 것으로 보임
- **Citation Recall / Citation Precision**: ⚠️ 리서치 중 "51.5%가 인용으로 완전히 뒷받침됨(recall)... 74.5%의 인용이 해당 서술을 완전히 뒷받침함(precision)"이라는 구체적 수치가 반복 검색됐으나, 이 수치는 GEO 논문이 아니라 **별개의 논문 Liu et al., "Evaluating Verifiability in Generative Search Engines"(arXiv:2304.09848, 2023)**의 수치일 가능성이 높다. 이 논문은 Bing Chat·Perplexity 등 생성형 검색엔진의 문장 단위 인용 뒷받침 정도를 다룬 관련 연구이지만 GEO 논문과는 별개다. **이 두 수치를 GEO 원 논문 것으로 잘못 인용하지 않도록 각별히 주의**하고, 집필 전 원문을 직접 대조할 것

### 유창성·관련성 보존 여부
- 여러 2차 자료가 "GEO 최적화를 적용해도 콘텐츠의 유창성이나 관련성이 떨어지지 않았다"는 검증(LLM 또는 사람 평가로 추정)이 논문에 포함되어 있다고 언급 — 즉 통계·인용구를 추가해 가시성을 높이는 것이 가독성을 희생시키는 방식이 아니었다는 것. 다만 정확한 평가 방법(사람 평가단 규모, 평가 프롬프트 등)은 확인하지 못함 — ⚠️ 원문 확인 필요

### 도메인별 효과 차이
- **통계 추가**는 법률·정부(Law & Government) 도메인과 의견형(Opinion) 질문에서 특히 효과적
- **인용구 추가**는 사람과 사회(People & Society), 설명형(Explanation), 역사(History) 도메인에서 가장 효과적

### 후속 연구 (제목·arXiv 번호만 확인, 심층 리뷰는 하지 않음)
- **IF-GEO**(arXiv:2601.13938, 이미 general_notes.md에 있음) — 저자 Heyang Zhou 외, 2026.1.20 제출. 하나의 페이지가 서로 다른 여러 쿼리에 응답해야 할 때 상충하는 최적화 지시를 조정하는 "발산 후 수렴(diverge-then-converge)" 프레임워크 제안
- **arXiv:2604.25707** "From Citation Selection to Citation Absorption: A Measurement Framework for GEO Across AI Search Platforms" — "어떤 소스가 인용되는가(선택)"와 "인용된 페이지의 실제 콘텐츠·언어가 답변에 얼마나 흡수되는가(흡수)"를 구분. ChatGPT는 더 적은 소스를 인용하지만 인용된 소스당 영향력은 더 크고, Perplexity·Google은 더 많은 소스를 인용하지만 소스당 영향력은 얕다는 결과
- **arXiv:2605.29107** "GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization" — ⚠️ 2023년 원 논문의 "GEO-BENCH"와 이름이 같지만 **별개의 2026년 신규 벤치마크**이므로 혼동 주의
- **arXiv:2604.19516** "From Experience to Skill: Multi-Agent GEO via Reusable Strategy Learning"
- **arXiv:2604.19113** "Think Before Writing: Feature-Level Multi-Objective Optimization for Generative Citation Visibility"
- **arXiv:2511.20867** "E-GEO: A Testbed for Generative Engine Optimization in E-Commerce" — 이커머스 특화 GEO 벤치마크
- **arXiv:2606.28356** "SafeGEO: Understanding Generative Engine Optimization Risks in Recommendation Agents"

---

## 2. 콘텐츠 인용 패턴: 원 논문 이후 확장 리서치 (2024~2026)

### 콘텐츠 길이
- **Ahrefs**(SEO 툴 업체, 상업적 이해관계 있는 2차 자료로 분류): Google AI Overviews에 인용된 페이지 17만 4천 개를 분석 — 단어 수와 인용 여부 사이 상관관계는 거의 없음, AI Overviews에 인용된 콘텐츠의 평균 길이는 약 1,282단어. 출처: `ahrefs.com/blog/short-vs-long-content-in-ai-overviews/`
- 업계에 반복적으로 떠도는 "LLM 인용의 44.2%가 페이지 첫 30% 안에서 나온다"는 수치는 출처를 명확히 추적하지 못함 — ⚠️ 낮은 신뢰도, 사용 시 주의

### 최신성(freshness)
- **Ahrefs**(1,700만 건 인용 분석): AI 어시스턴트는 약 25.7%의 "최신성 선호"를 보이며, AI가 인용한 URL의 평균 나이는 약 1,064일로 일반 오가닉 검색결과(1,432일)보다 짧음. **ChatGPT는 특히 구글 오가닉 결과보다 평균 458일 더 최신인 URL을 인용** — 테스트된 플랫폼 중 가장 강한 최신성 선호. 출처: `ahrefs.com/blog/do-ai-assistants-prefer-to-cite-fresh-content/`
- **Ahrefs**(챗GPT 프롬프트 140만 건 분석, 2025.2 데이터): ChatGPT가 최종적으로 인용하는 URL의 **88%는 기반 검색 결과에서 그대로 가져온 것** — 즉 ChatGPT의 인용 행태는 상당 부분 Bing/웹 검색 순위에 종속적이며 완전히 독립적인 랭킹 시스템은 아님. 출처: `ahrefs.com/blog/why-chatgpt-cites-pages/`
- **Ahrefs**: Google AI Overviews가 오가닉 상위 10위 결과에서 인용을 가져오는 비율이 2025년 7월경 약 76%에서 이후 약 38%까지 하락 — AI Overviews의 소스 선택이 전통적 랭킹과 점점 더 분리되는 추세를 시사

### 목록형·직접답변형 포맷, 구조화 데이터 — 업계 주장이 서로 충돌하는 지점
- **BrightEdge**(스키마 관련 서비스를 판매하는 업체, 이해관계 명확): 구조화 데이터+FAQ 블록 적용 시 AI 검색 인용이 **+44%** 증가한다고 주장, 표본 크기 비공개
- **Ahrefs**: 스키마를 새로 추가한 페이지 1,885개를 추적한 결과 **AI 인용은 거의 변화 없음**
- **이 두 업계 자료가 정면으로 충돌**한다는 사실 자체가 책에서 다룰 가치가 있는 지점 — "구조화 데이터가 AI 인용을 늘린다"는 인과관계는 업계 안에서도 합의가 없다는 것을 보여주는 근거로 활용
- **SEMrush**(인용된 URL 500만 건 분석): AI에 인용된 페이지가 더 탄탄한 기술적 SEO 기반(속도, 구조, 모바일 대응)과 상관관계를 보인다고 밝히면서도 스스로 "상관관계이지 인과관계가 아니다"라고 명시
- "청크 단위로 나뉘고 인용하기 쉽게 구성된 페이지가 인용을 3~5배 더 받는다"는 식의 주장은 GEO 모니터링 툴을 판매하는 업체(Profound 등)에서 나온 것으로, 상업적 편향을 감안해 신중히 인용

### 학술/동료심사 수준의 후속 연구 (업계 자료보다 신뢰도 높은 계층)
- **arXiv:2604.25707** (위 1절 참고)
- **arXiv:2602.16136** "Retrieval Collapses When AI Pollutes the Web" — SEO/GEO로 최적화된 합성 콘텐츠가 상위 결과를 장악하면서 소스 다양성이 줄어드는 "검색 붕괴(Retrieval Collapse)" 현상을 문서화
- **arXiv:2510.11560** "Characterizing Web Search in the Age of Generative AI"
- **arXiv:2602.13415** "The Rise of AI Search: Implications for Information Markets and Human Judgement at Scale"
- **arXiv:2604.27790** "How Generative AI Disrupts Search: An Empirical Study of Google Search, Gemini, and AI Overviews"
- **ACM FAccT 2025**(동료심사 학회): "Search Engines in the AI Era: A Qualitative Understanding"
- **ScienceDirect 저널 논문**: "Sourcing behavior and the role of news media in AI-powered search engines... Comparing political news retrieval across five languages" — 언어별 AI 검색 소스 선택 격차를 다룬 논문으로, 한국어권 독자를 위한 책에 특히 의미 있는 자료. `sciencedirect.com/science/article/pii/S0308596125000497`

### 사례 연구 — 모두 에이전시 자체 보고, 낮은 신뢰도로 취급할 것

| 업체/에이전시 | 주장하는 성과 | 비고 |
|---|---|---|
| Go Fish Digital(에이전시 자체 사례) | ChatGPT/AI 유입 월 방문자 +43%, 전환 +83.33%, AI 유입 리드 전환율 "일반 검색 대비 25배" | 자사 서비스 홍보 목적, 독립 감사 없음 |
| 익명 B2B SaaS 기업(Launchmind 에이전시) | 90일 만에 AI 인용 +340% | 고객사명 비공개로 검증 불가 |
| 익명 고객사(The Rank Masters 에이전시) | ChatGPT 유입 +8,337.5%, "참여 깊이" +2,527.47% | 극단적 퍼센트는 기준값(baseline)이 매우 작을 때 나타나는 통계적 착시일 가능성이 높음 |

> 이런 사례 연구는 책에 구체적 %로 직접 인용하지 말고, "일부 마케팅 에이전시들이 자체 사례로 보고하지만 독립적으로 검증되지 않았다"는 정도로만 언급하는 것을 권장.

---

## 3. GEO의 리스크·한계·거버넌스 논의

### arXiv:2606.12439 심층 확인 (⚠️ 원문 미확인, 2차 자료 재구성)
- 전체 제목: "Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots"
- 저자: Yizhu Wen, Nan Zhang, Haohan Yuan, Xun Chen, Haopeng Zhang, Hanqing Guo
- 게재: ICML 2026 Position Paper Track으로 보고됨(⚠️ 원문/학회 프로그램 직접 확인 필요)
- 핵심 리스크 3가지(⚠️ 검색 스니펫 기반 재구성, 원문 인용 아님):
  1. **영향력의 집중(Concentrated influence)** — 사용자·퍼블리셔·경쟁자가 AI 답변에 무엇이 노출되는지 이의를 제기할 방법이 거의 없다는 "낮은 대응가능성(low contestability)", 그리고 입력값의 작은 변화가 인용 대상을 크게 바꿀 수 있다는 "시스템 민감성" 때문에, 소수의 소스에 영향력이 과도하게 집중될 수 있다는 문제
  2. **공개되지 않은 상업적 영향력** — 최적화되거나 협찬을 받은 콘텐츠의 영향이 AI 답변의 "근거와 추론" 속에 별도 표시 없이 녹아들 수 있다는 문제(전통 검색광고의 "광고" 라벨 같은 장치가 없음)
  3. **학계-산업 간 사각지대** — 학술 연구는 대체로 GEO-BENCH 같은 정적·오프라인 벤치마크를 사용하지만, 실제 프로덕션 AI 검색 시스템은 계속 바뀌기 때문에 연구자가 측정할 수 있는 것과 실제 배포된 시스템 사이에 간극이 생긴다는 문제
- 제안하는 대응: "답변 수준의 거버넌스와 측정"(answer-level governance and measurement) — 대응가능성 강화 장치, 고정밀 공개 의무, 모델을 완전히 열어보지 않고도 "실질적 영향(material influence)"을 감사하는 블랙박스 감사, 일회성 벤치마크 점수가 아니라 실제 배포 환경에서의 "노출 지속성(exposure persistence)"을 추적하는 지표
- ⚠️ 관련 있어 보이나 별개일 가능성이 있는 논문: TechRxiv에 게재된 "Position: On the Risks of Generative Engine Optimization in the Era of LLMs"(DOI 10.36227/techrxiv.176620816.64043115) — 저자·발행 시점 확인 못함, arXiv:2606.12439와 동일 논문인지 별개인지 원문 확인 필요

### 불투명성("블랙박스") 비판 — 업계 트래커 다수가 방향성은 일치
- "ChatGPT는 검색으로 가져온 페이지 중 약 15%만 실제로 인용한다"
- "특정 주제 내에서 약 30개 도메인이 ChatGPT 인용의 약 67%를 차지한다"
- "ChatGPT와 Perplexity가 동시에 인용하는 도메인은 전체의 11%뿐"(6억 8천만 건 인용 분석, Profound 추정 보고)
- "Google AI Overviews와 AI Mode가 같은 URL을 인용하는 비율은 13.7%뿐"
- ⚠️ 위 수치들은 모두 GEO 모니터링 툴을 판매하는 업체의 자체 분석으로, 방법론이 독립 검증되지 않았다. 다만 **"AI 엔진마다 소스 풀이 좁고 서로 잘 겹치지 않으며, 어느 플랫폼도 정확한 랭킹 공식을 공개하지 않았다"는 방향성 자체**는 여러 독립 트래커에서 일관되게 나타나고, 회사들의 공식 비공개 태도(아래 참고)와도 부합하므로 책에서 "정확한 %는 검증되지 않았지만, 불투명성 자체는 업계 전반의 공통된 관찰"이라는 식으로 신중하게 다룰 수 있음

### 정보 다양성/획일화 논쟁 — 이 영역은 학술적 근거가 비교적 탄탄함
- **arXiv:2604.10258** "From Searchable to Non-Searchable: Generative AI and Information Diversity in Online Information Seeking"
- **arXiv:2602.13415** "The Rise of AI Search: Implications for Information Markets and Human Judgement at Scale" — 하나의 "목소리"로 말하는 LLM과 상호작용할 때 사람들이 더 좁은 범위의 견해를 요청·소비하게 된다는 실험 결과 보고
- **arXiv:2602.16136** "Retrieval Collapses When AI Pollutes the Web" (2절 참고)
- **ACM FAccT 2025** "Search Engines in the AI Era: A Qualitative Understanding" — 에코 챔버·다양성 감소 논지
- **ScienceDirect** 언어별 뉴스 소스 선택 격차 논문(2절 참고) — 한국어권 독자에게 특히 유의미

### AI 기업들의 공식 입장 — 랭킹 공식 비공개, "GEO"에 대한 명시적 입장 없음
- **OpenAI**: ChatGPT Search 공식 발표문·헬프센터·API 문서 어디에도 랭킹 가중치 공식은 공개되어 있지 않음. 온라인에 떠도는 "도메인 권위 40%, 콘텐츠 품질 35%, 플랫폼 신뢰 25%" 같은 구체적 수치는 OpenAI의 공식 발표가 아니라 제3자의 역공학(reverse-engineering) 블로그에서 나온 것 — 이 사실 자체("공식 공식이 없다는 것")를 책에 명시할 가치가 있음
- **Google**: Search Central 공식 문서는 AI Overviews/AI Mode에 노출되기 위한 "추가 요건은 없다"고 명시 — 표준 검색 자격(인덱싱, 스니펫 자격)만 있으면 된다는 입장. 또한 **구글의 공식 스팸 정책이 AI Overviews·AI Mode에도 명시적으로 확장 적용**됨(2024.3 도입, 2024.5부터 시행) — 대량 콘텐츠 남용, 사이트 평판 남용, 클로킹, 도어웨이 페이지, 숨김 텍스트, 링크 스팸 정책이 AI 생성 결과 안에서도 그대로 적용된다는 것이 구글이 "GEO"라는 용어를 쓰지는 않지만 사실상 조작적 최적화 기법에 선을 긋는 가장 공식적인 신호로 볼 수 있음
- **Perplexity**: 랭킹 공식에 대한 공식 문서를 전혀 찾지 못함. "관련성 30%, 시각적 배치 20%, 도메인 권위 15%, 최신성 15%, 소스 다양성 10%, 구조화 데이터 10%" 같은 구체적 수치들은 모두 제3자 역공학 블로그 추정치이며 Perplexity의 공식 발표가 아님
- **종합**: OpenAI·Google·Perplexity 어느 곳도 랭킹/소스 선택 공식을 공개하지 않았고, "GEO"라는 용어를 공식적으로 지지하거나 비판한 적도 없음. 구글의 스팸 정책 확장이 그나마 가장 구체적인 "조작적 기법에는 선을 긋는다"는 신호

---

## 4. LLM과 RAG의 작동 원리 (비개발자용 설명)

### LLM의 기본 메커니즘: 다음 단어 예측
- LLM은 "다음 단어(토큰) 예측"이라는 자기지도학습(self-supervised) 과제로 훈련됨 — 방대한 텍스트를 보여주고 이어질 단어를 맞히게 하는 방식을 수십억 번 반복하며 문법·사실·추론 패턴을 통계적으로 학습
- 답변 생성도 동일한 과정의 반복 — 프롬프트와 지금까지 생성한 내용을 바탕으로 다음 토큰 하나를 예측해 붙이고, 이를 반복해 답을 완성. 이 방식이 "환각(hallucination)"이 생기는 근본 이유이기도 함 — 검증된 사실을 조회하는 게 아니라 통계적으로 그럴듯한 다음 단어를 만들어내는 것이기 때문
- 지식 컷오프(knowledge cutoff): 모델의 "지식"은 학습 데이터가 수집된 시점에 고정되어 있어, 그 이후 일어난 일은 RAG 같은 별도 장치 없이는 알 수 없음

### 임베딩(embedding)이란
- OpenAI 공식 문서 정의: "임베딩은 부동소수점 숫자로 이루어진 벡터(목록)다. 두 벡터 사이의 거리는 관련성을 나타낸다. 거리가 가까우면 관련성이 높고, 멀면 관련성이 낮다는 뜻이다." 출처: `platform.openai.com/docs/guides/embeddings`
- 비유: 모든 문장·문서를 거대한 다차원 지도 위에 좌표로 찍는다고 생각하면, 의미가 비슷한 문장들은 지도 위에서 가까운 위치에 모이고 관계없는 문장들은 멀리 떨어진다. 방문자가 사이트의 문장과 전혀 다른 단어로 질문해도 AI 검색이 관련 문단을 찾아낼 수 있는 원리가 이것

### RAG(검색 증강 생성)란
- 원 논문: Patrick Lewis 외(Facebook AI Research/UCL), "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", 2020.5.22 최초 게재, NeurIPS 2020 발표. 사전학습된 언어모델("파라미터 기억")과 문서 인덱스에 대한 검색 단계("비파라미터 기억", 원 논문에서는 위키피디아의 밀집 벡터 인덱스)를 결합해, 모델이 학습 시 가중치에 압축해 넣은 지식에만 의존하지 않고 특정 문서를 찾아 인용할 수 있게 한 구조. 출처: `arxiv.org/abs/2005.11401`
- 왜 필요한가: LLM 단독으로는 (1) 학습 데이터에 있는 것만 알기 때문에 지식 컷오프 이후로는 무지해지고, (2) 지식이 모델 가중치에 압축되어 있어 검증 가능한 출처를 인용할 수 없음. RAG는 질의 시점에 (a) 사용자 질문을 검색 쿼리로 바꾸고, (b) 관련 문서를 실시간으로 검색하고(임베딩/벡터 유사도 활용이 흔함), (c) 그 문서를 모델 프롬프트에 "맥락"으로 삽입하고, (d) 그 맥락을 근거로 답을 생성하며 출처를 표시하게 함으로써 두 문제를 모두 해결
- 참고: "RAG"라는 용어는 2020년 논문에서 유래했지만, 지금은 "먼저 관련 문서를 찾고, 그걸 근거로 답을 생성한다"는 접근 전반을 가리키는 업계 일반 용어가 되었다. ChatGPT Search·Perplexity·AI Overviews 같은 실제 제품은 2020년 논문의 구조를 그대로 구현한 게 아니라 각자 독자적으로 만든 RAG 방식 시스템이라는 점을 밝혀두는 것이 정확함

### 실제 제품이 RAG 방식을 쓴다는 공식 확인
- **Anthropic(Claude) — 공식**: "Claude가 질문에 최신 정보가 필요하다고 판단하면 웹 검색 도구를 사용해... 관련 결과를 가져와 인용과 함께 최종 답변에 반영한다." 검색을 사용한 모든 응답에 출처 인용 포함. 검색 제공업체는 **Brave Search**, 가격은 검색 1,000건당 10달러(+토큰 비용). 출처: `platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool`
- **Google(Gemini API) — 공식**: "Grounding with Google Search" — 모델이 검색이 도움이 될지 스스로 판단하고, 검색 쿼리를 생성해 실행한 뒤, "검색 결과를 처리·종합해 검색 결과에 근거한 답변을 구성"하고 시작/끝 인덱스가 달린 인라인 인용을 반환. 출처: `ai.google.dev/gemini-api/docs/google-search`
- **Google(AI Overviews/AI Mode) — 공식, 다만 기술 세부는 Gemini API 문서보다 덜 상세**: 구글 공식 블로그에서 검색 총괄 리즈 리드(Liz Reid)가 "AI Mode는 내부적으로 쿼리 팬아웃(query fan-out) 기법을 사용한다 — 질문을 하위 주제로 쪼개 여러 쿼리를 동시에 실행한다"고 설명. 출처: `blog.google/products-and-platforms/products/search/ai-mode-search/`
- **OpenAI(ChatGPT Search) — 공식(제품 설명), 세부 아키텍처는 일부 2차 자료**: 공식 발표문은 "요청을 하나 이상의 검색 쿼리로 바꾸고, 관련 결과를 가져와 출처 링크와 함께 답을 생성한다"고 설명. 출처: `openai.com/index/introducing-chatgpt-search/`(2024.10.31)

---

## 5. 엔진별 비교: ChatGPT / Perplexity / Google AI Overviews·Gemini / Microsoft Copilot

### ChatGPT / ChatGPT Search
- **크롤러 구분(공식, `developers.openai.com/api/docs/bots`)**: **GPTBot**(학습용 데이터 수집), **OAI-SearchBot**(ChatGPT Search 인용 인덱스 구축 전용, 학습 데이터로는 쓰이지 않음), **ChatGPT-User**(사용자가 특정 페이지를 보라고 요청했을 때 실시간으로 그 페이지만 가져옴)
- **연혁**(2차 자료지만 여러 매체가 일관되게 보도): 2023.5.23 마이크로소프트가 Bing이 ChatGPT의 웹 브라우징을 지원한다고 발표 → 2024.7.25 독립 프로토타입 "SearchGPT" 출시 → 2024.10.31 ChatGPT Search 공식 발표 → 2024.12.16 로그인 사용자 대상 확대 → 2025.2.5 전체 사용자 대상 전면 롤아웃
- 업계 보도에 따르면 ChatGPT Search는 Bing의 인덱스를 기반으로 하되 AP, 악셀 슈프링거, 콩데 나스트, 파이낸셜타임스, 허스트, 르몽드, 뉴스코프, 로이터, 디 애틀랜틱, 타임 등과 별도 퍼블리셔 제휴를 맺고 있음
- ⚠️ 인용 개수·소스 편향에 관한 구체적 수치(예: "평균 인용 7.92개", "위키피디아 47.9%")는 GEO 마케팅 업체 블로그에서 나온 단일 출처 주장으로, 서로 모순되는 수치도 발견됨 — 책에는 구체적 %를 확정적으로 쓰지 말 것

### Perplexity
- 자체 크롤러 **PerplexityBot**으로 고권위 도메인을 상시 색인하는 동시에, 질의에 따라 실시간으로 새 페이지를 가져오기도 함
- 제품 차별화 요소로서 번호가 매겨진 인라인 인용과 펼쳐볼 수 있는 "검토한 출처" 목록을 제공 — 다만 인용은 문장 하나하나가 아니라 문장 묶음/주장 단위로 붙는 경우가 많아 "완전한 각주 수준"은 아님
- ⚠️ "평균 인용 21.87개", "레딧 46.7%" 등의 수치는 단일 GEO 마케팅 업체 블로그(qwairy.co)發로 검증되지 않음

### Google AI Overviews / AI Mode / Gemini
- AI Overviews와 AI Mode는 별도 인덱스가 아니라 **구글 검색의 핵심 랭킹 시스템 위에 얹힌 생성 레이어**라는 것이 구글의 공식 입장(2026.5 공식 문서, 6절 참고)
- 롤아웃 연혁(공식): 2023.5 SGE 발표(제한적 테스트) → **2024.5.14 AI Overviews로 리브랜딩, 미국 광범위 출시**(Google I/O 2024) → 2024.8.15 영국·인도·일본·인도네시아·멕시코·브라질 확대 → 2024.10.28 100개국 이상 확대 → Google I/O 2025 기준 200개국 이상·40개 이상 언어로 확대
- **소스 개수**: 업계 관측상 AI Overview 하나당 대략 6~14개 소스를 종합. Semrush의 독립 대규모 연구(AI Overviews 20만 건 분석)는 평균 11개 링크라고 보고 — `semrush.com/blog/ai-overviews-study/`(업계 연구지만 표본이 크고 방법론이 비교적 투명해 신뢰도 중상)
- **오가닉 순위와의 상관관계 — 두 개의 독립된 대규모 연구가 방향을 같이함(신뢰도 중상)**: Ahrefs 최초 조사(2025.7 무렵)는 AI Overviews 인용의 76%가 오가닉 상위 10위 페이지에서 나왔다고 봤으나, 이후 조사에서는 이 비율이 약 38%까지 하락 — AI Overview 인용이 시간이 갈수록 전통적 상위 10위 순위와 점점 더 무관해지는 추세. Semrush의 20만 쿼리 연구는 AI Overview 인용과 오가닉 상위 10위의 중복률을 약 20~26%로 보고하며, AI Overviews가 기존 피처드 스니펫과 겹치는 부분 외에 평균 3.6개의 추가 소스를 더한다고 밝힘
  - 책에서의 시사점: "오가닉 1위에 오르면 AI Overviews에도 인용된다"는 전통적 가정이 더 이상 신뢰할 수 없다는 것이 두 독립 연구에서 일관되게 확인됨
- Gemini API의 "Grounding with Google Search"는 소비자용 AI Overviews와는 별개의 개발자용 제품이지만, RAG의 일반 원리를 설명하는 데는 유용한 공식 자료(4절 참고)

### Microsoft Copilot
- 웹 그라운딩은 **Bing Search**를 통해 이뤄짐(공식, `learn.microsoft.com/en-us/microsoft-copilot-studio/data-privacy-security-web-search`)
- ⚠️ 참고사항: **레거시 Bing Search API v7은 2025.8.11 서비스 종료**됨 — 기존 API 키는 이제 HTTP 410을 반환하며, 개발자는 마이크로소프트의 새 "Grounding with Bing Search"로 이전해야 함. 이는 예전에 Bing API로 직접 연동하던 서드파티 도구들에 영향을 미치는 실무적 변화
- Copilot Chat은 사용자가 입력한 문장이 아니라 실제로 Bing에 전송된 검색 쿼리 문자열을 24시간 동안 보여주는 투명성 기능을 제공(공식)

### 엔진 간 교차 비교(⚠️ 대부분 업계 자료, 방향성만 참고)
- "ChatGPT와 Perplexity가 동시에 인용하는 도메인은 11%뿐"(3절과 동일 출처, 6.8억 건 분석)
- "구글 AI Overviews와 AI Mode가 같은 URL을 인용하는 비율은 13.7%뿐" — 같은 회사의 두 제품조차 서로 다른 소스를 고른다는 점이 흥미로운 시사점
- 위키피디아·유튜브·레딧·구글 계열·아마존이 전체 AI 인용의 약 38%를 차지한다는 주장이 여러 2차 자료에서 반복되지만, 모두 GEO 마케팅 업체發로 확정적 사실로 쓰지 말 것

---

## 6. llms.txt 실무와 AI 크롤러 관리

### llms.txt 형식 (⚠️ llmstxt.org 원문 직접 접속 못함, 2차 자료로 재구성 — 집필 전 직접 재확인 권장)
- 사이트 루트에 두는 순수 마크다운 파일(`/llms.txt`)
- 구조: (1) 사이트/프로젝트명을 담은 H1(유일한 필수 요소), (2) 핵심 사실을 요약한 블록쿼트(`>`), (3) 자유 형식의 본문(선택), (4) 링크 목록을 담은 H2 섹션들. 각 링크는 `[페이지 제목](URL): 짧은 설명` 형식

### robots.txt로 AI 크롤러를 구분해 제어하는 법 (기존 general_notes.md의 크롤러 목록을 실무 적용 수준으로 확장)
- 주요 AI 기업들은 "학습용 크롤러"와 "실시간 검색/인용용 크롤러"를 별도 봇으로 분리 운영 — 이 덕분에 "학습에는 쓰지 말되, 실시간 질문에 답할 때는 인용해도 된다"는 설정이 가능
- **OpenAI**(공식, `developers.openai.com/api/docs/bots`): GPTBot(학습), OAI-SearchBot(검색 인용 인덱스, 학습 미사용), ChatGPT-User(사용자 요청 시 실시간 단건 조회)
- **Anthropic**(공식, Anthropic Privacy Center): ClaudeBot(학습), Claude-SearchBot(검색 결과 개선용 색인), Claude-User(사용자 요청 시 실시간 조회) — 세 봇은 각각 독립적으로 차단해야 하며, 하나를 막아도 나머지가 자동으로 막히지 않음
- **Perplexity**: PerplexityBot — 상시 색인과 실시간 조회를 겸함(공식 문서 `docs.perplexity.ai/docs/resources/perplexity-crawlers` 존재, 집필 전 직접 재확인 권장)
- **Google**: Google-Extended — Gemini/AI 기능의 학습용 사용을 표준 Googlebot 색인과 별도로 통제

예시 robots.txt(설명용, 실제 게재 전 각 회사의 최신 User-agent 문자열 재확인 필요):

```
# 학습용 크롤러 차단
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Google-Extended
Disallow: /

# 검색·인용용 크롤러는 허용 (AI 답변에 인용되려면 필요)
User-agent: OAI-SearchBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /
```

### llms.txt 논쟁의 2026년 최신 상황 (기존 general_notes.md의 2025.7 Gary Illyes 발언보다 더 강한 공식 근거)
- **2026년 5월, 구글이 공식 문서로 명문화**: Google Search Central의 "Optimizing your website for generative AI features on Google Search" 문서 내 "Mythbusting generative AI search: what you don't need to do" 섹션에서 "AI 검색에 노출되기 위해 새로운 기계 판독용 파일, AI 텍스트 파일, 마크업, 마크다운을 만들 필요가 없다... llms.txt(또는 유사 파일)를 다른 서비스를 위해 만들어 유지하는 것은 상관없지만, 그렇게 한다고 해서 구글 검색에서의 가시성이나 순위에 도움이 되거나 해가 되지 않는다. 구글 검색은 이를 무시하기 때문이다"라고 명시 — 기존에 알려진 게리 일예스의 컨퍼런스 발언보다 훨씬 공식적이고 인용하기 좋은 문서화된 근거. 출처(공식): `developers.google.com/search/docs/fundamentals/ai-optimization-guide`
- **실제 사용 데이터**: 채택률(약 10.13%, 기존 노트)과 별개로, AI 크롤러가 실제로 llms.txt를 요청하는 빈도는 "통계적으로 무의미한 수준"이라는 대규모 트래픽 로그 분석(5억 건 이상)이 있음(⚠️ 원 데이터셋 출처 추적 못함, 업계 2차 집계로 취급) — "사이트가 llms.txt를 게시하는 비율"과 "AI 크롤러가 실제로 그 파일을 요청하는 비율"은 서로 다른 숫자라는 점을 책에서 명확히 구분해 서술할 가치가 있음

### Cloudflare vs. Perplexity "스텔스 크롤링" 공방 (양측 주장을 균형 있게 다룰 것)
- **Cloudflare의 주장**(2025.8.4 공식 블로그 "Perplexity is using stealth, undeclared crawlers to evade website no-crawl directives"): Perplexity의 공식 크롤러는 robots.txt를 준수하지만, 사이트가 이 크롤러를 차단하면 **User-Agent와 발신 IP/ASN을 계속 바꿔 일반 브라우저 트래픽으로 위장하는 미신고 크롤러**로 전환해 차단된 사이트의 콘텐츠를 계속 가져간다고 주장. 한 번도 색인되거나 공개된 적 없는 신규 테스트 도메인에 robots.txt로 전면 차단을 걸어두고 Perplexity에 그 도메인 내용을 질문했더니 정확한 답을 내놓았다는 것이 근거. 신고된 크롤러 기준 하루 약 2,000만~2,500만 건, 추가로 미신고 크롤러로 추정되는 하루 300만~600만 건의 요청을 확인했다고 주장하며, Perplexity를 자사 "Verified Bots" 프로그램에서 제외
- **Perplexity의 반박**: 대변인 제시 드와이어(Jesse Dwyer)는 이를 "영업용 홍보 글"이라고 반박했고, Cloudflare가 Perplexity 것으로 돌린 트래픽 상당수는 실제로는 일부 고객이 사용하는 제3자 자동화 브라우저 서비스 **BrowserBase**의 트래픽이 잘못 귀속된 것이라고 주장
- **결론**: 2026년 상반기 기준 이 논쟁은 **제3자가 기술적으로 명확히 판정하지 못한 진행형 분쟁**이며, 양쪽 모두 상업적 이해관계(Cloudflare는 봇 차단 인프라를 파는 입장, Perplexity는 폭넓은 크롤링 접근이 필요한 입장)가 있다는 점을 감안해 "Cloudflare는 이렇게 주장하고, Perplexity는 이렇게 반박한다"는 균형 잡힌 서술이 필요. robots.txt만으로 AI 크롤러 접근을 완벽히 통제할 수 있다고 단정하지 말아야 하는 실무적 근거로 이 사례를 활용할 수 있음

---

## 리서치 시 남은 갭 / 상충 데이터 메모 (저자 참고용)

1. GEO 원 논문의 "9개 도메인"이 정확히 무엇을 가리키는지(소스 데이터셋 수 vs. 주제 카테고리 수) 원문 대조 필요
2. Citation Recall(51.5%)·Citation Precision(74.5%) 수치는 GEO 논문이 아니라 별개 논문(arXiv:2304.09848)의 것일 가능성이 높음 — 집필 전 반드시 원문 확인
3. arXiv:2606.12439의 정확한 제출일(5월/6월 표기 불일치)과 ICML 2026 채택 여부 확인 필요
4. TechRxiv에 게재된 유사 제목 논문이 arXiv:2606.12439와 같은 논문인지 별개인지 확인 필요
5. Perplexity 랭킹 요소(관련성 30% 등)와 ChatGPT 인용 개수(7.92개 등) 수치는 모두 단일 GEO 마케팅 업체 블로그 출처로, 서로 모순되는 값도 존재 — 책에는 정확한 %로 못 박지 말고 "업계 추정" 수준으로만 사용
6. 조사 환경의 네트워크 제약으로 arXiv 원문 대부분을 직접 열람하지 못함 — 최종 원고 작성 전 핵심 인용 수치는 가능한 한 원문 재확인 권장
