# Part 3 리서치 노트 — GEO(생성형 엔진 최적화) 심층 분석

> Part 2가 "구글이 실제로 무엇을 바꿔왔는가"였다면 Part 3는 이 책의 제목이기도 한 GEO 자체를 정면으로 다룬다. 원 논문(arXiv:2311.09735)의 세부 내용은 general_notes.md에 핵심만 정리돼 있고, 이 파일에서는 그 논문을 더 깊이 파고들고, LLM/RAG 작동 원리, 엔진별 소스 선택 방식, AI 크롤러 실무, GEO 리스크/거버넌스 논의까지 보강한다.
>
> ⚠️ **이번 파트 리서치의 중요한 제약**: 이번 리서치 과정에서 WebFetch(URL 직접 열람) 도구가 arXiv를 포함한 모든 대상에서 403으로 차단되어, 원 논문 PDF를 직접 열어 원문을 대조하지 못했다. 아래 수치들은 WebSearch가 반환한 2차 요약·집계 스니펫에 근거하며, 여러 2차 출처 간에도 서로 다른 숫자를 제시하는 경우가 있어 본문에 반영할 때 이 점을 명시했다. **최종 원고 확정 전, 사람이 직접 https://arxiv.org/pdf/2311.09735 원문을 열어 정확한 수치를 대조 확인할 것을 강력히 권장한다.**

---

## 1. GEO 원 논문 심층 — GEO-BENCH와 평가지표

### GEO-BENCH의 구성 (2차 출처 종합, 세부 수치는 출처마다 약간 다름)

