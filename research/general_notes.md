# 공통 리서치 노트 (전 파트 공통 참고자료)

> 이 파일은 여러 파트에서 반복적으로 인용될 핵심 통계·연구를 모아둔다. 파트별 세부 리서치는 `part1_notes.md`, `part2_notes.md` 등에 별도 정리.

## GEO(Generative Engine Optimization) 원 논문

- **논문**: "GEO: Generative Engine Optimization" (arXiv:2311.09735, 2023.11.16 공개)
- **저자**: Pranjal Aggarwal, Vishvak Murahari, Tanmay Rajpurohit, Ashwin Kalyan, Karthik Narasimhan, Ameet Deshpande
- **소속**: Princeton University, Allen Institute for AI, Georgia Tech, IIT Delhi
- **발표**: KDD '24 (Barcelona)
- **핵심 기여**:
  - "Generative Engine Optimization"이라는 용어를 학계 최초로 명명
  - GEO-BENCH: 9개 도메인에 걸친 10,000개 쿼리 벤치마크 구축
  - 9가지 콘텐츠 전략의 가시성(visibility) 효과를 측정
  - 3대 평가지표 제안: **Impression Score**(AI 응답 내 자기 소스가 차지하는 비중, 위치 가중), **Citation Recall**(인용 가능한 콘텐츠 중 실제 인용된 비율), **Citation Precision**(인용된 것 중 정확한 비율)
- **핵심 발견**:
  - 통계/수치 추가 → 인용 가시성 **+41%**
  - 인용구(quotation) 추가 → **+28%**
  - 외부 출처 인용 → 순위가 낮았던 콘텐츠에서 **+115%** (가장 극적인 효과)
