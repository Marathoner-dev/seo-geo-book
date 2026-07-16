# Part 1 리서치 노트 — SEO의 역사와 기초 개념

## 검색엔진 연표

- **1990**: Archie (Alan Emtage, 맥길대) — 최초의 검색 도구. FTP 서버의 파일명을 인덱싱 (웹 이전 시대, "검색"의 원형)
- **1994**: WebCrawler, Lycos 등장. Yahoo는 제리 양·데이비드 필로(스탠퍼드)가 웹 디렉토리로 시작 (사람이 직접 분류하는 방식, 1995년 검색엔진 기능 추가)
- **1995**: AltaVista(DEC, 1995.12) — 당시 최강자. 강력한 서버, 방대한 인덱스, 고급 검색 연산자 지원. Infoseek, Excite도 이 시기 등장
- **1996**: 래리 페이지·세르게이 브린(스탠퍼드 박사과정)이 **PageRank** 개발 — 웹페이지의 "링크 구조"로 중요도를 평가하는 발상의 전환
- **1997**: Ask Jeeves 등장
- **1998.9**: Sun Microsystems 공동창업자 Andy Bechtolsheim의 시드머니 10만 달러로 Google Inc. 설립 (멘로파크 차고)
  - 기존 엔진(AltaVista 등)은 "단어가 몇 번 등장하는가"에 의존 → 구글은 "누가 이 페이지를 링크했는가"라는 전체 링크 구조로 관련성을 판단
