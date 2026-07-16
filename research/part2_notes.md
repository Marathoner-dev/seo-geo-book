# Part 2 리서치 노트 — 미국 중심 최신 SEO 기술 동향

> 이 파일은 Part 2의 6개 장에 대응하는 리서치를 정리한다. 공통 통계는 `research/general_notes.md`, Part 1 관련 역사는 `research/part1_notes.md` 참고.

## 1장. 구글 알고리즘 업데이트의 역사

### 판다(Panda) — 2011.2.23
- 정식 롤아웃: 2011.2.23(미국), 업계에 알려진 건 2.24. 담당 엔지니어 이름을 따서 "Panda"로 명명(초기엔 Danny Sullivan이 "Farmer" 업데이트로 지칭했다가 Wired 보도로 Panda라는 이름이 알려짐).
- 타깃: 콘텐츠 팜(content farm), 낮은 가치의 중복·저품질 콘텐츠. 구글 공식 표현: "다른 사이트를 베끼거나 이용자에게 별 도움이 안 되는 저가치 사이트의 순위를 낮추고, 독자적 콘텐츠·심층 리포트·통찰 있는 분석을 담은 사이트를 우대"
- 규모: 미국 검색어의 **11.8%**에 영향(구글 공식 발표) — 구글 역사상 가장 큰 업데이트 중 하나
- **사례: 디맨드 미디어(Demand Media)/eHow**: 2011년 1월 기준 기업가치 10억 달러였던 콘텐츠 팜 디맨드 미디어. 업데이트 이후 eHow.com은 Sistrix 가시성 지수 기준 **66% 하락**(다른 집계로는 42% 하락 보고), Hitwise 데이터 기준 디맨드 미디어 전체 사이트로의 구글발 트래픽이 1~4월 사이 약 **40% 감소**(eHow 자체는 29% 감소). 디맨드 미디어 주가는 업데이트 후 2주 만에 **38% 하락**, 이후 분기 640만 달러 손실 보고. 회사 측은 외부 집계가 "과장됐다"고 반박했으나 "검색엔진 알고리즘 변화가 eHow.com 등 일부 사이트의 검색 트래픽에 부정적 영향을 미쳤다"는 점은 인정.
- 출처: [Search Engine Land — Panda 회고](https://searchengineland.com/google-panda-update-guide-381104), [Search Engine Land — eHow 관련](https://searchengineland.com/google-lowers-boom-on-ehow-com-73327), [Search Engine Watch — eHow 가시성 42% 감소](https://www.searchenginewatch.com/2011/05/04/panda-aftermath-ehow-loses-42-of-google-search-visibility-report/), [Search Engine Journal — Panda 가이드](https://www.searchenginejournal.com/google-algorithm-history/panda-update/)
- ⚠️ eHow의 구체적 하락 수치(66%/42%/29%)와 디맨드 미디어 주가 하락(38%)은 Sistrix·Hitwise 등 제3자 분석 도구 기반으로, 구글이 직접 확인한 수치는 아님 — "~로 보고된다"로 서술.

### 펭귄(Penguin) — 2012.4.24
- 구글 공식 블로그 "Another step to reward high-quality sites"로 발표(2012.4.24).
- 타깃: 웹마스터 가이드라인을 위반하는 인위적 링크 조작(링크 구매, 링크 네트워크, 과도한 앵커 텍스트 최적화) — "링크 스킴".
- 규모(구글 공식): 영어 검색어의 **약 3.1%**, 독일어·중국어·아랍어 검색어의 약 3%, 스팸이 심한 언어(폴란드어 등)는 최대 5%에 영향. 후속 업데이트 Penguin 1.1(2012.5.25)은 맷 커츠에 따르면 영어 검색의 0.1% 미만에 영향.
- 2016년 9월부터는 별도 주기적 업데이트가 아니라 코어 알고리즘의 실시간 구성 요소로 통합됨.
- 사례: JC Penney 링크 스킴 사건(Part 1, 2장 참고)이 2012년 Penguin 출시의 직접적 배경 중 하나. Overstock.com도 2011년 .edu 사이트와의 링크 스킴으로 페널티(엄밀히는 Penguin 이전이지만 같은 계열의 단속).
- 출처: [Google Search Central Blog(2012.4.24)](https://developers.google.com/search/blog/2012/04/another-step-to-reward-high-quality), [Google Search Central — "Penguin이 코어 알고리즘의 일부가 되다"(2016)](https://developers.google.com/search/blog/2016/09/penguin-is-now-part-of-our-core)

### 허밍버드(Hummingbird) — 2013.8.22
- 조용히 롤아웃: 2013.8.22. 공식 발표는 2013.9.26(구글 검색 15주년 행사).
- 의의: 패치가 아니라 알고리즘 전면 재작성. 키워드 그대로의 매칭에서 검색어 뒤에 숨은 "의미(semantic search)"를 이해하는 방향으로 전환. 당시 구글 부사장 아미트 싱할은 "2001년 이후 가장 큰 변화"라고 언급.
- 출처: [Search Engine Journal — Hummingbird](https://www.searchenginejournal.com/google-algorithm-history/hummingbird-update/)

### BERT — 2019.10.25
- 구글 공식 블로그 "Understanding searches better than ever before"(2019.10.25)로 발표.
- 내용: 트랜스포머 기반 자연어 이해 모델(BERT)을 검색에 적용 — 전치사, 문맥, 대화체 장문 검색어를 "단어 뭉치"가 아니라 문장으로 이해.
- 구글 공식 발표 수치: 출시 시점 미국 영어 검색의 **"10개 중 1개(1 in 10)"**에 영향, 이후 영어 검색 대부분과 70개 이상 언어로 확대.
- 출처: [Google 공식 블로그(2019.10.25)](https://blog.google/products-and-platforms/products/search/search-language-understanding-bert/)

### 헬프풀 콘텐츠 업데이트(Helpful Content Update) — 2022.8 → 2024.3 코어 시스템 통합
- 출시: 2022.8.18 주간부터 롤아웃 시작(구글 발표 기준 "그 다음 주"), 완료까지 최대 2주.
- 타깃: "사람을 위해서가 아니라 검색엔진을 위해 쓰인 콘텐츠"를 가려내는 사이트 단위(site-wide) 신호. "사람 우선(people-first)" 콘텐츠를 "검색엔진 우선" 콘텐츠보다 우대.
- 출처: [Google Search Central Blog(2022.8)](https://developers.google.com/search/blog/2022/08/helpful-content-update)
- **코어 시스템 통합**: 2024.3.5, "2024년 3월 코어 업데이트 + 스팸 업데이트"를 통해 헬프풀 콘텐츠 시스템이 별도 분류기에서 **구글 코어 랭킹 시스템의 일부로 통합**됨. 롤아웃 45일 소요, 2024.4.19 완료 — 구글 역대 가장 복잡한 코어 업데이트 중 하나로 평가.
- 출처: [Google 공식 블로그(2024.3)](https://blog.google/products-and-platforms/products/search/google-search-update-march-2024/)
- ⚠️ **"40% 감소" 수치**: 2024년 3월 발표에서 구글은 이 업데이트로 검색 결과 내 저품질·비독창적 콘텐츠가 **약 40% 감소할 것으로 예상**한다고 밝힘. 이는 구글 공식 블로그(blog.google)에서 나온 수치이지만, 사전 테스트 기반의 **예측치**이지 사후에 독립적으로 검증된 수치가 아님 — 책에는 "구글이 자체 예측한 수치(~40%)로 발표됨"이라고 명시.

### 사례: 하우스프레시(HouseFresh)의 헬프풀 콘텐츠 업데이트 타격과 회복
- 독립 가전 리뷰 매체 HouseFresh는 2023년 9월 헬프풀 콘텐츠 업데이트 이후 구글 트래픽의 약 95%를 잃었다고 공개(일 방문자 약 4,000명 → 약 200명). 창업자 Gisele Navarro가 블로그에 상세 기록.
- 이후 약 2년간 사이트 개선, 유튜브 채널 확장, Linus Tech Tips와의 협업 등을 거쳐 2025년 10월 11일경 트래픽이 눈에 띄게 회복됐다고 보고됨. 다만 가시성 회복 이후에도 클릭 자체는 계속 감소 추세였다고 언급(제로클릭 현상과 연결, 6장 참고).
- 출처: [HouseFresh — "How Google decimated HouseFresh"](https://housefresh.com/how-google-decimated-housefresh/), [HouseFresh — "David vs Digital Goliaths"](https://housefresh.com/david-vs-digital-goliaths/), [ppc.land — 회복 보도](https://ppc.land/housefresh-achieves-notable-traffic-recovery-after-google-algorithm-impacts-2/)

### 2023~2026년 코어 업데이트 연표

| 업데이트 | 시기 | 비고 |
|---|---|---|
| 2024년 3월 코어+스팸 업데이트 | 발표 3.5, 완료 4.19(45일) | 헬프풀 콘텐츠 시스템 통합, "40%" 예측치 |
| 2024년 8월 코어 업데이트 | 약 8.15 발표 | 소규모·독립 사이트의 독창적 콘텐츠 노출 확대 목표(3월 업데이트 이후 크리에이터 피드백에 대한 대응) |
| 2024년 11월 코어 업데이트 | 11.11 시작 ~ 12.5 완료(24일) | |
| 2024년 12월 코어 업데이트 | 12.12 시작 ~ 12.18 완료(6일) | |
| 2024년 12월 스팸 업데이트 | 12.19~12.26 | 2024년 세 번째 스팸 업데이트, 대량 저가치 콘텐츠·AI 콘텐츠·도어웨이 페이지 타깃 |
| 2025년 3월 코어 업데이트 | 3.13 시작 ~ 3.27 완료 | |
| 2025년 6월 코어 업데이트 | 6.30 시작 ~ 7.17 완료(약 16일) | |
| 2025년 10월 스팸 업데이트 | 10월 | 대규모 콘텐츠 남용(scaled content abuse) 타깃 |
| 2025년 12월 코어 업데이트 | 12.11 시작 ~ 12.29 완료(18일) | 2025년 세 번째 코어 업데이트 |
| **2026년 2월 Discover 코어 업데이트** | 약 2.5 시작 ~ 2.27 완료(약 22일) | 구글 최초로 **Discover 전용** 코어 업데이트(검색 자체가 아님). 목표: 이용자 소재 국가 기준 로컬 관련 콘텐츠 확대, 선정적 콘텐츠·낚시성 제목 축소, 주제 전문성 있는 사이트의 심층·시의성 콘텐츠 노출 확대. 미국 영어권 우선 적용 후 순차 확대 |
| **2026년 3월 코어 업데이트** | 약 3.27 시작 ~ 4.8 완료(약 12일) | 변동성 매우 큼(업계 보고 기준 상위 3위 결과의 약 80% 변동 — 구글 공식 수치 아님, "~로 보고된다"). SEO 업계는 UGC·수집형 콘텐츠보다 권위 있는 1차·정부 출처를 우대하는 "정보 이득(Information Gain)" 신호 강화로 해석 |
| 2026년 5월 스팸 업데이트+코어 업데이트 | 3월과 거의 동시 진행 | 업계에서 "2026년 상반기 중 SEO팀에게 가장 힘들었던 시기"로 평가됨(업계 코멘터리, 구글 공식 언급 아님) |
| **2026년 5월 코어 업데이트**(최신) | 5.21 시작 ~ 6.2 완료(12일 미만) | 2026년 두 번째 코어 업데이트. 구글 공식 설명: "모든 유형의 사이트에서 관련성 높고 만족스러운 콘텐츠를 더 잘 노출하기 위한 정기 업데이트" |

- 출처: [Google Search Central — Discover 코어 업데이트(2026.2)](https://developers.google.com/search/blog/2026/02/discover-core-update), [Search Engine Land — 2026년 3월 코어 업데이트](https://searchengineland.com/march-2026-google-core-update-what-changed-474397), [Search Engine Land — 2026년 5월 코어 업데이트 완료](https://searchengineland.com/google-may-2026-core-update-rollout-is-now-complete-479119), [Search Engine Journal — 2025년 12월 코어 업데이트](https://www.searchenginejournal.com/google-releases-december-2025-core-update/563134/)
- ⚠️ 집필 시점(2026년 7월) 기준, 이후 6~7월 사이 새 코어 업데이트는 이번 리서치에서 확인되지 않음. 구글이 연 3~4회 코어 업데이트를 진행하는 패턴을 고려하면 출간 전 최신 업데이트를 한 번 더 확인 권장.
- ⚠️ 각 업데이트의 정확한 롤아웃 시작/종료일은 대부분 Search Engine Land·Search Engine Journal 같은 업계 전문 매체 추적 기준이며, 구글 자체 상태 대시보드가 아닌 경우도 있음(다만 이 두 매체는 SEO 업계에서 신뢰도 높은 전문지로 통용됨).

---

## 2장. E-E-A-T: 경험·전문성·권위성·신뢰성

### 기원
- E-A-T(경험 이전 버전) 개념은 구글의 **검색품질평가 가이드라인(Search Quality Rater Guidelines, SQRG)**에 **2013~2014년경** 도입(2차 자료마다 2013년/2014년 3월로 엇갈려 언급 — 책에서는 "2013~2014년경"으로 서술). 이 문서는 사람 품질 평가자들이 검색 결과 품질을 채점해 구글의 알고리즘 테스트에 참고 자료로 쓰도록 만든 것으로, **알고리즘 자체가 아니라 알고리즘을 검증하는 인간 평가용 가이드라인**이라는 점이 중요. 평가자 개개인의 점수가 특정 페이지의 순위를 직접 좌우하지 않음.
- 이 가이드라인 전체 버전은 **2015년 11월**부터 일반에 공개됨(그 전에는 요약본·부분본만 공개).
- 현재 가이드라인은 `guidelines.raterhub.com`(구글이 직접 운영하는 평가자 가이드라인 호스팅 도메인)에서 정기 개정판으로 공개되며, 확인된 최신판 표기는 "2025년 9월 11일자 General Guidelines".
- 출처: 다수의 2차 자료 교차 확인(SQRG 자체는 정기 개정되는 문서라 구글 공식 페이지에서 최신판 확인 필요)

### "경험(Experience)" 추가 — 2022년 12월 15일
- 기존 E-A-T(전문성·권위성·신뢰성)에 **"경험(Experience)"**을 추가해 E-E-A-T로 확장한 시점은 **2022년 12월 15일**, 구글 공식 블로그 "Our latest update to the quality rater guidelines: E-A-T gets an extra E for Experience"를 통해 발표.
- 취지: 새로 추가된 평가 질문은 "이 콘텐츠가 실제 사용 경험, 방문 경험, 혹은 직접 겪은 일을 전달하는 등 어느 정도의 경험을 바탕으로 만들어졌음을 보여주는가"였음. 구글이 든 예시: "세금 신고 정보라면 회계 전문가가 만든 콘텐츠를 원하지만, 세금 신고 소프트웨어 리뷰라면 실제로 여러 서비스를 써본 사람들의 포럼 논의를 더 선호할 수 있다."
- 같은 2022년 12월 개정에는 "니즈 충족(Needs Met)" 척도 단순화, 숏폼 비디오·포럼/커뮤니티 페이지 평가 지침 추가 등도 함께 포함됨.
- 구글은 이 발표문 자체에서도 "가이드라인은 다양한 검색 랭킹 시스템의 성능을 평가하는 데 쓰이며, 랭킹에 직접 영향을 주지 않는다"는 취지를 명시 — 즉 발표 시점부터 이미 "평가 도구이지 랭킹 알고리즘이 아니다"라는 입장이었음.
- 출처: [Google Search Central Blog(2022.12.15)](https://developers.google.com/search/blog/2022/12/google-raters-guidelines-e-e-a-t), [Search Engine Land 정리](https://searchengineland.com/google-search-quality-rater-guidelines-changes-december-2022-390350)

### 각 요소의 의미
- **경험(Experience)**: 주제에 대한 실제 1차적 경험이 있는가(예: 실사용 후기, 방문 경험)
- **전문성(Expertise)**: 주제에 대한 지식·기술이 있는가
- **권위성(Authoritativeness)**: 해당 주제·업계에서 얼마나 알려지고 인정받는가
- **신뢰성(Trustworthiness)**: 콘텐츠와 사이트, 제작자가 얼마나 정확하고 정직하고 안전한가 — 구글 가이드라인은 **신뢰성이 "E-E-A-T 가족 중 가장 중요한 구성원(the most important member of the family)"**이라고 명시(다른 세 요소는 결국 신뢰성을 뒷받침하는 요소로 설명됨)

### E-E-A-T는 직접적인 랭킹 요인이 아니다 — 중요한 구분
- 구글 검색 연락 담당(Search Liaison) **대니 설리번(Danny Sullivan)**은 이미 2019년 10월 자신의 계정으로 "E-A-T가 랭킹 요인이냐"는 질문에 이렇게 답한 바 있다: **"속도처럼 직접 측정할 수 있는 기술적인 무언가를 뜻한다면 아닙니다. 다만 콘텐츠가 사람이 판단하는 것과 비슷하게 E-A-T에 부합하는지 알아내기 위한 대리 신호(proxy)들은 다양하게 활용합니다. 그런 의미에서는, 네, 랭킹 요인입니다."**
- 이후 2024년, 더 단호한 표현으로 재확인: **"그건 랭킹 요인이 아닙니다. 다른 요인에 반영되는 것도 아닙니다(It's not a ranking factor. It's not a thing that's going to factor into other factors)."** 부연 설명: "평가자들은 이 개념을 이용해 페이지를 다른 방식으로 평가하고, 우리는 그걸로 검색 결과의 성능을 평가합니다. 평가자들이 페이지에 'E-E-A-T 점수'를 매기는 게 아니며, 그 평가가 랭킹에 직접 쓰이지도 않습니다."
- 즉 "E-E-A-T 점수"라는 단일 지표는 존재하지 않으며, E-E-A-T는 **검색품질평가 가이드라인에서 평가자들이 콘텐츠 품질을 판단할 때 쓰는 개념적 틀**이다. 실제 랭킹에 관여하는 것은 헬프풀 콘텐츠 시스템 등 개별 랭킹 시스템이며, 이 시스템들이 "E-E-A-T가 높은 콘텐츠에서 흔히 나타나는 특성"(정확한 정보, 저자 정보 명시, 출처 인용 등)을 보상하도록 설계되어 있을 뿐이다.
- 구글 공식 문서(Search Central "Creating Helpful, Reliable, People-First Content")도 비슷한 취지로 "구글의 자동화된 랭킹 시스템은 사람에게 도움이 되도록 만들어진, 유용하고 신뢰할 수 있는 정보를 우선하도록 설계되어 있다... 구글 시스템은 콘텐츠가 경험·전문성·권위성·신뢰성(E-E-A-T)의 측면을 얼마나 보여주는지 판단하는 데 도움이 되는 여러 요인의 조합을 식별한다"고 설명한다고 알려져 있음(2차 소스로 교차 확인, 원문 접근은 이번 세션 제한).
- 책에서의 시사점: "E-E-A-T 점수를 올리는 법" 같은 국내 콘텐츠의 표현은 정확하지 않음 — "E-E-A-T가 나타내는 특성을 실제로 갖추면, 그 특성을 보상하도록 설계된 랭킹 시스템에서 유리해진다"는 식으로 정확히 서술.
- 참고(구분 필요): 이와 별개로 존 뮬러(John Mueller)는 **페이지 경험(page experience, Core Web Vitals 포함)**에 대해 2021년 8월과 2024년 3월 반복적으로 "랭킹 요인이며, 타이브레이커 이상이지만 관련성을 대체하지는 않는다(It is a ranking factor, and it's more than a tie-breaker, but it also doesn't replace relevance)"고 언급함 — 이는 E-E-A-T가 아니라 **Core Web Vitals/페이지 경험**에 대한 발언이므로 혼동하지 않도록 3장에서 별도로 인용.
- 출처: [Danny Sullivan(2019.10, X/구 트위터)](https://x.com/dannysullivan/status/1182674027166326785), [Search Engine Roundtable — Danny Sullivan 2024년 발언](https://www.seroundtable.com/google-eeat-factors-36879.html), [Search Engine Land — E-E-A-T 오해 바로잡기](https://searchengineland.com/google-eeat-misconceptions-437445), [Wordtracker — "Google says there is no single E-A-T internal score"](https://www.wordtracker.com/blog/search-news/google-says-there-is-no-single-e-a-t-internal-score)

### YMYL(Your Money or Your Life)
- 정의: 이용자의 **재정·건강·안전·생계**에 직접적인 영향을 줄 수 있는 주제를 다루는 페이지. 구글 가이드라인 표현으로는 "부정확하거나 신뢰할 수 없는 콘텐츠가 개인 또는 사회의 건강·재정 안정·안전·복지에 실질적 영향을 미칠 수 있는" 주제.
- 대표 카테고리: ① 건강·안전(질병·치료·의약품·정신건강·영양·의료 서비스), ② 금융 안정(투자·세금·보험·대출·은퇴 계획·고액 구매 결정), ③ 시민·사회(선거·시민 절차, 공공기관 신뢰 — **2025년 9월 개정판에서 이 범주가 명시적으로 확대됨**), ④ 기타 안전 관련 정보(교통안전, 재난 대응 안내), ⑤ 일부 프레임에서는 뉴스(정치·국제·과학·경제 등 오보가 사회적 파급력을 갖는 분야)와 결제 정보를 다루는 쇼핑 페이지도 포함.
- 구글 검색품질평가 가이드라인은 YMYL 페이지에 대해 **훨씬 더 엄격한 기준의 E-E-A-T**를 요구한다고 명시 — 잘못된 정보가 이용자의 건강이나 재산, 나아가 사회 전체에 실질적 피해를 줄 수 있기 때문.
- 신뢰성(Trustworthiness)이 E-E-A-T 중 가장 중요하다는 구글의 표현: **"신뢰성이 E-E-A-T 가족 중 가장 중요한 구성원이다. 신뢰할 수 없는 페이지는 아무리 경험·전문성·권위성이 있어 보여도 E-E-A-T가 낮기 때문이다(Trust is the most important member of the E-E-A-T family because untrustworthy pages have low E-E-A-T no matter how Experienced, Expert, or Authoritative they may seem)."** — 다수의 독립된 2차 자료에서 동일한 문장으로 일관되게 인용되어 신뢰도가 높은 인용문으로 판단됨(원문 PDF 페이지 번호까지는 이번 세션에서 직접 확인 못함, 출간 전 재확인 권장).
- 책에서의 시사점: 일반 블로그·쇼핑몰 콘텐츠보다 의료·금융·법률 관련 콘텐츠를 다루는 사업주는 저자 정보, 출처, 전문가 감수 여부를 훨씬 꼼꼼히 챙겨야 함을 강조.
- 출처: `guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf`(구글 공식, 2025.9.11자 최신판 확인됨 — 원문 직접 인용은 출간 전 재확인 권장), [Search Engine Land YMYL 가이드](https://searchengineland.com/guide/ymyl)

---

## 3장. Core Web Vitals와 기술적 성능 SEO

### 도입 배경
- **2020년 5월 28일**, 구글은 공식 블로그 "Evaluating page experience for a better web"을 통해 Core Web Vitals를 처음 발표. 속도·반응성·시각적 안정성을 측정하는 실사용자 기반(real-world, user-centered) 지표 세트로 소개.
- 구글은 Core Web Vitals 신호를 모바일 친화성, HTTPS 보안, 침입성 인터스티셜 가이드라인 등 기존 "페이지 경험" 신호와 결합해 종합적인 페이지 경험 평가를 구성.
- 출처: [Google Search Central Blog(2020.5.28)](https://developers.google.com/search/blog/2020/05/evaluating-page-experience)

### LCP (Largest Contentful Paint)
- 측정 대상: 페이지에서 가장 큰 콘텐츠 요소(이미지, 텍스트 블록 등)가 화면에 표시되기까지 걸리는 시간 — "체감 로딩 속도"에 가장 가까운 지표.
- "양호(Good)" 기준: **2.5초 이하**
- 최적화 실무: 최신 이미지 포맷(WebP, AVIF) 사용, 이미지 압축, `fetchpriority="high"` 속성으로 핵심 이미지 우선 로딩, CDN을 통한 정적 리소스 배포(이미지 자동 최적화 포함), 서버 응답 시간 단축, 동시 다운로드 리소스 수 관리

### INP (Interaction to Next Paint) — FID 대체
- 측정 대상: 페이지 방문 전체 기간 동안 이용자의 클릭·탭·키 입력에 대해 브라우저가 화면을 다시 그리기까지 걸리는 시간 중 가장 느린 사례 — "반응성" 지표.
- "양호(Good)" 기준: **200ms 이하**
- **FID(First Input Delay) 대체 — 정확한 날짜**: INP는 **2024년 3월 12일**부로 공식적으로 Core Web Vital 지표가 되며 FID를 대체함. FID는 이용자의 *첫* 상호작용에 대한 "지연 시간"만 측정했던 반면(전체 이벤트 처리 시간이나 화면 업데이트 시간은 미포함), INP는 페이지 방문 전체의 상호작용 반응성을 포괄적으로 측정.
- 전환 일정: FID는 2024.3.12 즉시 Search Console에서 제거됨. PageSpeed Insights, CrUX 등 다른 도구는 6개월 유예 기간을 두어 **2024.9.9**에 완전히 제거.
- FID의 기존 "양호" 기준은 100ms 이하였음(참고용, 이제는 폐지된 지표).
- 최적화 실무: 50ms 넘는 "롱 태스크(long task)" 분할, `scheduler.yield()`나 `setTimeout()`으로 메인 스레드에 우선순위 높은 작업(이용자 입력 반응)이 끼어들 틈 주기, 초기 로딩 시 큰 자바스크립트 번들을 작은 단위로 쪼개 동적 임포트하기
- 출처: [web.dev 블로그 — "Interaction to Next Paint becomes a Core Web Vital on March 12"](https://web.dev/blog/inp-cwv-march-12), [Google Search Central Blog — "Introducing INP to Core Web Vitals"(2023.5)](https://developers.google.com/search/blog/2023/05/introducing-inp)

### CLS (Cumulative Layout Shift)
- 측정 대상: 페이지 로딩 중 요소들이 갑자기 밀리거나 움직이는 정도(시각적 안정성) — 예: 광고가 늦게 로드되며 본문을 아래로 밀어내는 현상.
- "양호(Good)" 기준: **0.1 이하**
- 최적화 실무: 이미지·동영상에 width/height 속성을 명시해 로딩 전에도 공간을 미리 확보(반응형 이미지는 `height: auto` + `max-width: 100%` 조합 권장, `width: auto`는 지양), 웹폰트 로딩 시 `font-display: optional` 또는 `size-adjust` 등으로 폴백 폰트와의 크기 차이 최소화, 핵심 폰트는 `<link rel="preload">`로 조기 로딩, 광고 슬롯은 로딩 전 고정 크기 확보

### 측정 방식: 필드 데이터 vs 랩 데이터
- **필드 데이터(field data)**: 실제 이용자의 기기·환경에서 수집된 데이터. 구글이 공개하는 **크롬 사용자 경험 리포트(Chrome UX Report, CrUX)**가 대표적 — 실제 크롬 이용자로부터 수집한 데이터를 **28일 이동 평균**으로 집계한 공개 데이터셋으로, 랭킹 평가에 실제로 쓰이는 것이 바로 이 필드 데이터. (사이트를 개선해도 Search Console 수치에 반영되기까지 최대 한 달 가까이 걸리는 이유가 바로 이 28일 집계 주기 때문 — 초보자에게 설명하기 좋은 포인트.)
- **랩 데이터(lab data)**: 통제된 네트워크·기기 조건에서 시뮬레이션으로 측정한 데이터(PageSpeed Insights의 Lighthouse 점수 등). 재현 가능하고 디버깅에 유용하지만, 실제 다양한 이용자 환경을 반영하지 못해 랭킹 평가에는 직접 쓰이지 않음. 특히 INP·CLS는 랩 환경에서 실제 이용자의 상호작용 패턴을 재현하기 어려워 필드 데이터와 차이가 클 수 있음.
- **PageSpeed Insights(PSI)**: 하나의 URL에 대해 랩 데이터(Lighthouse 진단)와 필드 데이터(CrUX, 있는 경우)를 함께 보여주는 도구.
- **Search Console의 Core Web Vitals 보고서**: 사이트 전체의 CrUX 기반 필드 데이터 추이를 최근 약 3개월 단위로 보여주며, URL(그룹)을 양호/개선 필요/저조로 분류.
- 사업주 실무 팁: 무료 도구인 **PageSpeed Insights**와 **Search Console의 Core Web Vitals 보고서**로 두 데이터를 모두 확인 가능(Part 5에서 실습). 초보자를 위한 구분: 랩 데이터(PSI의 Lighthouse 점수)는 "출시 전 문제를 미리 잡는 진단 도구", 필드 데이터(CrUX/Search Console)는 "구글이 실제로 참고하는, 실제 이용자 체감 데이터".
- 출처: [web.dev — "Lab and field data differences"](https://web.dev/articles/lab-and-field-data-differences), [web.dev — 도구 비교](https://web.dev/articles/vitals-tools)

### Core Web Vitals가 랭킹에 미치는 실제 비중
- 존 뮬러(John Mueller, 구글): 2021년 8월과 2024년 3월 두 차례에 걸쳐 "페이지 경험은 랭킹 요인이며, 단순 타이브레이커 이상이지만, 관련성(콘텐츠가 검색어와 얼마나 맞는가)을 대체하지는 않는다"고 언급. "사이트에 따라 체감되는 영향은 크거나 작을 수 있다"고 부연.
- 2021년 5월, 게리 일리예스(Gary Illyes, 구글)는 팟캐스트에서 페이지 속도를 HTTPS와 비슷한 "타이브레이커" 성격의 신호로 설명한 바 있음 — 이후 위 뮬러의 발언으로 메시지가 다소 강화됨.
- 요약: Core Web Vitals는 무시할 수 없는 랭킹 신호이지만, 콘텐츠 품질·관련성을 대체하지는 못하는 "보조 신호"로 이해하는 것이 정확함.
- 출처: [Search Engine Journal — "Core Web Vitals Ranking Factor is More than a Tie Breaker"](https://www.searchenginejournal.com/google-core-web-vitals-ranking-factor/415533/), [Search Engine Roundtable](https://www.seroundtable.com/google-page-experience-update-tiebreaker-31880.html)

---

## 4장. 구조화 데이터(Schema.org)의 최신 활용법

### Schema.org란
- **2011년 6월 2일**, 빙(Bing)·구글·야후!가 공동으로 시작한 이니셔티브. 같은 해 11월 러시아 최대 검색엔진 얀덱스(Yandex)도 합류.
- 목적: 웹페이지에 표준화된 태그(마이크로데이터, RDFa, JSON-LD)로 콘텐츠의 의미를 표시해, 검색엔진이 기계적으로도 정확히 이해하도록 돕는 공통 어휘 체계.
- 구글은 2015년부터 **JSON-LD** 형식 지원을 시작했고, 2017년 9월부터 구조화 데이터 구현 시 JSON-LD를 공식 권장 형식으로 명시 — 현재까지 이 권장 기조 유지.
- 규모(2024년 기준 추정): 4,500만 개 이상의 도메인이 Schema.org 마크업을 사용, 4,500억 개 이상의 Schema.org 객체가 존재한다는 집계 존재(출처가 SEO 2차 자료라 "~로 추정된다"로 서술).
- 출처: [Wikipedia — Schema.org](https://en.wikipedia.org/wiki/Schema.org), [ACM Queue — "Schema.org: Evolution of Structured Data on the Web"](https://queue.acm.org/detail.cfm?id=2857276)

### 2026년 기준 구글이 실제 지원하는 리치 결과 유형
- 현재도 리치 결과를 생성하는 주요 유형: **Article**(뉴스·블로그), **Product/Offer/Review/AggregateRating**(이커머스·상품 리뷰), **BreadcrumbList**(탐색 경로), **VideoObject**(동영상), **Event**(행사), **Recipe**(레시피), **LocalBusiness**(오프라인 매장), **Organization**(기업·브랜드 정보), **JobPosting**(채용 공고), **Course**(교육 과정) 등.
- **FAQPage(자주 묻는 질문) 리치 결과**: 2023년 8월 구글이 정부·보건 등 권위 있는 소수 사이트로 노출을 제한한 데 이어, **2026년 5월 7일부로 FAQ 리치 결과 자체가 구글 검색에서 완전히 제거됨**. 국내 콘텐츠에서 흔한 "FAQ 스키마를 달면 검색 결과에 아코디언으로 노출된다"는 조언은 더 이상 유효하지 않음 — 책에서 명확히 짚어야 할 부분.
- **HowTo(단계별 안내) 리치 결과**: 2023년경 대부분 사이트에 대해 축소·제거된 것으로 업계에 널리 보고됨(구글 공식 아카이브 페이지 접근 제한으로 이번 리서치에서 1차 소스 직접 확인은 못했으나 다수 SEO 매체가 일관되게 보도).
- 출처: [Digital Applied — "Structured Data After I/O 2026"](https://www.digitalapplied.com/blog/structured-data-after-io-2026-schema-updates), [Get Passionfruit — "FAQ Rich Results Deprecated: Google's May 2026 Change"](https://www.getpassionfruit.com/blog/what-changed-with-google-drops-faq-rich-results-and-what-to-do-now)

### 구조화 데이터 채택 현황을 구글이 직접 공개하기 시작 (2026.6)
- **2026년 6월 4일**, Schema.org가 구글과 협력해 "Schema.org Usage Statistics Dataset"을 처음 공개 — 구글의 웹 크롤링 인프라를 기반으로 실제 어떤 Schema 유형·속성이 얼마나 쓰이는지 도메인 단위로 집계한 최초의 공신력 있는 데이터셋(월 단위 갱신, 2026년 5월 기준 958개 유형·4,587개 속성 등 5,545개 항목 포함).
- 책에서의 의미: 구글이 구조화 데이터 채택 현황을 직접 투명하게 공개하기 시작했다는 것 자체가, AI 검색 시대에 구조화 데이터가 다시 주목받고 있다는 방증으로 활용 가능한 소재.
- 출처: [blog.schema.org 공식 발표(2026.6.4)](https://blog.schema.org/2026/06/04/announcing-the-schema-org-usage-statistics-dataset/), [Search Engine Land](https://searchengineland.com/schema-org-now-shows-you-how-many-sites-are-using-each-schema-type-479843)

### 구조화 데이터와 AI Overviews / LLM 인용 — 균형 잡힌 시각(3단계로 정리)

**① 구글의 공식 입장**
- Google Search Central 공식 문서 "AI Features and Your Website"는 "AI Overviews에 노출되기 위한 별도의 구조화 데이터나 별도의 AI 전용 색인은 없다"고 명시. 즉 일반 검색(organic Search)에서 순위를 올리는 데 쓰이는 것과 **동일한 "사람 우선의 유용한 콘텐츠" 원칙과 표준 구조화 데이터**가 AI Overviews에도 그대로 적용됨.
- **2026년 5월 15일**, 구글은 Search Central "SEO 기초" 섹션에 AI 검색 최적화를 다루는 첫 공식 가이드(AI Optimization Guide)를 게시. 핵심 메시지: "구글 검색 입장에서 생성형 AI 검색에 최적화하는 것은 곧 검색 경험에 최적화하는 것이며, 따라서 여전히 SEO다." 구조화 데이터에 대해서는 "생성형 AI 검색을 위해 필수는 아니며 별도의 schema.org 마크업도 없다"면서도 "리치 결과 자격을 위해 전체 SEO 전략의 일환으로 구조화 데이터를 계속 사용할 것을 권장한다"고 명시. 이 가이드는 콘텐츠를 인위적으로 "청킹(chunking)"하거나 llms.txt를 만들거나 부자연스러운 언급을 유도하는 등의 전술은 **효과가 없다며 명시적으로 하지 말 것을 권고**하기도 함.
- 게리 일리예스(Gary Illyes, 구글)는 한 업계 행사에서 구조화 데이터를 "임시방편(stopgap)"으로 표현했다고 전해짐 — 이상적으로는 시스템이 별도 마크업 없이도 콘텐츠를 자연히 이해해야 하지만, 아직 언어 이해 기술이 모호성을 완벽히 처리하지 못하기 때문에 그 공백을 메우는 장치가 구조화 데이터라는 취지(컨퍼런스 발언 인용으로, 원문 트랜스크립트 미확인 — 참고 수준으로 인용).
- 출처: [Google Search Central — "AI Features and Your Website"](https://developers.google.com/search/docs/appearance/ai-features), [Google Search Central — AI Optimization Guide(2026.5.15)](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [Search Engine Journal — "Google's New AI Search Guide Calls AEO And GEO 'Still SEO'"](https://www.searchenginejournal.com/googles-new-ai-search-guide-calls-aeo-and-geo-still-seo/575026/)

**② 가장 엄격한 독립 검증: Ahrefs 연구(2026.5.11 발표)는 "유의미한 효과 없음"**
- 방법론: 2025년 8월~2026년 3월 사이 JSON-LD 구조화 데이터를 새로 추가한 1,885개 페이지를, 사전 AI 인용 수준이 비슷한 약 4,000개 대조군(스키마 미추가) 페이지와 비교.
- 결과: "스키마 추가는 어떤 플랫폼에서도 인용에 유의미한 증가를 만들어내지 못했다." 세부적으로 Google AI Mode +2.4%(통계적으로 0과 구분 안 됨), ChatGPT +2.2%(마찬가지), **Google AI Overviews는 오히려 -4.6%로 통계적으로 유의미한 감소**(우연일 확률 약 1/2,500 수준).
- 더 중요한 발견: Ahrefs가 ChatGPT·Claude·Perplexity·Gemini·Google AI Mode 등 5개 주요 AI 시스템이 실제로 페이지를 가져올 때 JSON-LD/마이크로데이터/RDFa 같은 숨은 구조화 데이터를 읽어서 활용하는지 실시간으로 테스트한 결과, **5개 시스템 모두 뚜렷하게 구조화 데이터를 활용하는 정황이 발견되지 않음**.
- 이는 이번 리서치에서 확인된 가장 방법론이 투명하고 규모가 큰 독립 연구로, 아래 ③의 낙관적 업계 주장들과 정면으로 배치됨 — 책에서 가장 무게를 둬야 할 근거.
- 출처: [Ahrefs — "We Tracked 1,885 Pages Adding Schema. AI Citations Barely Moved."](https://ahrefs.com/blog/schema-ai-citations/), [Search Engine Roundtable 요약](https://www.seroundtable.com/study-schema-citations-study-41311.html)

**③ 업계의 낙관적 사례 연구들(단일 사례·비통제, "~로 보고된다" 수준)**
- 2025년 9월 Search Engine Land가 소개한 소규모 비교 테스트에서는 구조화 데이터가 더 풍부한 페이지가 AI Overviews에 더 자주 노출됐다고 보고.
- Otterly.AI가 2026년 4월 BrightonSEO에서 발표한 사례: 한 사이트가 2,000개 이상 URL에 스키마를 전면 적용한 뒤 Google AI Overviews 인용이 1,500%, AI Mode 인용이 377% 증가했다고 주장(단일 사이트 사례, 통제군 없음).
- ⚠️ 이런 수치들은 방법론이 공개되지 않았거나 벤더 자체 발표인 경우가 많아 "업계 사례로 보고됨(검증되지 않음)" 수준으로 다뤄야 함.

**책에서의 결론(3단계 정리)**: (1) 구글 공식 입장 — 구조화 데이터는 엔티티 이해에 도움이 되지만 랭킹이나 AI Overviews 노출을 직접 유발하는 장치는 아니다. (2) 가장 엄격한 독립 연구(Ahrefs) — 실제 AI 인용률에 유의미한 상승 효과를 발견하지 못했고, 주요 AI 시스템이 구조화 데이터를 읽는 정황도 확인되지 않았다. (3) 업계 사례 연구들은 크고 작은 상승을 주장하지만 비통제·비공개 방법론이 많아 신뢰도가 낮다. 결론적으로 "구조화 데이터를 달면 AI 인용이 늘어난다"는 국내 일부 조언은 최신 증거로 뒷받침되지 않으며, "AI Overviews 전용 효과는 입증되지 않았지만, 원래 목적(콘텐츠 이해 지원과 리치 결과 자격)만으로도 여전히 해둘 가치는 있다"는 균형 잡힌 결론이 정확함(Part 3, Part 5 체크리스트와 일관되게).

---

## 5장. Google AI Overviews / AI Mode 시대의 SEO

> 기초 통계(2026년 노출률 48%, AI Mode MAU 10억 등)는 `research/general_notes.md` 참고. 이 절은 더 세부적인 2026년 CTR·인용 데이터를 다룸.

### CTR(클릭률) 변화 — 복수 연구 교차 확인
- **Ahrefs(2026.2 업데이트 연구)**: 30만 개 검색어(AI Overview 노출 15만 개, 비노출 15만 개)를 2023년 12월과 2025년 12월 사이로 비교. AI Overview가 노출된 검색어의 최상위(1위) 페이지 평균 CTR이 **58% 낮음**(2025년 4월 최초 연구에서는 34.5% 감소였으나, 표본 확대 후 58%로 상향). 1위 CTR 자체는 0.073%(2023.12)→0.016%(2025.12)로 **78% 감소**.
- **퓨 리서치센터(Pew Research, 2025.7)**: 미국 성인 900명의 실제 브라우징 데이터 분석(2025년 3월 한 달, 검색 68,879건 중 AI 요약 노출 12,593건). AI 요약이 뜬 검색에서 전통적 검색 결과를 클릭한 비율은 **8%**(AI 요약이 없을 때는 15%로 거의 2배), AI 요약 안의 링크를 클릭한 비율은 단 **1%**. AI 요약이 뜬 페이지 방문 후 세션을 완전히 종료한 비율은 26%(AI 요약 없을 때는 16%).
- **SISTRIX(독일, 2026.3 발표)**: 독일 키워드 1억 개 이상 분석. AI Overview 노출 시 1위 CTR이 **27%→11%**로 하락(약 59% 감소), 이로 인해 독일에서만 월 **2억 6,500만 건**의 오가닉 클릭이 사라지는 것으로 추정. 업종별 편차 큼 — 육아·유아용품 콘텐츠는 24% 이상 클릭 손실, 건강·홈리모델링도 평균 이상 손실, 반면 요리 레시피 사이트(Chefkoch)는 손실 약 1%에 그침.
- **회복 신호(Seer Interactive, 2026 연구, 쿼리 500만 건·브랜드 53개 분석)**: AI Overview 자체의 CTR이 2025년 12월 1.3%로 바닥을 찍은 뒤 2026년 2월 2.4%로 회복(2개월간 85% 상승). AI Overview가 없는 검색어의 CTR도 2025년 초 2.8%에서 2026년 2월 3.8%로 상승 — "AI가 간단한 답은 처리하고, 그래도 클릭하는 이용자는 더 깊은 정보를 찾는 사람들"이라는 해석.
- ⚠️ 위 수치들은 모두 Ahrefs·SISTRIX·Seer Interactive 등 SEO/분석 도구 기업의 자체 연구이며 방법론과 표본이 서로 다름 — 책에서는 공통된 방향성("AI Overview 노출 시 전통적 클릭은 크게 줄지만, 완전히 사라지지는 않고 인용된 소스는 오히려 유리해진다")에 초점을 맞추고 개별 수치는 "~로 보고된다"로 인용.

### 인용된 소스는 오히려 유리해진다 — "인용 우위"
- 여러 2026년 연구에서 공통적으로 보고되는 패턴: **AI Overview에 인용된 브랜드**는 인용되지 않고 1위에 머문 브랜드보다 오가닉 클릭 최대 35%, 유료 클릭 최대 91% 더 많이 받는 것으로 보고됨 — "AI Overview에 인용되는 것이 이제는 전통적 1위보다 가치 있다"는 업계 해석.
- 그러나 **순위와 인용은 별개**: AI Overview에 인용된 URL 중 실제로 상위 10위 오가닉 순위에도 있는 비율은 2025년 7월 약 76%에서 8개월 만에 **약 38%**로 급락 — 순위가 높다고 인용이 보장되지 않고, 반대로 8~10위권 페이지가 인용되는 사례도 흔해짐.
- 출처: [Search Engine Land — "Google AI Overviews CTR shows early signs of recovery"](https://searchengineland.com/google-ai-overviews-ctr-recovery-study-475566), [Ahrefs — "AI Overviews Reduce Clicks"](https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/), [Pew Research Center](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/), [SISTRIX 블로그](https://www.sistrix.com/blog/ai-overviews-in-germany/)

### 구글의 공식 입장 (2026년)
- 구글 검색 총괄 **리즈 리드(Liz Reid)**는 2026년 6월 26일 AI Inside 팟캐스트에서 "페이월(paywall)이 트래픽을 예측 가능하게 줄인다", "개인화가 소규모·전문 퍼블리셔에게 오히려 도움이 된다"고 발언. 앞선 발언에서는 "전체 검색량이 늘고 있고, 클릭의 질(다시 뒤로가기를 누르지 않는 클릭)이 높아지고 있다"는 취지로 트래픽 안정성을 주장. 다만 이를 뒷받침하는 구체적 데이터는 공개하지 않아 외부에서 검증할 수 없다는 지적이 있음.
- **2026년 5월 6일**, 구글 검색 제품 담당 부사장 **헤마 부다라주(Hema Budaraju)**가 AI Overviews/AI Mode에 대한 5가지 구조적 업데이트를 발표: ① 본문 특정 문장 옆에 바로 붙는 인라인 출처 링크, ② 데스크톱에서 사이트명·제목을 보여주는 호버 미리보기, ③ 유료 구독 매체 링크에 붙는 "Subscribed" 라벨, ④ 커뮤니티·SNS의 1차 경험담을 모으는 "전문가 조언(Expert Advice)" 블록, ⑤ 답변 하단에 관련 하위 주제를 제안하는 "다른 각도 탐색" 섹션. 공식 발표문에는 "클릭 손실"이나 "퍼블리셔 압박" 같은 표현은 등장하지 않음 — 이 업데이트를 클릭 감소 논란에 대한 대응으로 해석하는 것은 언론의 2차 해석(Nieman Lab 등)임.
- 출처: [Search Engine Land — Liz Reid 인터뷰](https://searchengineland.com/google-liz-reid-ai-overviews-less-ad-clicks-more-searches-463438), [Search Engine Land — 2026.5 AI Overviews/AI Mode 업데이트](https://searchengineland.com/google-updates-links-within-ai-overviews-ai-mode-476571)

### AI Mode 세부 사항
- 2026년 기준 **전 세계 200개 이상 국가·지역, 35개 이상 언어**로 확대(2025년 7월 영국, 8월 인도, 10월 이탈리아·EU 순차 출시 이후 2025년 11월까지 180개국 이상으로 확대, 2026년 상반기 40개국·35개 언어 추가).
- 출시 1년 만에 월간활성이용자(MAU) **10억 명** 돌파(2026년 5월 기준, general_notes.md 참고), 분기마다 쿼리량 2배 이상 성장 지속.
- **AI Mode ≠ AI Overviews**: AI Overviews는 전통적 검색 결과 상단에 자동으로 뜨는 요약이고, AI Mode는 이용자가 별도로 진입하는 대화형 검색 인터페이스로 후속 질문이 가능함. AI Mode는 하나의 질문을 여러 하위 질문으로 "팬아웃(fan-out)"해 병렬로 검색한 뒤 답을 합성 — 이 때 답변 내 각 구절(passage)과 하위 질문 간의 코사인 유사도가 인용 여부를 좌우.
- **두 시스템의 인용 대상은 서로 다름**: Ahrefs의 2025년 12월 분석에 따르면 AI Overviews와 AI Mode가 인용하는 URL의 중복률은 **13.7%**에 불과 — 한쪽에 인용된다고 다른 쪽에도 인용된다는 보장이 없음. AI Overviews는 도달 범위가 가장 넓지만(전체 검색의 약 절반에 노출) 인용 슬롯은 더 적고, AI Mode는 도달 범위는 좁지만 답변이 길어 인용 기회가 더 많음.
- 실무 시사점: 순위가 1위여도 답변이 장황하거나 핵심이 서두에 명확히 드러나지 않으면, AI는 8위 페이지의 더 명확한 구절을 인용할 수 있음 — "답변을 명확한 구절 단위로 구조화하라"는 것이 2026년 GEO 실무의 핵심 조언 중 하나(Part 3, Part 5에서 구체화).
- **한국 출시 여부**: AI Mode는 구글 공식 한국어 블로그를 통해 한국에도 정식 출시됨(힌디어/인도, 인도네시아어, 일본어, 포르투갈어/브라질과 함께 비영어권 초기 출시국 그룹에 포함) — Part 4에서 네이버 생태계와 함께 자세히 다룸.
- 출처: [Search Engine Land — AI Mode 확장](https://blog.google/products-and-platforms/products/search/ai-mode-expands-languages-locations/), [Ahrefs AI Mode/AI Overviews 중복률 분석](https://www.digitalapplied.com/blog/content-strategy-ai-overviews-post-io-guide-2026), [Google 공식 한국어 블로그 — AI 모드 한국 출시](https://blog.google/intl/ko-kr/products/explore-get-answers/ai-mode-in-korean/)

---

## 6장. 미국 SEO 업계가 지금 논쟁 중인 것들

### 제로클릭(Zero-click) 검색 논쟁
- **SparkToro(Rand Fishkin) × Datos, 2024년 연구**: 미국 구글 검색 1,000건당 평균 **360건**, EU는 **374건**만 오픈 웹(외부 사이트)으로 클릭이 이어짐 — 즉 약 63~64%가 제로클릭. 앞서 발표된 다른 수치로는 미국 58.5%, EU 59.7%가 제로클릭이라는 집계도 있음(집계 방식에 따라 수치 편차).
- **SparkToro 2026년 후속 연구(Similarweb 클릭스트림 데이터 기반)**: 2026년 상반기(1~4월) 기준 미국 구글 검색의 **68.01%**가 제로클릭 — 2024년 60.45%에서 2년 만에 약 7.6%포인트 상승. 제목은 "2026년, 구글 검색의 3분의 1도 안 되는 비율만 클릭으로 이어진다."
- 제로클릭 비율의 장기 추이(SparkToro 집계, 단 사용된 데이터 소스가 시기마다 다름 — 2016·2019년은 Jumpshot, 2024년은 Datos, 2026년은 Similarweb): 2016년 45% → 2019년 49% → 2024년 60% 이상 → 2026년 68%.
- **Similarweb 자체 집계**: 2025년 5월 기준 구글 검색의 69%가 제로클릭(2024년 5월 AI Overviews 확대 시점 56%에서 1년 만에 13%포인트 상승). 특히 **AI Overviews가 뜨지 않는 검색은 제로클릭 중앙값 약 60%, AI Overviews가 뜨는 검색은 약 80%(평균 83%)**로 나타나 AI Overviews 자체의 효과를 상대적으로 분리해서 보여주는 유용한 비교 데이터.
- **방법론 논쟁 — 구글의 공식 반박**: 구글 검색 연락 담당 대니 설리번은 (2020년 SparkToro의 초기 제로클릭 주장에 대해) "이 주장은 사람들이 검색을 어떻게 쓰는지 오해한 잘못된 방법론에 기반한다"며, "구글 검색은 매일 수십억 건의 클릭을 웹사이트로 보내고 있고, 구글 설립 이후 매년 오픈 웹으로 보내는 트래픽이 늘어왔다"고 반박. 또한 이런 집계가 앱으로 바로 연결되는 검색(클릭이 아니라 앱 오픈으로 이어지는 경우)을 놓친다고도 지적.
- 날씨(제로클릭 약 85%), 환율·계산기 등은 원래부터 클릭이 필요 없는 구글 자체 UI 답변이라, 이런 카테고리가 전체 제로클릭 수치를 부풀린다는 지적도 업계 내부에 존재 — "AI 때문에 제로클릭이 됐다"고 단순화하기보다 "제로클릭 자체는 AI 이전부터 존재해온 현상이며, AI Overviews는 그 추세를 가속화한 최근 요인"으로 정리하는 것이 정확함. 업계의 한 관찰자는 "Rand Fishkin이 하고 싶은 이야기를 한 연구와, 구글이 하고 싶은 이야기를 한 반박 모두 완전한 진실은 아니다"라고 균형 있게 평가하기도 함.
- 출처: [SparkToro — 2024 제로클릭 연구](https://sparktoro.com/blog/2024-zero-click-search-study-for-every-1000-us-google-searches-only-374-clicks-go-to-the-open-web-in-the-eu-its-360/), [SparkToro — 2026년 후속 연구](https://sparktoro.com/blog/in-2026-less-than-one-third-of-google-searches-still-send-a-click/), [Similarweb 블로그](https://www.similarweb.com/blog/marketing/seo/zero-click-searches/), [Social Media Today — Danny Sullivan 반박](https://www.socialmediatoday.com/news/google-refutes-data-on-zero-click-searches-and-the-role-it-plays-in-guidi/597289/)

### 퍼블리셔 트래픽 손실을 둘러싼 소송·규제 대응
- **Chegg의 구글 상대 소송**: **2025년 2월 24일**, 워싱턴 D.C. 연방지방법원에 제기(사건번호 1:25-cv-00543, 담당판사 Amit P. Mehta). 핵심 주장: ① 상호거래 강제(reciprocal dealing) — 구글이 챗지피티 등 AI 학습·AI Overviews 활용을 위해 Chegg의 약 1억 3,500만 건의 Q&A 콘텐츠를 계속 색인·제공하도록 사실상 강요하며, 이를 검색 노출의 전제조건으로 삼았다는 주장, ② 독점 유지, ③ 부당이득. Chegg는 2025년 1월 비구독자 트래픽이 전년 대비 **49% 감소**했다고 밝혔고, 2024년 4분기 매출 1억 4,350만 달러(-24% YoY)에 순손실 610만 달러를 기록, 골드만삭스를 통한 매각도 검토한 것으로 보도됨. **소송 상태**: 구글이 2025년 9월 수정 소장에 대해 각하 신청을 했고, 2026년 5월 5일 기준 아직 계속 진행 중(각하 여부 미확정).
- **Penske Media Corporation의 구글 상대 소송**: **2025년 9월 12일**(보도는 9.14) 워싱턴 D.C. 연방지방법원에 101쪽 분량의 반독점 소장 제기. 원고는 Penske Media Corporation과 산하 매체(할리우드 리포터, 롤링스톤, 빌보드 등). 핵심 주장: 구글이 검색 독점력을 남용해 퍼블리셔들에게 AI Overviews·AI 학습에 콘텐츠 사용을 허용하도록 사실상 강제하고, AI Overviews가 정보를 미리 요약해 보여줌으로써 퍼블리셔 사이트와 불공정하게 경쟁한다는 것. 소장에 인용된 통계: PMC 콘텐츠가 노출되는 구글 검색의 약 20%에 이미 AI Overview가 동반되고 있으며, AI Overview가 뜨는 검색어의 1위 페이지 CTR이 7.3%→1.6%로(약 58% 감소) 하락했다고 주장. 구글 측 대변인(호세 카스타녜다)은 "AI Overviews 덕분에 사람들이 검색을 더 유용하게 느끼고 더 많이 사용하게 됐고, 이는 콘텐츠가 발견될 새로운 기회를 만든다", "구글은 매일 수십억 건의 클릭을 웹 전역에 보내며, AI Overviews는 오히려 더 다양한 사이트로 트래픽을 보낸다"고 반박.
- **미국 News/Media Alliance → FTC·법무부(DOJ) 서한**: 뉴스/미디어 업계 단체가 FTC와 법무부에 구글의 콘텐츠 "무단 전용"을 조사하고 AI Overviews 확대를 중단시켜달라고 요청하는 서한을 발송(구체적 연도는 2023~2025년 사이 반복적으로 발송된 것으로 파악, 특정 시점 확인은 출간 전 재확인 필요). News/Media Alliance CEO 다니엘 코피(Danielle Coffey)는 "구글은 우리 콘텐츠를 보상 없이 사용하면서, 검색에서 사라지지 않는 한 의미 있는 옵트아웃 방법도 제공하지 않고, 그 콘텐츠로 오히려 우리와 경쟁하고 있다. 이는 기생적이고 지속 불가능하며, 업계 다수에게 실존적 위협"이라고 발언(개인 의견으로 인용).
- **영국 CMA(Competition and Markets Authority) — 가장 확실한 규제 조치**: **2026년 6월 3일** 발표. 구글에 검색 서비스 분야 "전략적 시장 지위(Strategic Market Status, SMS)"를 지정하고, 퍼블리셔가 AI Overviews·AI Mode·AI 생성 Discover 기능에서 자신의 콘텐츠를 제외(옵트아웃)할 수 있도록 요구하는 구속력 있는 "행위 요건(conduct requirement)"을 부과. AI 생성 검색 결과에 활용된 퍼블리셔 콘텐츠에 대한 명확한 출처 표시·링크도 의무화하고, AI 모델 파인튜닝에 콘텐츠가 쓰이는 것을 거부할 권리도 포함. 이는 구글의 AI 검색 기능에 대해 전 세계에서 처음으로 나온 **법적 구속력 있는** 규제 조치. 구글에 이행까지 9개월 유예 부여(CMA는 일부 조기 시행 기대).
- **독일/EU 디지털서비스법(DSA) 제소**: **2025년 9월**(보도 9.26), 독일 신문발행인협회(BDZV, 300개 이상 매체), 독일기자협회(DJV), 유럽기자연맹, 유럽매거진미디어협회, 유럽신문발행인협회, NGO AlgorithmWatch로 구성된 연합이 독일 연방네트워크청(Bundesnetzagentur)에 제소. 주장: AI Overviews가 독립 언론의 트래픽·수익을 빼앗고, 출처가 불투명해 허위정보 위험을 키우며, 미디어 다양성을 위협한다는 것 — 구글이 EU DSA상 "초대형 온라인 플랫폼(VLOP)"으로서의 의무를 위반했다는 주장(위반 확정 시 전 세계 매출의 최대 6%까지 벌금 가능). 이후 **2026년 7월경**(집필 시점과 매우 근접 — 출간 전 재확인 필요) 독일 미디어 규제기관이 AI 검색 서비스에 자국 미디어법을 적용하는 획기적 결정을 내렸다는 보도도 있음.
- **트래픽 감소를 보여주는 추가 데이터**(3자 집계, 구글 공식 수치 아님): Newzdash 데이터(Barry Schwartz/Search Engine Roundtable 인용) 기준 뉴스 퍼블리셔에 대한 구글 검색 트래픽 점유율이 2년 사이 51%→27%로 하락했다는 보도. Chartbeat 데이터 기준 전 세계 퍼블리셔의 구글 트래픽이 연간 약 3분의 1 감소했다는 보도도 있음(연도 특정은 재확인 필요).
- ⚠️ 이 절의 소송·규제 관련 세부 수치(CTR 하락률, 트래픽 감소율 등)는 소장이나 업계 집계에서 나온 주장으로, 법원에서 확정된 사실이 아님 — 출간 전 1차 소스(법원 문서, 공식 보도자료)로 재검증 권장. 영국 CMA 조치만은 실제 구속력 있는 규제 결정이라는 점에서 다른 항목과 성격이 다름을 책에서 명확히 구분.
- 출처: [CNBC — Chegg 소송](https://www.cnbc.com/2025/02/24/chegg-sues-google-for-hurting-traffic-as-it-considers-alternatives.html), [Search Engine Land — Chegg 소송](https://searchengineland.com/google-sued-by-chegg-over-ai-overviews-hurting-traffic-and-revenue-452518), [CourtListener — Chegg 소송 진행 상황](https://www.courtlistener.com/docket/69668109/chegg-inc-v-google-llc/), [Axios — Penske Media 소송](https://www.axios.com/2025/09/14/penske-media-sues-google-ai), [TechCrunch — Penske Media 소송](https://techcrunch.com/2025/09/14/rolling-stone-owner-penske-media-sues-google-over-ai-summaries/), [GOV.UK — CMA 공식 발표(2026.6.3)](https://www.gov.uk/government/news/cma-secures-fairer-deal-for-publishers-and-improves-google-search-services-in-uk), [Press Gazette — 독일 DSA 제소](https://pressgazette.co.uk/news/german-media-groups-file-complaint-against-google-ai-overviews/), [News/Media Alliance 성명](https://www.newsmediaalliance.org/release-news-media-alliance-calls-on-ftc-doj-to-investigate-googles-misappropriation-of-digital-news-publishing-stop-expansion-of-generative-ai-overviews-offering/)

### 새로운 성과 지표: 순위·클릭을 넘어서
- AI 검색 시대에 맞춰 업계에서 논의되는 대안/보조 지표: AI 답변 내 **"점유율(share of voice)"**(특정 주제에 대한 AI 질의에서 내 브랜드가 언급되는 빈도), **인용률(citation rate)**, 브랜드 검색량(브랜드명을 직접 검색하는 행위 자체가 AI 답변을 통한 인지도 상승의 간접 지표라는 논리), GA4상의 다이렉트 트래픽·AI 리퍼럴 트래픽(ChatGPT·Perplexity 등에서 직접 유입되는 트래픽 — 절대량은 작지만 빠르게 성장) 등.
- **AI 가시성 모니터링 도구**: 2024~2026년 사이 다수 등장. **Profound**(월 499달러대 기업용, ChatGPT·Perplexity·Gemini·Copilot·Claude·Grok·Meta AI·DeepSeek 등 8개 엔진의 브랜드 언급 추적, 가트너 "2025 Cool Vendors in AI Marketing" 선정), **Otterly.AI**(월 29달러부터, ChatGPT·Perplexity·Google AI Overviews·AI Mode·Gemini·Copilot 추적), **AthenaHQ**(Y컴비네이터 투자, 전 구글 서치·딥마인드 엔지니어 출신 창업, 월 295~499달러대, "프롬프트 볼륨" 개념 추적) 등 — 이 범주를 업계에서는 통칭 **"GEO" 또는 "AEO(Answer Engine Optimization)" 플랫폼**이라 부름. Part 5 도구 목록에서 구체적으로 다룸.
- **"AI 점유율" 지표에 대한 업계 내 비판**: 랜드 피시킨(Rand Fishkin, SparkToro)은 패트릭 오도넬(Patrick O'Donnell, Gumshoe.ai)과 함께 2026년 1월 발표한 연구(자원자 600명, ChatGPT·Claude·Google AI에 12개 프롬프트씩 총 2,961회 실행)에서, 챗지피티에 브랜드 추천을 100번 요청해도 완전히 동일한 목록이 두 번 나올 확률이 1% 미만, 순서까지 같을 확률은 약 0.1%에 불과하다는 것을 발견하고 **"AI에서의 순위를 알려준다는 도구는 전부 헛소리다(Any tool that gives a 'ranking position in AI' is full of baloney)"**라고 직접 언급. 그가 제안한 대안은 **"AI 점유율(Share of Voice)"** — 예를 들어 AI 답변이 4개 브랜드를 언급하고 그중 내 브랜드가 1번 포함됐다면 점유율 25%로 계산하며, 순서·위치는 의도적으로 반영하지 않는 방식.
- 마이크 킹(Mike King, iPullRank, Search Engine Land 선정 "2025 AI Search Marketer of the Year" 2회 수상)은 콘텐츠 전략·정보 검색·UX·LLM 메커니즘(벡터 임베딩, 코사인 유사도 등)을 아우르는 **"릴러번스 엔지니어링(Relevance Engineering)"**이라는 후속 개념을 제안하며, 이름이 명시되고 일관된 저자 정보를 갖춘 콘텐츠가 익명 콘텐츠보다 AI 답변에 훨씬 자주 인용된다는 점(Profound 인용 데이터 기반)을 강조.
- 릴리 레이(Lily Ray), 글렌 개비(Glenn Gabe), 마리 헤인스(Marie Haynes), 배리 슈워츠(Barry Schwartz, Search Engine Roundtable) 등이 AI 검색 시대의 트래픽 급등락("Mount AI" 현상)과 대응 전략을 지속적으로 다루는 대표적 업계 목소리로 꼽힘.
- ⚠️ "AI 점유율"류 지표는 아직 업계 표준 측정 방법론이 정립되지 않은 초기 단계 지표로, 도구마다 산출 방식이 다를 수 있음을 책에서 명시.
- 출처: [Dotdigital — Rand Fishkin 인터뷰(2026)](https://dotdigital.com/blog/the-state-of-search-in-2026-a-discussion-with-rand-fishkin/), [ipullrank.com — Mike King](https://ipullrank.com/ai-search-measurement)

### AI 생성 콘텐츠 범람과 스팸 정책
- 구글은 **2026년 5월 15일**, 검색 스팸 정책을 개정해 "생성형 AI 기능(AI Overviews, AI Mode)을 조작하려는 시도"를 명시적으로 스팸 행위에 포함시킴 — 기존에는 "10개의 파란 링크"만을 염두에 둔 정책이었다면, 이제는 AI 답변 자체를 조작하려는 시도(예: AI에 인용되기 위한 편향된 리스트형 콘텐츠, "recommendation poisoning")도 명확히 단속 대상이 됨.
- 구글의 명시적 입장: AI로 생성됐는지 여부 자체가 문제가 아니라, **품질 정책을 위반하는 저품질 콘텐츠**가 문제 — AI로 만들었더라도 검증·편집을 거쳐 품질 기준을 충족하면 순위에 오를 수 있다는 것이 공식 입장.
- 2025년 10월 스팸 업데이트가 이미 대량 생성된 저가치 콘텐츠(scaled content abuse)를 타깃으로 했고, 2026년 5월 정책 개정으로 이 원칙이 AI 답변 영역까지 명시적으로 확장됨.
- 출처: [Search Engine Land — "Google confirms spam policies apply to AI Overviews and AI Mode"](https://searchengineland.com/google-updates-search-spam-policies-to-clarify-it-applies-to-generative-ai-responses-477657), [Google Search Central — AI 생성 콘텐츠 가이드(2023.2, 기조 유지)](https://developers.google.com/search/blog/2023/02/google-search-and-ai-content)

---

## 리서치 전반의 유의사항 (Part 2 집필 시)
1. AI Overviews/AI Mode 관련 수치는 연구마다 방법론·표본이 달라 편차가 크다 — 개별 수치를 단정적으로 쓰지 말고 "~로 보고된다", "~로 추정된다" 표현 사용.
2. 구글 공식 소스(developers.google.com/search, blog.google)는 이번 세션에서 WebFetch 직접 접근이 다수 403으로 차단됨 — 검색 스니펫과 이를 인용하는 복수의 독립 매체(Search Engine Land, Search Engine Journal 등 업계 전문지)로 교차 검증했으나, 출간 전 저자가 직접 브라우저로 1차 소스를 재확인할 것을 권장.
3. 소송·규제 관련 내용(6장)은 특히 1차 소스 재확인이 필요.
4. 2026년 5~7월 사이의 "가장 최신" 업데이트는 책 출간 시점에 이미 지나간 정보가 될 수 있으므로, 최종 교정 단계에서 한 번 더 최신 동향 확인 권장.
