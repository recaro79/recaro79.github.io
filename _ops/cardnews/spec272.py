import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 272
SLUG = 'vat-second-half-final-return-2027'
CAT = '부가가치세'
DATE = '2026-12-11'
TITLE = '개인사업자 2026년 2기 부가세 확정신고, 2027년 1월 25일까지 — 7~12월 6개월분을 신고하고 10월에 낸 예정고지 세액은 빼고 납부, 환급은 기한 후 30일(조기환급 15일) 안에'
DESC = '개인 일반과세자는 7월 1일부터 12월 31일까지의 제2기 부가가치세를 과세기간이 끝난 후 25일 이내, 즉 2027년 1월 25일(월)까지 확정신고·납부합니다. 10월에 직전 과세기간 납부세액의 50%로 고지된 예정고지 세액(50만 원 미만은 고지하지 않음)은 빼고 냅니다. 사업 부진 등으로 예정신고를 한 경우에는 10~12월분만 신고합니다. 환급세액은 확정신고기한 후 30일(영세율·사업설비 투자 등 조기환급 대상은 15일) 안에 돌려받습니다. 부가가치세법 제48조·제49조·제59조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '부가가치세법 제48조·제49조·제59조'
TAGS = ['부가세확정신고', '1월25일', '예정고지', '개인사업자', '부가가치세', '부산세무사']
ALTS = ['2기 부가세 확정신고 (표지)', '2기 부가세 확정신고 (상담 질문)', '2기 부가세 확정신고 (일정)', '2기 부가세 확정신고 (O·X 퀴즈)', '2기 부가세 확정신고 (계산)', '2기 부가세 확정신고 (준비 사항)', '2기 부가세 확정신고 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이 지나면 개인사업자 사장님들께 가장 먼저 다가오는 세금 일정이 <b>1월 부가가치세 확정신고</b>입니다. <b>"10월에 고지서로 이미 냈는데 1월에 또 내야 하나요?"</b>라는 질문을 많이 받습니다. 오늘은 2026년 제2기 부가세 확정신고 일정과 계산 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>개인 일반과세자의 2026년 제2기(<b>7월 1일~12월 31일</b>) 부가세는 <b>2027년 1월 25일(월)</b>까지 확정신고·납부합니다.</li><li>10월에 낸 <b>예정고지 세액</b>(직전 과세기간 납부세액의 50%, 50만 원 미만은 고지 안 함)은 빼고 나머지를 냅니다.</li><li>환급세액은 확정신고기한 후 <b>30일</b>(영세율·사업설비 투자 등 조기환급은 <b>15일</b>) 안에 돌려받습니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제48조·제49조·제59조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10월에 부가세 고지서가 와서 300만 원을 냈는데, 1월에 또 신고해야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>정○○ 사장님(가칭)은 음식점을 운영하는 개인 일반과세자입니다. 2026년 제1기 납부세액이 600만 원이어서 10월에 <b>예정고지 300만 원</b>을 냈습니다. 2026년 7~12월 매출세액은 <b>1,500만 원</b>, 매입세액은 <b>800만 원</b>입니다(공제·감면은 없다고 가정).</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 개인 일반과세자 2기 부가세 일정</h2>
<div class="tbl"><table>
<tr><th>시기</th><th>내용</th><th>근거</th></tr>
<tr><td>10월(예정고지)</td><td>직전 과세기간(1기) 납부세액의 50%를 세무서가 고지·징수. 50만 원 미만이거나 간이과세자에서 일반과세자로 바뀐 경우 등은 고지하지 않음</td><td>부가가치세법 제48조③</td></tr>
<tr><td>10월(예정신고 선택)</td><td>휴업·사업 부진 등 대통령령 사유가 있으면 예정고지 대신 7~9월 실적으로 신고·납부 가능</td><td>제48조④</td></tr>
<tr><td><b>2027.1.25.(월)</b></td><td>7~12월 과세표준·세액 확정신고, 예정고지 세액을 뺀 금액 납부(예정신고했다면 10~12월분만 신고)</td><td>제49조</td></tr>
<tr><td>환급</td><td>확정신고기한 후 30일 안, 영세율·사업설비 신설·취득 등 조기환급은 15일 안</td><td>제59조</td></tr>
</table></div>
<p>간이과세자는 1월 1일~12월 31일이 하나의 과세기간이라 역시 <b>1월 25일</b>까지 1년분을 신고합니다(<a href="/column/148-simplified-vat-taxpayer-2026.html">칼럼 148</a>). 법인사업자는 원칙적으로 10월에 예정신고를 하므로 1월에는 10~12월분을 신고합니다.</p>

<h2>2. 정○○ 사장님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>7~12월 매출세액</td><td>15,000,000</td></tr>
<tr><td>7~12월 매입세액</td><td>△8,000,000</td></tr>
<tr><td>2기 납부세액</td><td>7,000,000</td></tr>
<tr><td>10월 예정고지 납부액</td><td>△3,000,000</td></tr>
<tr><td><b>1월 25일까지 낼 세액</b></td><td><b>4,000,000</b></td></tr>
</table></div>
<p>음식점이라면 농산물 등 의제매입세액공제(<a href="/column/237-restaurant-deemed-input-tax-credit.html">칼럼 237</a>)와 신용카드 매출 세액공제(<a href="/column/247-card-sales-vat-credit-1-3-percent.html">칼럼 247</a>)를 반영하면 실제 납부세액은 더 줄어듭니다.</p>
<p class="small">※ python으로 계산·검산했고, 2027년 1월 25일이 월요일인 것도 확인했습니다.</p>

<h2>3. 이렇게 준비하세요</h2>
<ul class="check">
<li>☐ 12월분 <b>세금계산서</b>를 2027년 1월 11일(1월 10일이 일요일이라 다음 날)까지 발급했다(<a href="/column/246-tax-invoice-late-issuance-penalty.html">칼럼 246</a>).</li>
<li>☐ 사업용 카드·현금영수증 <b>매입 내역</b>을 홈택스에서 확인하고, 공제받지 못하는 항목(승용차·접대 등)을 걸러냈다.</li>
<li>☐ 10월 <b>예정고지 납부 여부</b>와 금액을 확인했다.</li>
<li>☐ 시설 투자로 매입세액이 많으면 <b>조기환급</b> 신고를 검토했다.</li>
</ul>
<p>부가세 신고는 매입 자료를 빠짐없이 챙기는 것이 절세의 시작입니다. 자료 정리가 어려우시면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매출·매입 세금계산서, 계산서</td><td>매출세액·매입세액</td></tr>
<tr><td>카드 매출·현금영수증 내역</td><td>매출 누락 여부·카드 세액공제</td></tr>
<tr><td>사업용 카드 매입 내역</td><td>공제 가능 매입세액</td></tr>
<tr><td>10월 예정고지서·납부 영수증</td><td>기납부세액</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">개인사업자 2기 부가세</div><div class="t">2027년<br>1월 25일까지</div><div class="series">부가세·기타 series 17편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 사장님</div><div class="say">10월에 <span class="mk">300만 원</span><br>냈는데 1월에<br>또 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">낸 만큼 빼고<br><span class="hl">나머지만</span> 내요</div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">일정 보기 →</div>
{FT(2, False)}</div>''',
# 3 일정
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">개인 일반과세자</div><div class="h1" style="margin-top:8px">2기 부가세 일정</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">10월 예정고지<br><span style="color:#c0392b">1기 세액의 50%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1월 25일(월)<br><span style="color:#1b5fa8">7~12월 확정신고</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">환급<br><span style="color:#1f8a57">30일(조기 15일)</span></div></div>
</div>
{FT(3, True, '부가가치세법 제48조③·제49조·제59조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">10월에 고지서가<br>안 왔다면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">세금이 없는 것?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 50만 원 미만이면 고지만 안 할 뿐,<br><b style="font-weight:900">1월에 6개월분을 신고·납부</b>해요.</div>
{FT(4, True, '부가가치세법 제48조③1호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">음식점 · 7~12월 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">1월 납부세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2기 납부세액</small><b style="color:#2fa36b">700만</b></div><div class="op">−</div><div class="bx"><small>10월 예정고지</small><b style="color:#ff5c8a">300만</b></div></div>
<div class="total" style="top:610px"><small>2027.1.25.(월)까지</small><b>400만 원</b><span>의제매입·카드 세액공제 반영 전</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">계산</b><br>· 매출세액 1,500만<br>· 매입세액 800만</div>
{FT(5, True, '부가가치세법 제49조②')}</div>''',
# 6 준비
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">1월 전에</div><div class="h1" style="margin-top:8px">이렇게 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">12월 세금계산서<br><span style="color:#c0392b">2027.1.11.까지 발급</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사업용 카드 매입<br><span style="color:#1b5fa8">공제·불공제 구분</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">시설 투자했다면<br><span style="color:#1f8a57">조기환급 검토</span></div></div>
</div>
{FT(6, True, '부가가치세법 제34조·제59조②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '1월 부가세 신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">매입 자료</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
