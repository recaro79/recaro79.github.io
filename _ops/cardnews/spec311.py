import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 311
SLUG = 'corporate-inventory-valuation-writedown'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '연말 재고조사, 법인세가 달라집니다 — 재고자산 평가방법은 첫해 법인세 신고기한까지 신고(안 하면 선입선출법), 저가법을 신고하면 시가 하락분을 비용으로, 파손·부패 재고는 처분가능 시가로 감액해 손비 처리'
DESC = '법인의 재고자산은 신고한 평가방법(원가법 6가지 또는 저가법)으로 평가하며, 신설법인은 설립일이 속하는 사업연도의 법인세 신고기한까지 신고해야 하고 신고하지 않으면 선입선출법(매매용 부동산은 개별법)으로 평가합니다. 평가방법을 바꾸려면 적용할 사업연도 종료일 3개월 전까지 변경신고합니다. 파손·부패 등으로 정상가격에 팔 수 없는 재고는 사업연도 종료일 현재 처분가능한 시가로 감액해 그 해 비용으로 처리할 수 있습니다. 법인세법 제42조, 시행령 제74조·제78조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제42조, 시행령 제74조·제78조'
TAGS = ['재고자산평가', '저가법', '재고평가손실', '연말재고조사', '법인결산', '부산세무사']
ALTS = ['법인 재고자산 평가 (표지)', '법인 재고자산 평가 (상담 질문)', '법인 재고자산 평가 (평가방법)', '법인 재고자산 평가 (O·X 퀴즈)', '법인 재고자산 평가 (신고 기한)', '법인 재고자산 평가 (감액 계산)', '법인 재고자산 평가 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
12월 결산 법인은 연말에 <b>재고조사</b>를 하시게 됩니다. 창고를 정리하다 보면 <b>유행이 지난 상품, 파손되거나 상한 재고</b>가 나오는데, <b>"이건 팔지도 못하는데 비용으로 처리할 수 없나요?"</b>라는 질문을 받습니다. 재고를 어떻게 평가하느냐에 따라 올해 법인세가 달라집니다. 오늘은 재고자산 평가 규칙을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>재고자산은 법인이 <b>신고한 평가방법</b>(원가법 또는 저가법)으로 평가합니다. 신설법인은 <b>첫 사업연도 법인세 신고기한까지</b> 신고하고, 신고하지 않으면 <b>선입선출법</b>으로 평가됩니다.</li><li><b>저가법</b>을 신고하면 원가보다 시가가 낮은 재고의 차액을 비용으로 반영할 수 있습니다(원가법과 함께 신고).</li><li>평가방법과 관계없이 <b>파손·부패</b> 등으로 정상가격에 팔 수 없는 재고는 사업연도 종료일 현재 <b>처분가능한 시가</b>로 감액해 그 해 비용으로 처리할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제42조, 법인세법 시행령 제74조·제78조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"창고에 물에 젖어 못 파는 상품이 원가로 2천만 원어치 있습니다. 법인세 계산 때 비용으로 처리할 수 있을까요?"</div>

<h2>1. 재고자산 평가방법</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>방법</th></tr>
<tr><td>원가법</td><td>개별법, <b>선입선출법</b>, 후입선출법, 총평균법, 이동평균법, 매출가격환원법 중 하나</td></tr>
<tr><td>저가법</td><td>원가법으로 계산한 가액과 기업회계기준에 따른 <b>시가 중 낮은 금액</b>(저가법을 신고할 때는 비교할 원가법도 함께 신고)</td></tr>
<tr><td>구분 평가</td><td>제품·상품·원재료 등 자산별, 종류별·영업장별로 다른 방법 선택 가능(구분 기장 등 요건)</td></tr>
</table></div>
<p class="small">※ 시행령 제74조①②③.</p>

<h2>2. 신고 기한과 미신고 시 불이익</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>내용</th><th>근거</th></tr>
<tr><td>최초 신고</td><td>신설법인은 <b>설립일이 속하는 사업연도의 법인세 신고기한</b>까지</td><td>시행령 제74조③1호</td></tr>
<tr><td>변경 신고</td><td>변경한 방법을 적용할 사업연도 <b>종료일 3개월 전</b>까지(12월 결산이면 9월 30일)</td><td>시행령 제74조③2호·⑥</td></tr>
<tr><td>신고하지 않은 경우</td><td>세무서가 <b>선입선출법</b>(매매용 부동산은 개별법)으로 평가</td><td>시행령 제74조④1호</td></tr>
<tr><td>신고와 다른 방법 사용·변경신고 없이 변경</td><td>선입선출법으로 평가하되, 신고한 방법의 평가액이 더 크면 신고한 방법</td><td>시행령 제74조④2·3호</td></tr>
<tr><td>늦게 신고</td><td>신고한 사업연도까지는 선입선출법, 그 다음 사업연도부터 신고한 방법</td><td>시행령 제74조⑤</td></tr>
</table></div>

<h2>3. 파손·부패 재고의 감액 — 계산 예시</h2>
<p>㈜○○(가칭, 중소기업)의 연말 재고 중 침수로 정상가격에 팔 수 없는 상품의 원가가 <b>2천만 원</b>이고, 사업연도 종료일 현재 처분가능한 시가(땡처리 가격)는 <b>3백만 원</b>입니다.</p>
<div class="tbl"><table>
<tr><th>항목</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>장부가액(원가)</td><td></td><td>20,000,000</td></tr>
<tr><td>처분가능 시가</td><td>사업연도 종료일 현재</td><td>3,000,000</td></tr>
<tr><td><b>평가손실(손비 계상)</b></td><td>2천만 − 3백만</td><td><b>17,000,000</b></td></tr>
<tr><td>법인세 절감(참고)</td><td>과세표준 2억 원 이하 구간 10% 가정</td><td>1,700,000</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 감액은 감액 사유가 생긴 사업연도에 <b>장부에 손비로 계상</b>해야 인정되며(시행령 제78조③), 평가에 관한 명세서를 함께 제출합니다(법 제42조④). 과세표준 구간·세율은 <a href="/column/294-corporate-tax-calculation-steps.html">칼럼 294</a>를 참고하세요.</p>

<h2>4. 연말 재고조사 체크리스트</h2>
<ul class="check">
<li>☐ 우리 법인이 <b>재고자산 평가방법을 신고</b>했는지, 무엇으로 했는지 확인했다.</li>
<li>☐ 파손·부패·진부화 재고를 <b>사진·목록</b>으로 남기고, 처분가능 시가 근거(견적·매각 내역)를 모았다.</li>
<li>☐ 아예 폐기하는 재고는 <b>폐기 증빙</b>(폐기업체 확인서 등)을 갖췄다.</li>
<li>☐ 다른 결산 점검 사항도 함께 확인했다(<a href="/column/286-year-end-corporate-closing-checklist.html">칼럼 286</a>).</li>
</ul>
<p>재고 평가는 결산 때 한 번 정하면 세금에 바로 반영됩니다. 연말 재고조사 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>재고자산 등 평가방법 신고서(제출 내역)</td><td>신고한 평가방법</td></tr>
<tr><td>연말 재고조사표·수불부</td><td>수량·원가</td></tr>
<tr><td>파손·부패 재고 사진·처분 견적</td><td>처분가능 시가</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">법인 연말 재고조사</div><div class="t">못 파는 재고,<br>비용이 될까요?</div><div class="series">법인세 절세 series 18편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">㈜○○ 대표님</div><div class="say">물에 젖은 재고가<br>원가 <span class="mk">2천만 원</span>,<br>비용 처리 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">처분가능 시가로<br><span class="hl">감액</span>할 수 있어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">평가방법 보기 →</div>
{FT(2, False)}</div>''',
# 3 평가방법
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">신고한 방법으로</div><div class="h1" style="margin-top:8px">재고 평가방법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">원가법<br><span style="color:#1f8a57">선입선출·총평균 등 6가지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">저가법<br><span style="color:#1b5fa8">원가·시가 중 낮은 금액</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">신고 안 하면<br><span style="color:#c0392b">선입선출법</span></div></div>
</div>
{FT(3, True, '법인세법 시행령 제74조①④')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">평가방법 변경은<br>12월 31일에 해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">올해 적용된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 사업연도 종료일<br><b style="font-weight:900">3개월 전(9월 30일)</b>까지 신고해야 해요.</div>
{FT(4, True, '법인세법 시행령 제74조③2호')}</div>''',
# 5 신고 기한
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">12월 결산 법인</div><div class="h1" style="margin-top:8px">신고 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">신설법인 최초 신고<br><span style="color:#1f8a57">첫해 법인세 신고기한</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">방법 변경<br><span style="color:#1b5fa8">9월 30일까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">늦게 신고하면<br><span style="color:#c0392b">그해까지 선입선출법</span></div></div>
</div>
{FT(5, True, '법인세법 시행령 제74조③⑤')}</div>''',
# 6 감액 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">침수 재고 원가 2천만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">감액하면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>원가</small><b style="color:#ff5c8a;font-size:60px">2,000만</b></div><div class="op">→</div><div class="bx"><small>처분가능 시가</small><b style="color:#2fa36b;font-size:60px">300만</b></div></div>
<div class="total" style="top:610px"><small>올해 비용(평가손실)</small><b>1,700만 원</b><span>장부에 손비로 계상해야 인정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">법인세 10% 구간</b>이면<br>약 170만 원 절감</div>
{FT(6, True, '법인세법 제42조③1호, 시행령 제78조③1호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '재고조사 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">재고</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