- **1999~2000**: 기술 사용자 사이에서 품질로 입소문 → 2000년 10억 페이지 인덱싱, 하루 1,800만 쿼리 처리
- 출처: [Wikipedia: Timeline of web search engines](https://en.wikipedia.org/wiki/Timeline_of_web_search_engines), 관련 2차 자료 다수 교차 확인

## SEO 개념의 탄생 (1990년대 말~2000년대 초)

- "Search Engine Optimization"이라는 용어는 1997년경부터 업계에서 쓰이기 시작 (초기 웹마스터 포럼/뉴스그룹에서 자생적으로 등장, 특정 발명자는 불분명 — 책에서는 "누가 먼저 썼는지보다, 왜 이 시점에 필요해졌는지"에 초점)
- 초기 SEO = **키워드 스터핑(keyword stuffing)**, 숨김 텍스트, 링크팜 등 알고리즘의 허점을 이용하는 방식이 주류
  - 이유: 당시 랭킹 신호가 단순(키워드 빈도, 메타태그)했기 때문에 "속이기 쉬웠다"
- 구글의 PageRank 도입 이후에도 초기엔 링크 스팸(링크 사고팔기, 링크팜)이 성행 → 이후 구글이 지속적으로 이런 조작을 걸러내는 방향으로 알고리즘 고도화 (이 흐름이 Part 2의 "알고리즘 업데이트 역사"로 이어짐)

## SEO의 3대 축 (용어 정의 — 초보자용 눈높이)

- **온페이지 SEO**: 페이지 자체의 콘텐츠·제목·구조 등 웹사이트 "안에서" 하는 최적화 (제목 태그, 메타 설명, 헤딩 구조, 콘텐츠 품질, 내부 링크)
- **오프페이지 SEO**: 사이트 "밖에서" 신뢰도를 쌓는 활동 (백링크, 브랜드 언급, SNS 신호 등)
- **기술적 SEO(Technical SEO)**: 검색엔진이 사이트를 "잘 찾고 잘 읽을 수 있게" 만드는 인프라 작업 (크롤링/인덱싱 최적화, 사이트 속도, 모바일 대응, 구조화 데이터, 사이트맵/robots.txt) — 저자의 개발자 배경이 가장 잘 드러나는 영역이므로 이 챕터에서 저자 포지셔닝과 자연스럽게 연결

## Part 1 보강 시 추가된 사례 (근거 확인 완료)

- **BMW.de 클로킹 사건 (2006.2.4)**: 구글이 bmw.de를 인덱스에서 제외. "gebrauchtwagen(중고차)" 42회 반복된 도어웨이 페이지 + 클로킹. 2주 후 복귀. 출처: [Forbes](https://www.forbes.com/2006/02/06/bmw-google-panke-cx_po_0106autofacescan02.html), [The Register](https://www.theregister.com/2006/02/06/bmw_removed/)
- **JC Penney 링크 스킴 (2011.2)**: 뉴욕타임스 폭로, SEO 대행사 SearchDex가 수천 개 무관 사이트에 링크 심음. "거실 가구" 검색 1위 → 2시간 만에 68위로 추락. 이듬해 Penguin(2012) 출시의 배경. 출처: [Search Engine Land](https://searchengineland.com/new-york-times-exposes-j-c-penney-link-scheme-that-causes-plummeting-rankings-in-google-64529), [Fortune](https://fortune.com/2011/02/14/j-c-penney-gets-busted-juicing-its-google-results/)
- **구글 폭탄 "miserable failure" (2003.10~)**: 조지 W. 부시 백악관 약력 페이지, 약 30명의 조직적 앵커 텍스트 링크로 6주 만에 1위 등극. 2007년경 구글이 알고리즘으로 대응. 출처: [Search Engine Land](https://searchengineland.com/google-kills-bushs-miserable-failure-search-other-google-bombs-10363), [Wikipedia: Political Google bombs](https://en.wikipedia.org/wiki/Political_Google_bombs_in_the_2004_U.S._presidential_election)
- **모바일게돈 (Mobilegeddon, 2015.4.21)**: 2015.2.26 예고 후 4.21 시행. 출처: [Wikipedia: Mobilegeddon](https://en.wikipedia.org/wiki/Mobilegeddon), [Search Engine Journal](https://www.searchenginejournal.com/google-algorithm-history/mobile-friendly-update/)
- **모바일 퍼스트 인덱싱 타임라인**: 2016.11 개념 발표 → 2018.3 롤아웃 시작 → 2018.12 50% 전환 → 2019.5 신규 도메인 기본 적용 → 2020.3 70% 초과 → (코로나로 지연) → 2024.7 전면 완료. 출처: [PixoLabo](https://pixolabo.com/a-timeline-of-google-mobile-first-algorithm-changes/), [Ahrefs](https://ahrefs.com/blog/mobile-first-indexing/)
- **다음(Daum)/네이버 창립**: 한메일(hanmail.net) 1997.5 오픈 → 1999.7 다음(Daum)으로 개편. 네이버도 1999년 검색 포털 시작. 출처: [Wikipedia(다음)](https://ko.wikipedia.org/wiki/%EB%8B%A4%EC%9D%8C)
- **허밍버드(2013)/랭크브레인(2015)**: 구글의 의미 기반 검색 이해로의 전환점 — Part 2 알고리즘 히스토리 챕터에서 상세 확장 예정

## 2010년대: 콘텐츠와 사용자 경험의 시대

- 모바일 퍼스트 인덱싱, 페이지 속도·사용자 경험이 랭킹 신호로 본격 편입되는 흐름 (세부 알고리즘명은 Part 2에서 다룸 — Part 1에서는 "이 시기부터 SEO가 기술+콘텐츠+사용자경험의 종합 게임이 되었다"는 큰 흐름만 짚기)

## 왜 지금 "GEO"인가 (Part1 마지막 챕터, Part3 예고편)

- 2022년 11월 ChatGPT 공개 → 이용자가 "검색"이 아니라 "질문하고 답을 받는" 행동 방식으로 이동
- 전통적 SEO는 "10개의 파란 링크 중 몇 번째에 뜨는가"를 최적화, GEO는 "AI가 답변을 만들 때 내 콘텐츠가 근거로 인용되는가"를 최적화 — 목적함수 자체가 다름
- 2023년 11월 Princeton 등 연구진이 "GEO"라는 용어를 학술적으로 정의 (`research/general_notes.md` 참고) → Part 3에서 상세 해설
- 이 챕터는 "역사"에서 "현재"로 넘어가는 다리 역할: 지금까지 배운 전통 SEO 지식이 왜 여전히 필요하면서도(구글은 아직 90% 점유율), 왜 GEO를 함께 알아야 하는지(AI 검색이 전체 검색 활동의 상당 부분을 차지) 균형 있게 서술
