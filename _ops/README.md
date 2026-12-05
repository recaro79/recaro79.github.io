# 홈페이지 운영 지침 (Claude 작업용)

세무법인 인성 남기원 세무사 홈페이지(recaro79.github.io) 글 게시 작업 지침입니다.
예약 작업으로 새로 시작된 세션은 **이 파일과 `_ops/log.md`를 먼저 읽고** 작업합니다.

## 0. 절대 원칙
- 세법 내용은 절대 틀리면 안 됩니다. 모든 조문은 **법제처 MCP(search_law → get_law_text)** 로 현행 원문과 부칙(적용 시기)을 대조합니다.
- 예규·판례·심판례는 원문으로 확인된 것만 싣습니다. 확인이 안 되면 그 부분을 통째로 뺍니다. 절대 지어내지 않습니다.
- 세액 예시는 반드시 코드(python)로 계산·검산합니다.
- 정부안·국회 심사 단계 내용은 "확정 아님"을 분명히 표시합니다. 뉴스는 실제 기사·보도자료 링크를 출처로 답니다.
- 법제처 MCP가 "Too Many Requests" 등으로 안 될 때는 TaxDoctor MCP(get_article·get_article_tiers·get_amendments, 국세청 조세법령 현행 조문·부칙)로 대조해도 됩니다(2026-11-20 기원님 승인).
- 확인이 안 되는 주제는 건너뛰고 다음 주제로 넘어갑니다.
- 소속은 "세무법인 인성"으로만 씁니다. 직함은 "지점대표세무사". 말투는 공손하고 친근하게, 고객이 알아보기 쉽게 씁니다.
- 연락처: 휴대폰 010-7741-4822 · 이메일 recaro798@gmail.com · 팩스 051-861-9995 · 카카오톡 https://pf.kakao.com/_wdZNX/chat · 주소 연제지점 부산광역시 연제구 월드컵대로 153 연희빌딩 3층 / 서부산지점 부산광역시 서구 구덕로 201(네이버지도 https://naver.me/5imi23DV) · 상담 평일 09:00~18:00

## 1. 수정 규칙 (일괄 수정)
무언가를 고치면 관련된 모든 파일을 같이 고칩니다.
- 홈페이지: `index.html`, `column/*.html`, `column/index.html`, `press/index.html`(정부 보도자료), `card/index.html`, `contact.vcf`
- 세목별 안내문: 저장소 `recaro79/guide` (7개, 맨 아래에 디지털 명함 QR `/assets/img/card-qr.png` → /card/)
- 명함: `card/index.html`, `contact.vcf`, QR 명함 이미지 `card/qr-card.png`(공유용 페이지 `card/qr/`) — 연락처·직함·업무 문구가 바뀌면 `_ops/qrcard/card.html` 문구를 고치고 `python3 _ops/qrcard/build.py` 실행
- 프로필 사진(2026-12-05 교체, 세무사 배지 포함 보정본): 원본 `_ops/profile-full.jpg` → 정사각 600×600 `profile.jpg`를 `assets/img/`, `_ops/qrcard/`, `_ops/shorts/`, `_ops/cardnews/` 네 곳에 같이 넣습니다. 바꾸면 QR 명함(build.py)·카톡 미리보기(`_ops/og/`)도 다시 만들고 `?v=` 숫자를 올립니다.
- 글씨체: 법인명·이름은 나눔명조 800(웹: Google Fonts "Nanum Myeongjo", 이미지 제작: `_ops/fonts/NanumMyeongjo-800.woff2`).
- CSS를 바꾸면 모든 페이지의 `/assets/style.css?v=` 값을 새로 올립니다.