- 출처: [arXiv:2311.09735](https://arxiv.org/abs/2311.09735), [Princeton 발행 정보](https://collaborate.princeton.edu/en/publications/geo-generative-engine-optimization/), [GEO-optim GitHub](https://github.com/GEO-optim/GEO)
- 후속/관련 연구: "Position: Generative Engine Optimization Creates Underexamined Risks..." (arXiv:2606.12439, GEO의 거버넌스·리스크 논의), "IF-GEO: Conflict-Aware Instruction Fusion for Multi-Query GEO" (arXiv:2601.13938) — Part 3, Part 6(미래 전망)에서 인용

## AI 검색 시장 현황 (2026년 기준)

- Google AI Overviews: 2026년 2월 기준 추적 쿼리의 **약 48%**에 노출 (2025년 2월 약 31%에서 증가), 3~4월엔 48~60%, 전 세계 월간 이용자 20억 명 이상
- Google AI Mode: 2025년 12월 기준 7,500만 사용자 → 2026년 5월 기준 **월간활성이용자(MAU) 10억 명 돌파** (출시 1년 만에), 분기마다 쿼리량 2배 이상 성장
- 전체 검색엔진 시장에서 Google은 여전히 **90.02%** (2026년 4월, StatCounter, 전 기기 기준) — AI Overviews 도입 이후 1년이 지나도 90%대 유지
- AI 검색(챗봇형) 시장 점유율(2026년 1월 기준): **ChatGPT 60.7%**, Google Gemini 15.0%, Microsoft Copilot 13.2%
- AI 지원 검색이 전체 글로벌 검색 활동의 **56%**에 달한다는 추정도 존재 (집계 방식에 따라 편차 큼 — 책에서는 "출처마다 다르지만 절반 안팎"으로 보수적으로 서술)
- AI Overviews 노출 쿼리의 오가닉 CTR: 최대 **-61%** 하락 사례, 이후 회복 신호로 CTR +2.4%p, 노출수(impressions) +49% 보고
- 출처: [digitalapplied.com](https://www.digitalapplied.com/blog/ai-search-engine-statistics-2026-market-share), [thestacc.com](https://thestacc.com/blog/google-ai-overview-statistics/), [sqmagazine.co.uk](https://sqmagazine.co.uk/google-search-statistics/), [sedestral.com](https://sedestral.com/en/blog/ai-search-market-share-2026)
- ⚠️ 주의: 이런 통계 사이트들은 SEO 마케팅 목적의 2차 집계 자료라 수치가 자주 갱신/수정된다. 책에는 "2026년 상반기 기준"이라고 명시하고, 출처를 각주로 남겨 독자가 최신 수치를 직접 확인하도록 안내.

## llms.txt / AI 크롤러

- **llms.txt**: Jeremy Howard가 2024년 제안한 비공식 표준. 사이트 루트에 두는 마크다운 파일로, LLM에게 "가장 중요한 콘텐츠가 어디 있는지" 안내. robots.txt는 접근 허용/차단을 다루고, llms.txt는 "탐색 안내"를 다룬다는 점에서 성격이 다름
- 채택 기업: Anthropic, Vercel, Hugging Face, Stripe, Mintlify 등
- **채택률**: SE Ranking이 30만 개 도메인을 조사한 결과 **10.13%**만 llms.txt 보유. 90일간 5억 건 이상의 AI 봇 방문 중 llms.txt를 직접 요청한 건 408건에 불과 — 사실상 미미한 수준
- **구글의 입장**: 2025년 7월 Gary Illyes가 "구글은 llms.txt를 지원하지 않고, 지원할 계획도 없다"고 공식 언급. John Mueller는 예전에 신뢰도를 잃은 keywords 메타 태그에 비유
- 주요 AI 크롤러(2026년 기준): GPTBot(학습용)/OAI-SearchBot(검색용) — OpenAI, ClaudeBot(학습용)/Claude-SearchBot(검색용) — Anthropic, PerplexityBot, Google-Extended, Applebot-Extended, Bytespider 등 — **학습용 봇과 검색/인용용 봇이 분리**되어 있다는 점이 실무적으로 중요 (robots.txt 설정 시 둘을 구분해야 함)
- 출처: [limy.ai](https://limy.ai/blog/llms.txt-in-2026-the-full-guide), [digitalapplied.com AI crawler matrix](https://www.digitalapplied.com/blog/ai-crawler-access-control-2026-robots-llms-txt-decision-matrix), [captaindns.com](https://www.captaindns.com/en/blog/ai-crawlers-redirects-handling-gptbot-claudebot-perplexitybot)
- 책에서의 시사점: "llms.txt를 무조건 만들라"는 국내 일부 콘텐츠의 조언은 과장됨 — 실제로는 (1) robots.txt로 AI 크롤러 접근을 의도적으로 설계하는 것이 우선이고, (2) llms.txt는 "해두면 손해 없지만 확실한 효과는 미검증"인 보조 수단으로 균형 있게 서술 (Part 3, Part 5 체크리스트에 반영)

## 네이버 / 국내 AI 검색 현황 (2026년 기준)

- 네이버는 2025년 3월 27일 자체 AI 모델 **하이퍼클로바X** 기반 **'AI 브리핑'**을 검색에 도입 — 검색어 요약 답변 + 출처 제시 + 개인화 추천
- 2026년 4월부터 베타였던 대화형 검색 **'AI탭'**이 6월 정식 출시, 동시에 **차세대 하이퍼클로바X** 모델 적용
- **'네이버 메이트'** 펠로우십: 창작자의 AI 브리핑 인용 수에 따라 1인당 30만 원~1,000만 원, 총 200억 원 규모 활동비 지원 — "네이버판 GEO 인센티브"로 볼 수 있음 (Part 4에서 비중 있게 다룰 소재)
- **CLOVA X** (범용 대화형 챗봇 서비스)는 2026년 4월 9일부로 서비스 종료 — AI 브리핑/AI탭 등 검색 통합형으로 리소스 집중하는 전략 전환으로 해석 가능
- 출처: [AI타임스](https://www.aitimes.com/news/articleView.html?idxno=211020), [센티브](https://www.sentv.co.kr/article/view/sentv202603050087), [아세안익스프레스](https://www.aseanexpress.co.kr/news/article.html?no=11623)
- 책에서의 시사점: 한국은 "구글 SEO"와 "네이버 AI 브리핑 GEO"라는 **이중 최적화**가 필요한 특수 시장이라는 점이 Part 4의 핵심 논지가 됨. 미국은 Google/ChatGPT/Perplexity 구도, 한국은 여기에 네이버라는 독자 생태계가 하나 더 추가되는 구조.

## 리서치 시 유의사항 (집필 전체에 적용)

1. 통계 수치는 출처와 "기준 시점"을 반드시 본문/각주에 명시 (AI 검색 관련 수치는 변동이 매우 빠름)
2. 2차 집계 블로그(예: SEO 마케팅 회사 블로그) 수치는 "~로 보고된다", "~라는 추정이 있다"는 식으로 단정 대신 인용 형태로 서술
3. 학술 논문(GEO 원 논문 등)은 가능한 한 정확히 인용하고 arXiv 번호를 함께 표기
4. 구글의 공식 입장(Gary Illyes, John Mueller 발언 등)과 업계 추측을 명확히 구분해서 서술 — 저자의 "논문/근거 기반" 포지셔닝과 직결되는 부분
