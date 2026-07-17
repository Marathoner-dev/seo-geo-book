# Part 6 리서치 노트 — 미래 전망과 결론 (+ 부록 참고자료)

## 1. 예측이 얼마나 잘 맞았는가: Gartner "25% 검색량 감소" 사례로 보는 예측의 신뢰도

- **원 예측**: Gartner는 2024년 2월 19일 보도자료에서 "AI 챗봇과 가상 비서의 부상으로 2026년까지 전통적 검색엔진 트래픽이 25% 감소할 것"이라 예측. 담당 애널리스트 Alan Antin(Gartner VP Analyst)은 "생성형 AI 솔루션이 기존 검색엔진에서 처리되던 질의를 대체하는 '답변 엔진'이 되고 있다"고 언급.
  - 출처: [Gartner 보도자료(2024.2.19)](https://www.gartner.com/en/newsroom/press-releases/2024-02-19-gartner-predicts-search-engine-volume-will-drop-25-percent-by-2026-due-to-ai-chatbots-and-other-virtual-agents)
- **2026년 중반 현재 실제 결과**: 예측은 빗나갔다는 평가가 지배적. StatCounter 기준 구글은 2026년 6월 전 세계 검색엔진 시장의 **91.27%**를 유지(2026년 4월 기준 90.02%, 1년 전과 큰 차이 없음). "25% 감소"는 실현되지 않음.
  - 원인으로 거론되는 것들: (1) AI 챗봇 질의 처리 비용이 전통 검색 질의보다 약 10배 높아 무제한 대체가 경제적으로 어려움, (2) 구글이 AI Overviews를 자사 검색 결과 안에 통합해 이용자를 자사 생태계 안에 붙잡아둠(스탠드얼론 챗봇으로의 이탈을 상당 부분 차단)
  - 출처: [futurefactors.ai 리뷰](https://futurefactors.ai/gartner-search-traffic-drop-prediction-2026-reality/), [Search Engine Journal 비판(2024, 발표 직후)](https://www.searchenginejournal.com/why-prediction-of-25-search-volume-drop-due-to-chatbots-fails-scrutiny/511270/)
- **후속 예측(Gartner, 2026년 상반기 자료 기준 재인용)**: "2028년까지 오가닉 검색 트래픽이 50% 감소, LLM 기반 검색이 30~50%+ 점유율 확보"라는 더 공격적인 예측도 업계에 유통 중이나, 이는 2차 자료(마케팅 블로그)를 통해 재인용되는 수치로 1차 출처(Gartner 원문 보고서) 확인이 어려워 책에서는 "~로 알려져 있다" 수준으로만 조심스럽게 언급하고, 대신 2024년 예측이 빗나간 사례를 주된 근거로 사용.
  - 이 책의 스탠스: "예측 자체가 틀렸다"를 조롱하기 위해서가 아니라, "AI 검색 전환은 업계 예측보다 훨씬 느리고 복잡하게 진행되고 있다"는, 서문부터 강조해온 "카더라와 근거 구분" 원칙을 예측·전망 챕터에도 그대로 적용하기 위한 사례로 사용.

## 2. 실제 트래픽 데이터로 보는 2026년 중반 현황 — 과장과 현실의 간극

- **제로클릭 검색 비율 상승은 사실**: SparkToro(Rand Fishkin)가 Similarweb 데이터를 분석해 2026년 6월 8일 발표한 자료에 따르면, 2026년 1~4월 기준 구글 검색의 **68.01%가 클릭 없이 종료**(zero-click). 2024년 미국 기준 60.45%에서 상승. 미국 구글 검색 1,000건당 오픈 웹으로 연결되는 클릭은 276건에 불과하다고 보고.
  - 출처: [SparkToro 블로그(2026.6.8)](https://sparktoro.com/blog/in-2026-less-than-one-third-of-google-searches-still-send-a-click/)
- **하지만 AI 엔진으로의 "트래픽 이동"은 아직 미미**: Cloudflare Radar의 리퍼럴 트래픽 데이터(2026년 5월 기준)는 "효과적으로 평평(flat)"하다고 보고됨. AI 검색(ChatGPT·Perplexity·Gemini·Claude 계열)이 보내는 리퍼럴 트래픽은 2026년 3월 기준 전체 방문의 **0.9%**로, 1년 전(0.18%) 대비 5배 성장했지만 절대 규모는 여전히 미미.
  - 해석: "제로클릭 검색"이 늘어나는 것은 사실이지만, 그 원인은 주로 AI Overviews처럼 **구글 검색 결과 페이지 내부**에서 답이 즉시 제공되기 때문이지, 이용자들이 구글을 떠나 ChatGPT 등으로 대거 이동했기 때문은 아님. 두 현상(제로클릭 증가 vs AI 챗봇으로의 대이동)을 혼동하지 않는 것이 중요.
  - 출처: [jayclair.com 분석](https://www.jayclair.com/blog/ai-search-in-2026/), [technologychecker.io 시장점유율(2026.7)](https://technologychecker.io/blog/search-engine-market-share)
- **퍼블리셔 체감은 업종·매체별로 극과 극**: Condé Nast CEO Roger Lynch는 AI Overviews를 "검색 트래픽에 대한 사망 선고(death blow)"라 표현하며 구글 리퍼럴이 한때 대다수였던 데서 약 25% 수준까지 떨어졌다고 언급. 반면 Daily Mail의 SEO 담당 이사 Carly Steven은 "AI Overviews 도입이 자사에는 큰 영향을 주지 않았다"고 밝힘. 미국 구글 검색 리퍼럴 트래픽은 2025년 11월 기준 전년 대비 -38%라는 집계도 존재.
  - 이 책에서의 시사점: "모든 업종이 동일하게 타격받는 것은 아니다"— 콘텐츠 유형(속보성 뉴스 vs 상품·서비스 정보), 브랜드 인지도, 검색 의도(정보성 vs 거래성)에 따라 영향이 크게 갈린다는 균형 잡힌 서술 필요.
  - 출처: [Digiday](https://digiday.com/media/how-publishers-are-modeling-and-mitigating-a-future-with-significantly-less-google-search-traffic/)

## 3. 구글의 공식 입장 변화 — "AEO·GEO는 SEO의 확장이다" (2026년 5월)

- 2026년 5월 15일, 구글 Search Central 블로그가 생성형 AI 기능(AI Overviews, AI Mode) 최적화를 다루는 **최초의 통합 가이드**("Optimizing your website for generative AI features on Google Search")를 발행. Google Search Relations 팀의 John Mueller가 발표를 주도.
- **핵심 메시지**: "AI 검색을 위한 별도의 전략은 없다. AEO(Answer Engine Optimization)·GEO는 AI 표면에 적용된 기초 SEO일 뿐이다." 구글은 기존 SEO 기초·크롤링과 색인·랭킹과 검색 노출 섹션과 나란히 이 가이드를 배치해, AI 최적화를 "별개의 신생 분야"가 아니라 "기존 관행의 연장"으로 프레이밍.
- 가이드가 다루는 5개 영역: (1) 고유하고 비상품화된(non-commodity) 콘텐츠의 중요성, (2) 로컬·쇼핑·이미지·동영상 콘텐츠 관련 가이드, (3) AEO·GEO에 대한 흔한 오해 반박, (4) AI 에이전트 관련 초기 가이드, (5) 전통적 SEO 모범 사례가 AI 검색 노출에도 여전히 기초가 되는 이유.
- **명시적으로 "무시해도 된다"고 밝힌 전술**: llms.txt 파일, 콘텐츠 청킹(chunking), AI 전용 별도 스키마나 마크다운 버전 페이지. (Part 3 5장·`research/general_notes.md`에서 다룬 llms.txt 회의론과 같은 결.)
- Gary Illyes도 별도로 "AI Overviews 노출을 위해 'AEO·GEO'라는 새로운 알파벳 수프 용어를 좇지 말고 정상적인 SEO 관행을 따르라"고 언급. 링크는 "지난 한동안 상위 3대 랭킹 요소였던 적이 없으며, 페이지 랭킹에 필요한 링크 수는 매우 적다"고도 발언(정확한 발언 시점은 2차 자료 인용이라 "~라고 전해진다" 수준으로 서술).
- 출처: [Google Search Central 블로그(2026.5)](https://developers.google.com/search/blog/2026/05/a-new-resource-for-optimizing), [ppc.land 요약](https://ppc.land/googles-new-guide-for-ai-search-what-seo-really-needs-now/), [Semrush 요약](https://www.semrush.com/blog/google-publishes-generative-ai-search-guide/)
- **이 책에서의 의미**: Part 1~5 전체를 관통해온 주장 — "GEO는 SEO를 대체하는 별개의 마법이 아니라 그 위에 얹히는 확장"이라는 이 책의 핵심 논지를, 2026년 5월 구글이 공식 문서로 사실상 추인한 셈. Part 6 결론 챕터에서 이 문서를 "이 책의 주장에 대한 가장 강력한 뒷받침 사례"로 인용.

## 4. 에이전틱 브라우저·AI 쇼핑 에이전트 — 다음 3~5년의 변수

- **OpenAI Atlas**: 2025년 10월 출시. "Agent Mode"로 다단계 작업을 자율 수행. 2026년 6월 기준 macOS 전용, Windows 빌드는 아직 없음.
- **Perplexity Comet**: 2025년 7월 데스크톱 출시 → 2025년 11월 안드로이드 → 2026년 3월 iOS까지 전 플랫폼 롤아웃 완료. 2026년 3월 유료 장벽을 없애고 전 플랫폼 무료 전환(사이드바 어시스턴트·탭 간 추론·에이전트 모드 포함) — "완전 에이전틱 AI 브라우저 중 유일하게 전 플랫폼 무료"로 포지셔닝.
- **구글 Project Mariner**: 2024년 12월 실험적 공개(Gemini 2.0 기반 브라우저 사용 에이전트) → 2026년 5월 독립 제품으로서는 단종, 기술은 다른 구글 제품에 흡수된 것으로 알려짐.
- **쇼핑·거래 자동화와 법적 쟁점**: Comet은 상품 비교, 폼 작성, 기본적인 거래 완료까지 수행 가능. 2026년 1월 아마존이 Perplexity를 상대로 제기한 소송은 "에이전틱 브라우징(자동화 쇼핑 에이전트)"에 대한 첫 본격적인 법적 시험대로 평가됨.
- 출처: [nohacks.co 에이전틱 브라우저 랜드스케이프](https://nohacks.co/blog/agentic-browser-landscape-2026), [humansecurity.com 비교](https://www.humansecurity.com/learn/blog/chatgpt-atlas-vs-perplexity-comet-agentic-browsers/)
- **이 책에서의 시사점**: SEO가 "10개의 파란 링크"를 최적화하고, GEO가 "AI 답변의 인용"을 최적화했다면, 에이전틱 브라우징 시대에는 "AI 에이전트가 우리 사이트에서 실제로 거래(구매·예약·문의)를 완료할 수 있는가"라는 세 번째 최적화 축이 부상할 가능성. 다만 2026년 중반 현재 이는 초기 단계이며, 각 사이트가 지금 당장 무엇을 해야 하는지에 대한 구체적 베스트 프랙티스는 아직 업계 표준으로 정립되지 않음 — 그래서 "확정된 조언"이 아니라 "지켜봐야 할 변수"로 서술.

## 5. GEO 거버넌스·리스크 논의 — Part 3에서 다룬 내용의 미래 전망 버전

- Part 3 6장에서 이미 상세히 다룬 논문 "Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots"(arXiv:2606.12439, 2026년 5월 18일 제출, Yizhu Wen 외)의 3대 리스크(집중된 영향력, 드러나지 않는 상업적 영향력, 학계-산업 간극)를 Part 6에서는 짧게 재소환하고, "이 논쟁이 향후 3~5년 규제·플랫폼 정책에 어떻게 반영될 수 있는가"로 확장.
- **플랫폼 집중 우려의 큰 그림**: 2025년 9월 Mehta 판사의 구글 반독점 판결은 구글의 Gemini 앱과 AI 서비스까지 명시적으로 포괄 — "이미 존재하는 독점을 다루는 것을 넘어, 신흥 시장에서의 독점 재현을 막는" 판례로 해석되며, 향후 AI 검색·에이전트 시장에도 유사한 반독점 논리가 적용될 가능성이 거론됨. 동시에 AI 챗봇 시장 자체는 아직 유동적(미국 일간 사용자 기준 ChatGPT 점유율이 2025년 1월 69.1%에서 2026년 1월 45.3%로 하락, Gemini는 14.7%→25.1%, Grok은 1.6%→15.2%로 상승) — "이미 고착된 독점 구도"로 단정하기엔 이른 상태.
- 출처: [Network Law Review](https://www.networklawreview.org/ai-agents-network-effects/), [Public Knowledge](https://publicknowledge.org/the-google-search-remedies-are-already-failing-how-weak-antitrust-relief-handed-google-an-ai-advantage/)
- **이 책에서의 톤**: 규제·반독점 이슈는 사업주 실무와 직결되지 않으므로 깊이 다루지 않되, "AI 검색 생태계가 소수 플랫폼에 집중될 위험을 업계와 학계, 규제기관이 동시에 주시하고 있다"는 큰 그림만 짚고 지나가는 정도로 서술(Part 6 1장 마지막 부분).

## 6. 부록(용어집·참고문헌) 작성을 위한 정리 메모

- 부록은 새 리서치보다는 Part 1~6과 research 폴더 전체에서 이미 등장한 용어·출처를 정리하는 성격. 아래는 용어집에 포함할 핵심 용어 초안(가나다순은 매뉴스크립트 작성 시 별도 배열):
  - SEO, GEO, AEO, RAG, LLM, 임베딩(embedding), 크롤링/인덱싱, PageRank, E-E-A-T, Core Web Vitals(LCP/INP/CLS), 구조화 데이터(Schema.org), robots.txt, llms.txt, AI Overviews, AI Mode, 제로클릭(zero-click), Impression Score/Citation Recall/Citation Precision(GEO 3대 지표), 하이퍼클로바X, AI 브리핑, AI탭, C-Rank/D.I.A(네이버), 백링크, 링크팜/링크 스킴, 클로킹(cloaking), 키워드 스터핑, 에이전틱 브라우징(agentic browsing)
- 참고문헌 목록은 research/general_notes.md·part1~6_notes.md에 흩어진 출처(URL)를 한 곳에 모으는 방식으로 구성. arXiv 논문은 번호 병기.
- 체크리스트 요약본은 Part 5의 자가진단 10개 항목 + 로드맵 3구간 표 + 도구 표를 한 장으로 압축하는 성격 — 새 리서치 불필요, 기존 Part 5 내용 재구성.

## 리서치 시 유의사항 (Part 6 관련 추가 유의점)

1. "몇 년 뒤 검색이 어떻게 변할 것인가"에 대한 예측은 업계에서 가장 과장되기 쉬운 영역. Gartner 25% 예측 사례처럼 "예측이 발표될 당시의 화제성"과 "실제로 검증된 결과"를 반드시 구분해서 서술.
2. Cloudflare Radar·Similarweb 같은 3자 트래픽 분석 데이터도 완벽한 전수조사가 아니라 표본 기반 추정치이므로, 수치 자체보다 "방향성"(AI 리퍼럴이 늘고는 있지만 아직 개별 수치는 작다)에 무게를 두고 서술.
3. 구글의 2026년 5월 가이드는 1차 출처(developers.google.com)가 직접 접근이 막혀 있어 2차 요약 기사(Semrush, ppc.land 등) 교차 확인으로 정리 — 가능하면 독자에게 원문 링크를 안내하되, 세부 문구는 2차 인용임을 감안해 과도하게 직접 인용하지 않음.
</content>