## 디자인 원칙 (2026-11-13 기원님 요청)
- **남색(파란) 배경을 쓰지 않습니다.** 홈페이지·칼럼·명함은 아이보리/흰색 밝은 배경 + 남색 글씨 + 금색 포인트. 칼럼 본문에 남색 배경 상자(inline style 포함)를 넣지 않습니다.
- **카드뉴스는 2026-11-26부터 새 스타일(v2)** 입니다(기원님: "딱딱하다 → 인스타 카드뉴스처럼 다양하고 재미있게", 시안 승인). 카드뉴스에 한해 남색·진한 색 배경도 씁니다. 이미 올라간 카드뉴스는 그대로 둡니다.
  - 틀: `_ops/cardnews/template2.html` (publish.py가 기본으로 씀). **예시: `_ops/cardnews/example_v2.py`** — 새 spec의 CARDS는 이 파일을 복사해 문구·색·캐릭터만 바꿉니다.
  - 전용 캐릭터(2026-12-03부터 쇼츠와 같은 새 캐릭터 v3: 옆가르마 헤어·사각 안경·남색 정장·금색 넥타이, 원본 `_ops/shorts/mascot3.py` → `python3 _ops/shorts/mascot3.py _ops/cardnews/ch`로 다시 생성. 기존 v2 카드뉴스 60세트(169~228)도 새 캐릭터로 다시 렌더함): `ch/표정-소품[-sweat].svg` (표정 smile·worry·wow·wink — **2026-12-02부터 worry(인상 쓴 얼굴)는 쓰지 말고 wow를 씁니다(기원님 요청)**, 소품 none·piggy·calc·doc·wave·thumb·magnify). 옛 캐릭터 원본 `mascot.py`는 쓰지 않습니다. 다른 회사·인물 캐릭터나 실제 기업 로고는 넣지 않습니다.
  - 표지: 왼쪽 위 "2026 Ver.", 오른쪽 위 세무사회 마크 + 세무법인 인성(나눔명조), 캐릭터 + 아래 어두운 그라데이션 위에 굵은 흰 제목, 노란 글씨 "OO series N편".
  - 7장은 매번 형식을 섞습니다: 표지 / 대화(말풍선) / 숫자 타일 / O·X 퀴즈 / 목록 상자 / 계산식 / 상담 안내(프로필 사진·전화·카카오 QR·인스타그램 @recaro79). 장마다 배경색을 바꾸고, 같은 형식이 두 장 연달아 나오지 않게 합니다.
  - 글은 짧게: 한 장에 핵심 하나, 큰 숫자·큰 글씨. 2~6장 아래에 근거 법령과 "YYYY.MM.DD 현행 법령 기준"을 작게 적습니다.
  - 렌더 전에 profile.jpg, qr.png, mark.png, ch/ 가 HTML과 같은 폴더(_ops/cardnews/)에 있어야 합니다.
- 반원(원형 장식선)도 쓰지 않습니다. 카드뉴스 템플릿·홈 첫 화면·미리보기 이미지·QR 명함에서 모두 뺐습니다.
- 카톡 미리보기 이미지(og)도 밝은 테마: 홈 `assets/img/og.jpg`, 안내문 `guide/*-og.png` — 원본은 `_ops/og/`(home.html, guide.py, shot.py). 이미지를 바꾸면 og:image 주소 끝 `?v=` 숫자를 올려야 카톡에 새로 반영됩니다.

## 2. 칼럼 + 카드뉴스 게시 절차
1. `_ops/log.md`에서 다음 번호(NN)와 주제를 확인합니다. 상속·증여·양도 위주, 2~3편마다 종합소득세 또는 법인세 1편.
2. 법제처로 조문·부칙 확인 → 사례 세액을 python으로 계산.
3. 칼럼 HTML: 최신 칼럼(`column/` 중 번호가 가장 큰 파일)을 복사해 같은 구조로 작성
   (핵심 3줄 요약 → 카드뉴스 → 질문 인용 → 가상 사례 → 본문 표 → 세액 비교표 → 체크리스트 → 준비 자료 → 상담 안내 → 태그).
   파일명 `column/NN-영문-슬러그.html`, title/description/og/canonical 모두 교체.
4. 카드뉴스 7장: 새 스타일(v2) — `_ops/cardnews/example_v2.py`의 CARDS를 복사해 문구·색·캐릭터를 바꾸고(spec에 넣으면 publish.py가 template2.html로 렌더)
   `python3 _ops/cardnews/render.py <html절대경로> <출력접두어>` → PNG 7장 → JPG(quality 86)로 `assets/cardnews/NN/1~7.jpg`.
   썸네일 `assets/img/colNN-thumb.jpg`(720×720, 1번 카드 상단 정사각 크롭).
   렌더 전에 template 폴더의 profile.jpg, qr.png가 HTML과 같은 폴더에 있어야 합니다.
5. (홈 카드뉴스 갤러리는 칼럼 목록에서 `/assets/cn.js`가 자동으로 만듭니다. 새 칼럼 HTML은 최신 칼럼을 복사하므로 `cn.js` 스크립트 줄이 들어 있는지 확인)
   `index.html`과 `column/index.html`의 `<!-- COLUMNS:START -->` 바로 아래에 카드 추가.
6. `sitemap.xml`에 URL 추가. 그리고 `python3 _ops/search/build.py` 실행(칼럼 검색 색인 `assets/search.json` 갱신 — 빠뜨리면 새 칼럼 본문이 검색되지 않습니다. 제목은 색인 없이도 검색됨).
7. 모바일(390px) 화면에서 가로 넘침이 없는지 Playwright로 확인.
8. 커밋·푸시 후 `_ops/log.md`에 기록.