- 총 **10,000개 쿼리**로 구성된 벤치마크. 학습/검증/테스트 세트로 분할(대략 8,000/1,000/1,000으로 보고되나 정확한 분할 비율은 2차 출처마다 표기가 다름)
- 쿼리는 **9개의 서로 다른 소스(데이터셋)**에서 수집: MS MARCO, ORCAS-1, Natural Questions(실제 익명화된 Bing/Google 검색 쿼리), AllSouls(옥스퍼드 올소울즈 칼리지 에세이 질문), LIMA(추론 데이터셋), Davinci-Debate, Perplexity.ai Discover(트렌딩 쿼리), ELI5(레딧 "5살짜리에게 설명하듯" 질문), GPT-4가 생성한 쿼리
- 이렇게 모인 쿼리들은 다시 **25개 주제 도메인**(Arts, Health, Games, History, Law 등)으로 분류되고, 쿼리 의도(informational/transactional 등) 등 여러 차원으로 추가 태깅됨
- ⚠️ "9개 소스"와 "25개 도메인"을 혼동해서 서술하는 2차 자료가 많음 — 책에서는 "쿼리는 9개의 서로 다른 출처에서 모았고, 이를 다시 25개 주제 영역으로 분류했다"는 식으로 두 숫자를 명확히 구분해서 서술할 것
- 출처: [arXiv:2311.09735 PDF](https://arxiv.org/pdf/2311.09735)(1차, 이번 세션에서 직접 열람은 실패), [HuggingFace GEO-Optim/geo-bench 데이터셋 카드](https://huggingface.co/datasets/GEO-Optim/geo-bench)(1차 아티팩트), 2차 종합: [thegeocommunity.com](https://thegeocommunity.com/blogs/generative-engine-optimization/geo-princeton-paper-original-study/), WebSearch 종합 결과(2026.7.16 확인)

### 평가지표 3종 (general_notes.md 보완)

general_notes.md에는 Impression Score / Citation Recall / Citation Precision으로 정리돼 있다. 추가로 확인된 세부 내용:

- **Position-Adjusted Word Count (PAWC)**: 응답 내에서 특정 소스가 기여한 단어 수를, 그 소스가 인용된 "위치"에 가중치를 줘서 계산하는 지표. 앞쪽/눈에 잘 띄는 위치에 인용될수록 점수가 높음 — 전통 검색의 CTR 곡선처럼 위치에 따라 가중치가 지수적으로 감소하는 방식으로 설계됨. general_notes.md가 정리한 "Impression Score"에 대응하는 지표로 추정됨
- **Subjective Impression**: 사람 또는 LLM 평가자가 매기는 주관적 점수로, 여러 하위 요소(인용문의 쿼리 관련성, 그 인용이 응답에 실제로 얼마나 영향을 미쳤는지, 인용 내용의 고유성, 주관적으로 느껴지는 인용 위치·비중 등)로 구성됨
- ⚠️ 정확한 수식이나 Citation Recall/Precision과의 정확한 대응 관계는 이번 세션에서 원문 대조에 실패해 확정하지 못함 — 책에서는 general_notes.md의 3대 지표 설명을 기본으로 사용하고, PAWC/Subjective Impression은 "논문이 실제로 쓰는 좀 더 세부적인 측정 방식"으로 보충 설명하는 정도로만 다룰 것

### 9가지 콘텐츠 최적화 전략 전체 목록 (general_notes.md 보강)

general_notes.md에는 상위 3개 전략(통계 추가 +41%, 인용구 추가 +28%, 외부 출처 인용 +115%)만 정리돼 있었다. 논문이 실제로 테스트한 **9가지 전략 전체**는 다음과 같다(2차 출처 종합):

| 전략 | 설명 | 효과 방향 |
|---|---|---|
| 통계/수치 추가(Statistics Addition) | 관련 통계·수치를 콘텐츠에 삽입 | 강한 긍정 |
| 인용구 추가(Quotation Addition) | 전문가 발언 등 직접 인용문 삽입 | 강한 긍정 (2차 집계 중 가장 높게 보고되는 경우도 있음) |
| 외부 출처 인용(Cite Sources) | 신뢰할 수 있는 외부 출처를 명시적으로 인용 | 강한 긍정, 특히 원래 순위가 낮았던 콘텐츠에서 효과 극대화 |
| 유창성 최적화(Fluency Optimization) | 문장을 더 매끄럽고 읽기 쉽게 다듬음 | 긍정으로 보고되나, 일부 2차 출처는 "측정 가능한 효과 거의 없음"이라 상반되게 보고 — **출처 간 불일치, 유의** |
| 권위적 어조(Authoritative) | 더 권위 있고 확신에 찬 톤으로 서술 | 주제 영역에 따라 중간 정도의 긍정 효과, 특히 토론형·역사 콘텐츠에서 유리 |
| 전문 용어 사용(Technical Terms) | 주제에 맞는 전문 용어를 적절히 사용 | 혼재된 결과 |
| 이해하기 쉬운 서술(Easy-to-Understand) | 단순하고 쉬운 언어로 풀어씀 | 하위권 성과 — 오히려 효과가 약하거나 없음으로 보고되는 경우 다수 |
| 고유 단어 사용(Unique Words) | 흔치 않은/구체적인 단어 사용 빈도를 높임 | 하위권 성과, 수치 일관성 낮음 |
| 키워드 스터핑(Keyword Stuffing) | 키워드를 기계적으로 반복 삽입 | **부정적 효과** — 오히려 가시성이 떨어진다는 보고(PAWC 기준 baseline 대비 -8.7% 수준으로 보고하는 출처도 있음) |

- **도메인별 효과 차이**: 통계/수치 추가는 법률·정부(Law & Government), 오피니언 콘텐츠에서 특히 효과적. 인용구 추가는 인물·사회(People & Society), 설명형, 역사 콘텐츠에서 가장 효과적. 외부 출처 인용은 사실 확인형 질문에서 가장 효과적
- **전략 조합의 효과**: 유창성 최적화 + 통계 추가를 함께 적용한 조합이 단일 전략보다 5.5% 이상 더 나은 성과를 보였다는 보고 있음
- ⚠️ **수치 불일치 주의**: 이번 리서치에서 발견한 2차 집계 수치(인용구 +43%, 통계 +33%, 유창성 +29%, 외부 출처 인용 +28~40%)는 general_notes.md에 이미 정리된 수치(통계 +41%, 인용구 +28%, 외부 출처 인용 +115%)와 순서·크기가 다르게 나타난다. 이는 (1) 서로 다른 지표(PAWC vs. 전체 가시성 점수) 기준일 수 있고, (2) 평균치 vs. 최적 조건(예: 원래 순위가 낮았던 콘텐츠) 기준의 차이일 수 있다. **책에서는 general_notes.md의 수치(41%/28%/115%)를 대표 수치로 유지하되, "논문이 여러 지표·조건에서 측정한 결과이며 조건에 따라 보고되는 정확한 퍼센트가 2차 자료마다 조금씩 다르다"는 점을 명시적으로 밝히는 서술 방식을 택한다.**
- 출처: [arXiv:2311.09735](https://arxiv.org/abs/2311.09735)(1차), [derivatex.agency](https://derivatex.agency/blog/princeton-geo-paper-plain-english/), [maximuslabs.ai](https://www.maximuslabs.ai/generative-engine-optimization/geo-experimental-techniques), [thegeocommunity.com](https://thegeocommunity.com/blogs/generative-engine-optimization/geo-princeton-paper-original-study/), [aisearchglossary.com](https://aisearchglossary.com/terms/quotation-addition)(모두 2차, 2026.7.16 확인)

---

## 2. LLM과 RAG의 작동 원리 (비개발자용 설명 자료)

### RAG(Retrieval-Augmented Generation, 검색 증강 생성)란

- **AWS 공식 설명**(1차): LLM에 외부 데이터(예: 최신 웹 콘텐츠)를 결합해, 모델이 정확한 답을 만드는 데 필요한 구체적 맥락을 갖추게 하는 기법. 4단계로 구성: ① **데이터 준비**(원본 문서를 정리·청크 단위로 분할하는 사전 작업) ② **쿼리 처리**(이용자가 자연어 질문을 입력하면, 오케스트레이터가 벡터 데이터베이스에서 유사도 검색을 실행) ③ **맥락 증강**(검색된 데이터를 원래 프롬프트에 덧붙임) ④ **응답 생성**(LLM이 원래 질문 + 검색된 맥락을 함께 참고해 답변 생성)
  - 출처: [AWS Prescriptive Guidance: What is RAG](https://docs.aws.amazon.com/prescriptive-guidance/latest/retrieval-augmented-generation-options/what-is-rag.html)(1차, 공식 문서)
- **NVIDIA 공식 설명**(1차): 3단계 파이프라인으로 정리 — **추출(Extraction)**(기업 데이터를 수집·변환·인덱싱하고, 임베딩 모델이 텍스트를 고차원 벡터로 변환해 벡터 데이터베이스에 저장) → **검색(Retrieval)**(사용자 쿼리도 동일한 방식으로 임베딩한 뒤, 벡터 인덱스에서 가장 가까운 항목들을 찾아 사람이 읽을 수 있는 텍스트로 복원) → **생성(Generation)**(LLM이 검색된 텍스트와 자체 추론을 결합해 최종 답변을 만들며, 이 과정에서 임베딩 모델이 찾아낸 출처를 인용할 수 있음)
  - 출처: [NVIDIA Blog: What Is RAG](https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/), [NVIDIA Glossary: RAG](https://www.nvidia.com/en-us/glossary/retrieval-augmented-generation/)(모두 1차, 공식)

### 임베딩(embedding)을 비개발자에게 설명하는 방법

- **지도 비유**: 지도 위의 두 도시가 위도·경도라는 좌표를 가지고, 좌표가 가까울수록 실제로 가까운 도시이듯이, 임베딩은 단어·문장의 "의미"를 고차원 공간의 좌표로 바꾼다. 의미가 비슷한 문장일수록 이 가상의 "의미 지도" 위에서 서로 가까운 위치에 놓인다
- **벡터 연산 비유(word2vec 시절부터 유명한 예시)**: "king"(왕) − "man"(남자) + "woman"(여자) ≈ "queen"(여왕). "king"과 "man" 사이의 벡터 차이가 "왕족이라는 개념"을 담고 있어서, 이를 "woman"에 더하면 "queen"과 가까운 지점에 도달한다는 뜻. 비개발자에게 임베딩의 작동 원리를 직관적으로 전달하기 좋은 예시
- RAG의 "검색" 단계는 이용자의 질문을 똑같은 방식으로 임베딩한 뒤, 미리 만들어둔 벡터 데이터베이스에서 가장 가까운(의미가 비슷한) 항목을 찾는 과정 — 이것이 "검색"에서 "생성"으로 넘어가는 다리 역할
- 출처: [Weaviate Blog: Vector Embeddings Explained](https://weaviate.io/blog/vector-embeddings-explained), [Meilisearch Blog: What are vector embeddings](https://www.meilisearch.com/blog/what-are-vector-embeddings)(둘 다 임베딩 기술 벤더의 블로그로 반준1차 성격, 2026.7.16 확인)

### 책에서의 서술 방향

- Part 1에서 랭크브레인(2015) 챕터에 이미 "임베딩" 개념을 짧게 소개해뒀으므로(Part 2 1장), 이 장에서는 그 개념을 다시 불러와 RAG 전체 파이프라인으로 확장하는 방식으로 서술
- "검색엔진에 질문 → 관련 문서를 찾아옴(검색/Retrieval) → 그 문서를 참고해서 답을 새로 씀(생성/Generation)"이라는 두 단계로 단순화해서 설명하고, 이것이 곧 "AI가 왜 특정 사이트를 인용하는가"의 근본 메커니즘이라는 점을 강조

---

## 3. 엔진별 소스 선택 방식 비교

### ChatGPT (OpenAI)

- **공식 크롤러 문서(1차)**: [developers.openai.com/api/docs/bots](https://developers.openai.com/api/docs/bots) — GPTBot(모델 학습용), ChatGPT-User(이용자 요청 시 실시간 브라우징), OAI-SearchBot(ChatGPT Search를 위한 능동적 크롤링/색인용)으로 봇 역할이 구분됨
- ChatGPT Search 공식 출시 발표([openai.com, 1차](https://openai.com/index/introducing-chatgpt-search/))와 공식 도움말([help.openai.com, 1차](https://help.openai.com/en/articles/9237897-chatgpt-search))에 따르면, **빙(Bing)의 검색 인덱스가 기반 데이터 소스 중 하나**이며, OAI-SearchBot이 특정 페이지에 대한 실시간·타깃 크롤링으로 이를 보완한다고 설명(OpenAI 엔지니어링 담당 임원이 출시 시점에 확인, 2차 출처 종합)
- 실무적 시사점: ChatGPT Search에 노출되려면 (1) 빙 색인에 잡혀 있어야 하고 (2) OAI-SearchBot의 크롤링을 robots.txt에서 차단하지 않아야 함 — 두 조건이 함께 필요
- 출처: [developers.openai.com/api/docs/bots](https://developers.openai.com/api/docs/bots)(1차), [openai.com 공식 발표](https://openai.com/index/introducing-chatgpt-search/)(1차), [Yoast: What is ChatGPT Search](https://yoast.com/chatgpt-search/)(2차, SEO 툴 업체), 2026.7.16 확인

### Perplexity

- ⚠️ 이번 리서치에서 Perplexity 자사의 공식 블로그·기술문서를 직접 확인하지 못했다 — 아래 내용은 모두 업계의 역설계·관찰에 기반한 2차 정보이며, Perplexity가 공식적으로 확인한 사실이 아니다
- 쿼리당 실시간 웹 검색을 수행하며, 대략 10개 안팎의 페이지를 방문하되 최종 답변에는 3~4개 정도만 인용하는 것으로 관찰됨
- 업계가 추정하는 파이프라인: ① BM25(키워드 기반) + 임베딩 기반 검색으로 1차 후보 수집 → ② 크로스 인코더(cross-encoder)로 재정렬 → ③ 출처의 권위성·엔티티 신호 등을 반영하는 추가 ML 재정렬 레이어
- 업계가 추정하는 순위 가중치(2차, Perplexity 공식 확인 아님 — 참고용 추정치로만 취급): 콘텐츠 관련성 약 30%, 시각적·구조적 배치 약 20%, 도메인 권위성 약 15%, 콘텐츠 최신성 약 15%, 출처 다양성 약 10%, 구조화 데이터 약 10%
- ChatGPT보다 최신성(recency)에 더 민감하다는 관찰 — 빠르게 갱신되는 주제에서는 오래된 고권위 사이트보다 최근에 업데이트된 소규모 사이트가 더 자주 인용되는 경향
- 출처(모두 2차, Perplexity 공식 자료 아님): [ZipTie.dev: How Perplexity AI Answers Work](https://ziptie.dev/blog/how-perplexity-ai-answers-work/), [Otterly.AI: Perplexity SEO](https://otterly.ai/blog/perplexity-seo/), [authoritytech.io](https://authoritytech.io/blog/how-perplexity-selects-sources-algorithm-2026), 2026.7.16 확인

### Gemini 앱 vs. Google AI Overviews

- **공식 문서(1차)**: [ai.google.dev/gemini-api/docs/google-search](https://ai.google.dev/gemini-api/docs/google-search) — "Grounding with Google Search"라는 명시적 기능을 통해 실시간 검색-검색결과 결합(grounding) 과정을 거친다고 설명. 다만 이 문서는 Gemini 앱과 AI Overviews의 차이를 직접 비교하지는 않음
- 2차 종합: AI Overviews는 검색결과 페이지(SERP) 안에 링크 카드 형태로 소수의 출처만 보여주며, 구글 내부 기준에 따라 일부 쿼리에서만 트리거됨. 반면 Gemini 앱은 거의 모든 쿼리에 대해 근거(grounding)를 붙인 답변을 생성할 수 있고, 이용자가 명시적으로 "출처 확인"을 요청하면 검색 레이어가 다시 작동하는 방식 — ChatGPT의 "이용자 요청 시 브라우징"과 더 비슷한 모델로 해석됨
- 두 표면(AI Overviews, Gemini 앱) 모두 동일한 구글 인덱스·지식그래프·구조화 데이터 인프라를 공유하는 것으로 알려져 있어, AI Overviews에 인용되는 페이지가 Gemini에도 인용되는 경우가 많다고 추정되나, UI·트리거 조건은 서로 다름
- 출처: [ai.google.dev/gemini-api/docs/google-search](https://ai.google.dev/gemini-api/docs/google-search)(1차), [Stridec: How Does Gemini Select Citations?](https://stridec.com/blog/how-does-gemini-select-citations/)(2차), 2026.7.16 확인

### Microsoft Copilot

- **공식 자료(1차)**: [Microsoft Copilot 공식 블로그(2025.11.7)](https://www.microsoft.com/en-us/microsoft-copilot/blog/2025/11/07/bringing-the-best-of-ai-search-to-copilot/), [Bing Search Blog: Introducing Copilot Search in Bing(2025.4)](https://blogs.bing.com/search/April-2025/Introducing-Copilot-Search-in-Bing), [Bing Webmaster Blog: AI Performance in Bing Webmaster Tools 공개 프리뷰(2026.2)](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)
- **Bing Webmaster Tools의 "AI Performance" 기능**은 특히 주목할 만하다. 마이크로소프트가 퍼블리셔에게 자사 콘텐츠가 Copilot/Bing AI 요약에서 얼마나 자주 인용됐는지 보여주는 대시보드를 제공하기 시작했다는 뜻으로, 구글 서치 콘솔의 AI Overviews 임프레션 리포트와 정확히 대응되는 기능. Part 5의 도구 총정리 챕터에서 다시 다룰 소재
- 소스 선택 흐름: Bing 검색 인덱스(관련성·품질·최신성 기준 랭킹)에서 후보 추출 → LLM이 상위 결과를 종합해 답변 생성 → 각주 형태의 인용을 원문 페이지로 연결, "모두 보기" 패널에서 전체 참고 출처 목록 제공
- 출처: 위 마이크로소프트 공식 블로그 3건(1차), [pedowitzgroup.com](https://www.pedowitzgroup.com/how-bing-copilot-sources-answers-aeo-for-microsoft-search)(2차), 2026.7.16 확인

### 엔진 간 비교 연구

- **[Search Engine Land: "AI search engines cite Reddit, YouTube, and LinkedIn most" 연구 보도](https://searchengineland.com/ai-search-engines-cite-reddit-youtube-and-linkedin-most-study-473138)**(2차, 2025~2026년경 분석): ChatGPT·Perplexity·Gemini·Claude·DeepSeek을 비교한 결과, 모든 업종에서 공통적으로 상위 인용되는 4개 도메인은 **레딧(Reddit), 위키피디아(Wikipedia), 유튜브(YouTube), 포브스(Forbes)**였다. 엔진 쌍(pair)별 인용 URL 중복률은 16~59%로 편차가 크고, "어떤 회사가 언급되는가"라는 브랜드 단위로 보면 중복률이 35~55%로 좁혀짐. ChatGPT와 Gemini는 로이터·파이낸셜타임스·타임·포브스·액시오스 같은 속보성 매체를 선호하는 반면, Claude는 로이터를 ChatGPT 대비 약 50분의 1 수준으로 훨씬 덜 인용하고 대신 하버드비즈니스리뷰·테크레이더 같은 "상시 참고용 분석 콘텐츠"를 선호하는 경향
- **인용 추적 도구 간 데이터 격차**: Profound, Otterly.AI, AthenaHQ 등 AI 인용 추적 툴을 비교한 결과, 툴마다 추적하는 인용 데이터셋이 최대 **40%**까지 차이 난다는 분석 있음(출처가 벤더 비교 블로그라 상업적 편향 가능성에 유의) — 즉 "AI Share of Voice"를 툴 하나로만 측정하면 실제 인용 지형을 온전히 포착하지 못할 수 있음
- 출처: 위 Search Engine Land 기사(2차, 업계 매체), [Product Leaders Day India 비교 블로그](https://productleadersdayindia.org/blogs/generative-engine-optimization-b2b-saas-guide/track-ai-citations-otterly-profound-athenahq-comparison.html)(2차, 벤더 비교), 2026.7.16 확인

---

## 4. AI 크롤러와 llms.txt 실무 (general_notes.md 보강)

### llms.txt 파일 형식 (1차 스펙 기준)

- 공식 스펙: [llmstxt.org](https://llmstxt.org/), 참조 구현: [llmstxt.org/core.html](https://llmstxt.org/core.html) — Jeremy Howard(Answer.AI)가 제안한 표준
- 파일은 사이트 루트의 `/llms.txt`에 위치, **마크다운(XML 아님)** 형식
- 권장 구조(순서대로): ① (선택) BOM ② **H1**(프로젝트/사이트 이름, 유일하게 필수인 항목) ③ **블록쿼트**로 된 짧은 요약(나머지 내용을 해석하는 데 필요한 핵심 맥락) ④ (선택) 자유 형식 마크다운 문단·목록 ⑤ **H2로 구분된 섹션들**, 각 섹션은 `[링크 제목](url): 설명` 형태의 마크다운 링크 목록 ⑥ (선택) **"## Optional" 섹션** — 컨텍스트 창이 짧은 소비자가 건너뛸 수 있는 부차적 자료 표시용
- 함께 쓰이는 관행: **`llms-full.txt`** — 링크된 모든 페이지 내용을 하나의 긴 마크다운 문서로 통째로 이어붙인 파일. LLM이 여러 번 링크를 따라가지 않고 한 번의 요청으로 전체 내용을 가져갈 수 있게 해줌
- 출처: [llmstxt.org](https://llmstxt.org/)(1차, 공식 스펙), 2026.7.16 확인

### 실제 기업 사례 3곳

- **Anthropic**: 짧은 인덱스형 `llms.txt`(https://docs.anthropic.com/llms.txt)와, 전체 문서를 통째로 담은 `llms-full.txt`(https://platform.claude.com/llms-full.txt, https://docs.claude.com/llms-full.txt)를 함께 제공. "짧은 인덱스"와 "전체 덤프"를 분리해, 빠른 실시간 질문과 IDE·에이전트의 깊은 컨텍스트 흡수 요구를 동시에 충족하는 패턴
- **Stripe**: 다른 기업에서 잘 보이지 않는 **"instructions(안내 지침)" 섹션**을 포함하는 것이 특징적. AI 도구가 Stripe를 설명할 때 어떤 식으로 말해야 하는지를 사실상 시스템 프롬프트처럼 지정해두는 방식으로, 업계에서는 "AI가 Stripe에 대해 뭐라고 말할지를 추론 시점에 직접 프로그래밍하는 것"이라고 평가. 모든 문서 페이지를 URL 끝에 `.md`만 붙이면 순수 마크다운으로도 열람 가능하게 만들어둔 것도 특징(`docs.stripe.com/[페이지].md`)
- **Vercel**: `llms.txt`(인덱스)와 `llms-full.txt`(전체 덤프)를 모두 제공하는데, 후자의 분량이 워낙 방대해 업계에서는 "40만 단어짜리 소설"이라고 표현할 정도. 문서량이 많은 플랫폼형 서비스의 모범 사례로 꼽힘
- 출처: [Mintlify Blog: Real llms.txt examples](https://www.mintlify.com/blog/real-llms-txt-examples)(2차, 문서 플랫폼 벤더), [dev.to/apideck: Stripe's llms.txt](https://dev.to/apideck/stripes-llmstxt-has-an-instructions-section-thats-a-bigger-deal-than-it-sounds-8ad)(2차), 2026.7.16 확인
- 책에서의 시사점: general_notes.md에 이미 정리된 "llms.txt 채택률 10.13%, 실제 요청 건수 미미"라는 냉정한 현실과, 위 3개 사례처럼 "제대로 만들면 이런 모습"이라는 실무 가이드를 함께 제시해 균형을 맞춘다

---

## 5. GEO의 리스크와 거버넌스 논의 (원 논문 이후의 비판적 연구)

### "Position: Generative Engine Optimization Creates Underexamined Risks..." (arXiv:2606.12439)

- **저자**: Yizhu Wen, Nan Zhang, Haohan Yuan, Xun Chen, Haopeng Zhang, Hanqing Guo
- **제출**: 2026년 5월 18일. ICML(International Conference on Machine Learning) 2026 Position Paper Track 투고 논문으로 확인됨
- **3대 리스크**:
  1. **집중된 영향력(concentrated influence)**: 이용자·퍼블리셔가 AI 답변에 어떤 근거가 어떻게 반영됐는지 이의를 제기하거나 검증하기 어려운 "낮은 이의제기 가능성(low contestability)"과, 입력값의 작은 변화만으로도 어떤 출처가 얼마나 인용되는지가 크게 흔들리는 "시스템 민감성(system sensitivity)"에서 비롯됨
  2. **드러나지 않는 상업적 영향력**: 광고·협찬 콘텐츠나 GEO로 조작된 콘텐츠가 "이것이 상업적으로 영향을 받은 콘텐츠"라는 표시 없이 AI의 근거 자료(evidence pool)와 추론 과정에 그대로 섞여 들어갈 수 있다는 문제
  3. **학계-산업 간 사각지대**: GEO 효과를 측정하는 학술 벤치마크(오프라인 실험)와 실제 배포된 상용 시스템의 작동 방식 사이에 괴리가 있다는 지적 — 즉 논문에서 측정한 효과가 실제 ChatGPT·Perplexity 등에서 그대로 재현된다는 보장이 없다는 문제의식
- **제안하는 거버넌스 방향**: 이의제기(contestability) 강화 장치, 상업적 영향에 대한 정밀한 공개(disclosure) 의무화, AI 답변에 대한 블랙박스 감사(black-box auditing)로 "실질적 영향력" 탐지, 일회성 벤치마크가 아니라 실제 노출이 시간에 따라 어떻게 지속되는지를 추적하는 "배포 정합적(deployment-aligned)" 측정 지표
- 출처: [arXiv:2606.12439](https://arxiv.org/abs/2606.12439)(1차, 이번 세션 직접 열람 실패 — 요약은 WebSearch 스니펫 기반), 2026.7.16 확인

### "Optimizing Visibility in Generative Engines: A Critical Survey of GEO (2023–2026)" (arXiv:2607.14035)

- **저자**: Olivier Martinez, 2026년 7월 15일 제출로 확인
- 2023년 11월~2026년 7월 사이 발표된 GEO 관련 연구 **45편**을 검토한 비판적 서베이
- **핵심 주장**: GEO는 단일한 "랭킹 문제"가 아니라, 검색 활성화 → 크롤링/색인 → 검색(retrieval) → 재정렬·컨텍스트 할당 → 인용 → 노출도(prominence) → 사실 흡수 → 충실도(fidelity) → 이용자 행동까지 이어지는 "확률적이고 부분적으로만 관측 가능한 파이프라인"이라는 것. 전통 SEO의 "1위에 올리면 끝"이라는 단순한 그림보다 훨씬 복잡한 시스템이라는 지적
- **선택 편향(selection bias) 우려**: 어떤 연구는 LLM이 애초에 웹 검색을 발동하지 않았거나 인용을 하나도 하지 않은 응답을 분석에서 제외하는데, 이 자체가 결과를 왜곡시킬 수 있다는 지적. 한 연구(Schulte 외, 2026)는 특정 테스트 환경에서 ChatGPT 응답의 **57.8%가 애초에 웹 검색 자체를 발동하지 않았다**고 보고 — 즉 다수의 GEO 효과 연구가 "웹 검색이 실제로 일어난 일부 사례"만을 놓고 일반화했을 가능성
- 원 GEO 논문(2311.09735)에 대한 논평: "널리 인용되는 효과 수치들은 그 논문의 실험 조건 안에서는 타당하지만, 어디까지나 해당 출처가 이미 고정된 컨텍스트 안에 존재한다는 전제 조건 위에서 나온 결과"라고 지적 — 즉 "애초에 AI가 그 페이지를 찾아내지도 못하면 어떤 GEO 전략도 소용없다"는, 이 책이 강조해온 크롤링·인덱싱의 중요성과 정확히 통하는 지적
- 출처: [arXiv:2607.14035](https://arxiv.org/html/2607.14035v1)(1차, 이번 세션 직접 열람 실패), 2026.7.16 확인

### 조작·어뷰징 관련 연구

- **"GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization" (arXiv:2605.29107)**: 원 논문의 GEO-BENCH와 이름은 비슷하지만 다른 논문. 제품 설명·메타데이터를 조작해 AI 답변 안에서의 순위를 인위적으로 끌어올리는 적대적 공격(adversarial attack)이 실제로 가능함을 보여주는 벤치마크
- 2차 보고(원출처 미확인, 책에는 신중하게 인용 필요): 마이크로소프트가 "AI로 요약하기" 링크 안에 숨겨진 적대적 프롬프트를 발견했다는 보고, OECD AI Incident Monitor에 2026년 중국에서 발생한 "GEO식 오염(poisoning)" 사례(조작된 콘텐츠로 인해 LLM이 가짜이거나 품질이 낮은 제품을 추천)가 등재됐다는 보고가 있음 — **원 출처를 직접 확인하지 못해 책에는 "이런 사례가 보고된 바 있다" 정도로만 조심스럽게 언급하고, 구체적 수치나 확정적 서술은 피할 것**
- **효과 감쇠(diminishing returns) 관찰**: 여러 사이트가 동일한 GEO 전술을 채택할수록 개별 사이트가 얻는 이득이 줄어드는 "군비 경쟁형" 역학이 있다는 관찰, 그리고 초기에 알려진 15개 휴리스틱 중 다수가 실제로는 중립이거나 부정적 효과였고 체계적으로 설계된 프롬프트/콘텐츠가 더 우수한 성과를 보였다는 보고 — 이는 "적당히 흉내만 낸 GEO 전술"의 한계를 보여주는 균형추 역할의 자료로 6장에서 활용
- 출처: [arXiv:2605.29107](https://arxiv.org/pdf/2605.29107)(1차, 직접 열람 실패), 2차 종합, 2026.7.16 확인

### 책에서의 서술 원칙 (6장 "GEO의 리스크와 한계")

1. GEO 원 논문의 발견은 유효하지만, "이 전략만 쓰면 무조건 AI가 인용해준다"는 식의 과장된 확신은 지양 — 애초에 크롤링·색인이 안 되면 GEO 자체가 무의미하다는 지적(비판적 서베이)을 명시적으로 인용
2. 거버넌스 논문(2606.12439)이 제기하는 "숨겨진 상업적 영향력", "이의제기 어려움" 같은 리스크는, 이 책의 독자(사업주)에게도 "우리 콘텐츠가 조작됐다고 오해받을 수 있다"는 실무적 경고로 연결
3. 조작·포이즈닝 관련 보고는 출처가 불확실한 것이 많아 신중하게, "~로 보고된다"는 인용 형태를 반드시 유지
4. 결론적으로 "GEO는 지금 유행하는 만능 해법이 아니라, 여전히 학계·업계가 측정 방법과 리스크를 논쟁 중인 성장기 분야"라는 균형 잡힌 톤 유지

---

## 리서치 시 남은 갭 / 후속 확인 필요 사항 (저자 참고용)

1. **WebFetch 완전 차단**: 이번 파트 리서치 세션 동안 WebFetch 도구가 arXiv를 포함한 모든 URL에서 403으로 차단됨 — 모든 논문 내용은 WebSearch의 2차 요약 스니펫에 의존했다. 최종 원고 확정 전 사람이 직접 원문(특히 arXiv:2311.09735, 2606.12439, 2607.14035)을 열람해 인용 정확도를 대조할 것을 권장
2. **9가지 전략의 정확한 퍼센트**는 2차 출처마다 불일치(위 1절 참고) — general_notes.md의 기존 수치(41%/28%/115%)를 기본으로 쓰되, 다른 전략들의 수치는 "~로 보고된다" 식으로 조심스럽게 인용
3. **Perplexity의 공식 자료 부재**: 다른 세 엔진과 달리 Perplexity 자사의 공식 기술 블로그를 확인하지 못함 — 전부 업계 역설계 정보임을 본문에 명시할 것
4. **조작/포이즈닝 관련 보고(마이크로소프트 숨은 프롬프트, OECD 사례)**는 원출처 미확인 — 책에는 신중한 인용 형태로만 짧게 언급

> **참고**: 이 파일은 `research/general_notes.md`, `research/part1_notes.md`, `research/part2_notes.md`와 함께 사용됨. 특히 general_notes.md의 GEO 원 논문 핵심 수치·llms.txt 채택률 통계는 이 파일에서 반복하지 않고 그대로 인용한다.