## 3. 세법 개정 소식 갱신 (월요일 작업)
- `index.html`의 `<!-- NEWS:START -->`~`<!-- NEWS:END -->`: 최신 소식을 맨 위에 추가, 7~8개만 유지. (화면에서는 '2026년 세법개정안' 카드 아래에 제목만 4건 보이고, 누르면 본문·출처가 펼쳐집니다. 나머지는 '이전 소식 더 보기'로 열립니다. 기사 형식은 기존 `<article class="nw …">` 그대로 씁니다.)
  태그: 시행(class nw g / t-g), 국회 심사(nw a / t-a), 정부안(nw b / t-b).
- `<!-- TIMELINE:START -->`~`END`: 2026년 세법개정안 진행 단계와 "최종 확인" 날짜 갱신. 본회의 의결·공포되면 단계 표시를 바꾸고, 공포된 법률은 법제처에서 확인 후 "시행/시행예정"으로 표기.
- `<!-- SCHEDULE:START -->`~`END`: 지난 일정은 자동으로 숨겨지지만, 앞으로 3~4개월 일정이 늘 5개 이상 있도록 추가. 요일은 python으로 계산, 기한이 토·일·공휴일이면 다음 날(국세기본법 제5조).
- 섹션 머리의 "● YYYY.MM.DD. 확인" 날짜 갱신.
- 개정세법 칼럼 1편(+카드뉴스) 작성: 가장 영향이 큰 개정 사항을 고객 눈높이로 설명.

- **정부 보도자료 정리(월요일 작업에 포함)**: 지난 일주일 동안 나온 **재정경제부(옛 기획재정부) 세제실의 세법 관련 보도자료**(국세청 등 세무 관련 부처 자료 포함)를 확인해 `press/index.html`의 `<!-- PRESS:START -->` 바로 아래에 최신순으로 추가합니다.
  - 원문(부처 누리집·정책브리핑 korea.kr)이나 실제 기사로 확인된 것만 싣고, 출처 링크를 답니다. 정부안·국회 심사 단계는 "확정 아님"을 표시합니다.
  - 형식: `<article class="nw b" id="pYYYYMMDD-부처">` 날짜·부처 → 제목 → 쉬운 요약(3~5줄 목록) → "세무사가 드리는 사장님 체크포인트" 표(조문은 법제처로 확인) → 출처.
  - 같은 보도자료를 중복해 싣지 않습니다. `sitemap.xml`의 /press/ lastmod도 갱신합니다.
  - 사용자가 보도자료 파일(hwpx·pdf)을 주면 같은 형식으로 정리해 올립니다.

## 3-1. 화면 목록 규칙 (2026-11-13)
- 홈: 카드뉴스 8개·칼럼 6개(1440px 이상 큰 화면은 8개)만 보이고 나머지는 '전체 보기'(/column/)로 갑니다. 칼럼 목록 HTML은 전부 그대로 두면 됩니다(자동으로 숨김).
- /column/: 세목 탭(전체·양도·상속·증여·종소·법인·부가/기타) + 12편씩 '더 보기'. 카드의 `.cat` 문구로 자동 분류됩니다.
- 신고 일정: D-day는 날짜 아래 빨간 글씨로 자동 표시, 3건만 보이고 나머지는 '일정 더 보기'. 그 아래 '정부 보도자료 쉽게 읽기'는 /press/ 페이지의 최근 3건을 자동으로 가져와 아코디언으로 보여 줍니다(홈은 따로 고칠 필요 없음).
- /press/: 최근 5건만 보이고 '이전 보도자료 더 보기'.
- 관련 코드: `assets/cn.js`(5~7번), `index.html` 신고 일정 스크립트.

## 3-2. 연락처 저장 버튼 (2026-11-13)
- `/contact.vcf` 링크에는 `download` 속성을 넣지 않습니다(아이폰에서 파일 다운로드로 바뀜). 링크가 있는 페이지는 `</body>` 앞에 `<script src="/assets/vcf.js?v=1" defer></script>`를 넣습니다 — 안드로이드는 연락처 앱 '새 연락처' 화면, 카톡 안 아이폰은 사파리로 열어 줍니다. 연락처 내용은 contact.vcf만 고치면 됩니다.

## 4. 커밋
- 작성자: recaro79 <recaro798@gmail.com>
- 저장소가 없으면 add_repo로 recaro79/recaro79.github.io (push 권한)를 붙이고 clone 합니다.
