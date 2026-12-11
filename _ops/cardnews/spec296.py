import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 296
SLUG = 'presale-apartment-holding-period'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '분양받은 새 아파트, 보유기간은 언제부터 셀까요? — 분양 계약일이 아니라 잔금일(잔금이 먼저면 완공일)부터, 2년 전에 팔면 주택 세율 60~70%, 조정대상지역 거주요건은 취득 당시 기준과 계약일 무주택 예외'
DESC = '분양받은 아파트의 1세대1주택 비과세 보유기간과 단기 양도 세율의 보유기간은 분양 계약일이 아니라 취득일, 즉 잔금을 치른 날(잔금을 완공 전에 치렀다면 사용승인일 등 완성일)부터 계산합니다. 2년이 안 돼 팔면 1년 이상 60%, 1년 미만 70% 세율입니다. 취득 당시 조정대상지역이면 2년 거주가 필요하지만, 조정대상지역 공고 전에 계약·계약금을 지급했고 그날 무주택 세대였다면 거주요건이 없습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제98조·제104조, 시행령 제154조·제162조'
TAGS = ['분양아파트', '보유기간', '취득시기', '1세대1주택', '단기양도', '부산세무사']
ALTS = ['분양 아파트 보유기간 (표지)', '분양 아파트 보유기간 (상담 질문)', '분양 아파트 보유기간 (취득일)', '분양 아파트 보유기간 (O·X 퀴즈)', '분양 아파트 보유기간 (세금 비교)', '분양 아파트 보유기간 (거주요건)', '분양 아파트 보유기간 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>"분양 계약한 지 3년이 넘었으니 이제 팔아도 비과세죠?"</b> 새 아파트에 입주하신 분들께 자주 듣는 질문입니다. 그런데 양도소득세에서 보유기간은 <b>분양 계약일이 아니라 아파트를 취득한 날</b>부터 셉니다. 오늘은 분양 아파트의 취득일과 보유·거주기간을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>분양 아파트의 취득일은 <b>잔금을 치른 날</b>입니다. 잔금을 완공 전에 치렀다면 <b>완공일(사용승인일 등)</b>, 잔금 전에 등기했다면 등기접수일입니다.</li><li>분양권으로 가지고 있던 기간은 주택 보유기간에 들어가지 않습니다. 취득 후 <b>2년 안에 팔면</b> 주택 세율 <b>60%(1년 미만 70%)</b>입니다.</li><li>취득 당시 조정대상지역이면 <b>2년 거주</b>가 필요하지만, <b>조정대상지역 공고 전에 계약·계약금 지급</b>을 했고 그날 <b>무주택 세대</b>였다면 거주요건이 없습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제98조·제104조, 소득세법 시행령 제154조①·제162조① / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2023년에 분양 계약하고 올해 6월에 입주했습니다. 내년 말에 팔면 비과세인가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>정○○ 님(가칭) 세대는 무주택 상태에서 2023년 5월 아파트를 <b>5억 원</b>에 분양 계약했고, 2026년 6월 잔금을 치르고 입주했습니다(완공 후 잔금). 다른 주택은 없습니다. 2027년 12월에 <b>6억 원</b>에 팔면(중개수수료 등 5백만 원) 어떻게 될까요?</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 취득일은 언제인가요</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>취득일</th><th>근거</th></tr>
<tr><td>완공 후 잔금을 치른 경우(일반적)</td><td><b>잔금 청산일</b></td><td>소득세법 제98조</td></tr>
<tr><td>잔금 전에 소유권이전등기를 한 경우</td><td>등기접수일</td><td>시행령 제162조①2호</td></tr>
<tr><td>잔금을 치른 날까지 아파트가 완성되지 않은 경우</td><td><b>완성된 날</b>(사용승인서 교부일, 그 전에 임시사용승인·사실상 사용이 있으면 그중 빠른 날)</td><td>시행령 제162조①8호·4호</td></tr>
</table></div>
<p>사례의 취득일은 <b>2026년 6월 잔금일</b>입니다. 2023년 5월 계약부터 2026년 6월까지 분양권으로 가지고 있던 3년은 주택 보유기간에 들어가지 않습니다.</p>

<h2>2. 2027년 12월에 팔면 — 세금 비교</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2027년 12월 양도(보유 1년 6개월)</th><th>2028년 6월 이후 양도(보유 2년 이상)</th></tr>
<tr><td>1세대1주택 비과세</td><td>보유 2년 미달 → 과세</td><td>양도가액 12억 원 이하 → <b>비과세</b>(거주요건은 아래 3번 참고)</td></tr>
<tr><td>양도차익</td><td>6억 − 5억 − 5백만 = 95,000,000원</td><td>—</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>92,500,000원</td><td>—</td></tr>
<tr><td>세율</td><td>주택 1년 이상 2년 미만 <b>60%</b></td><td>—</td></tr>
<tr><td>양도소득세</td><td>55,500,000원</td><td>0원</td></tr>
<tr><td>지방소득세 포함</td><td><b>61,050,000원</b></td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 6개월 차이로 약 6,105만 원의 세금이 달라집니다. 단기 양도 세율은 <a href="/column/79-short-term-transfer-tax-rate.html">칼럼 79</a>를 참고하세요.</p>

<h2>3. 조정대상지역이라면 — 거주요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>원칙</td><td><b>취득 당시</b> 조정대상지역에 있는 주택은 보유기간 2년 이상 + 그 보유기간 중 <b>거주 2년 이상</b>이어야 비과세(시행령 제154조① 본문)</td></tr>
<tr><td>예외</td><td>조정대상지역 <b>공고가 있은 날 이전에 매매계약을 체결하고 계약금을 지급</b>한 사실이 증빙으로 확인되고, 그 세대가 <b>계약금 지급일 현재 주택을 보유하지 않은</b> 경우 → 거주요건 없음(같은 항 제5호)</td></tr>
<tr><td>거주기간 계산</td><td>주민등록표 등본상 전입일부터 전출일까지(같은 조 ⑥)</td></tr>
</table></div>
<p>분양 아파트는 계약부터 입주까지 몇 년이 걸리기 때문에, 그사이 조정대상지역으로 지정되는 경우가 있습니다. <b>계약 당시 무주택이었는지, 계약금을 언제 냈는지</b>를 꼭 확인해 두세요.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 보유기간을 <b>잔금일(또는 완공일·등기접수일)</b>부터 계산했다.</li>
<li>☐ 분양권 상태에서 팔면 주택이 아니라 <b>분양권 세율</b>이 적용된다는 점을 알았다(<a href="/column/106-presale-right-one-house-exemption.html">칼럼 106</a>).</li>
<li>☐ 취득 당시 조정대상지역인지, <b>계약금 지급일 무주택 예외</b>에 해당하는지 확인했다.</li>
<li>☐ 일시적 2주택이라면 종전 주택 처분 기한도 함께 확인했다(<a href="/column/04-temporary-two-house.html">칼럼 04</a>).</li>
</ul>
<p>새 아파트는 날짜 하나로 세금이 수천만 원 달라질 수 있습니다. 매도 계획을 세우시기 전에 잔금일과 계약서부터 함께 확인해 보시길 권합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분양계약서·계약금 납부 영수증</td><td>계약일·계약금 지급일</td></tr>
<tr><td>잔금 납부 영수증·등기부등본</td><td>취득일</td></tr>
<tr><td>주민등록표 초본(주소 이력)</td><td>거주기간·계약 당시 세대 현황</td></tr>
<tr><td>세대원 전체 주택 보유 현황</td><td>1세대1주택 여부</td></tr>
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
<img class="ch" src="ch/wink-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">분양받은 새 아파트</div><div class="t">보유기간은<br>언제부터 셀까요?</div><div class="series">양도세 절세 series 32편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 님</div><div class="say">분양 계약한 지<br><span class="mk">3년</span>이 넘었으니<br>이제 비과세죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">아니요, <span class="hl">잔금일</span>부터<br>2년이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">취득일 보기 →</div>
{FT(2, False)}</div>''',
# 3 취득일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">분양 아파트의</div><div class="h1" style="margin-top:8px">취득일은?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">완공 후 잔금<br><span style="color:#1f8a57">잔금 치른 날</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">잔금이 완공보다 먼저<br><span style="color:#1b5fa8">완공일(사용승인 등)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">잔금 전 등기<br><span style="color:#c0392b">등기접수일</span></div></div>
</div>
{FT(3, True, '소득세법 제98조, 시행령 제162조①2·4·8호')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">분양권으로 가진<br>기간도 주택<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">보유기간이다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 주택 보유기간은<br><b style="font-weight:900">취득일(잔금일 등)</b>부터 세요.</div>
{FT(4, True, '소득세법 제95조④·제98조')}</div>''',
# 5 세금 비교
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5억 분양 → 6억 양도, 1주택 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">6개월 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1년 6개월</small><b style="color:#ff5c8a;font-size:60px">6,105만</b></div><div class="op">vs</div><div class="bx"><small>2년 이상</small><b style="color:#2fa36b;font-size:60px">0원</b></div></div>
<div class="total" style="top:610px"><small>2년 미만 주택 세율</small><b>60% · 70%</b><span>1년 이상 60%, 1년 미만 70%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">지방소득세 포함</b><br>2년 채우면 12억 원 이하<br>1세대1주택 비과세</div>
{FT(5, True, '소득세법 제104조①, 시행령 제154조①')}</div>''',
# 6 거주요건
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">취득 당시 조정대상지역이면</div><div class="h1" style="margin-top:8px">2년 거주?</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">원칙<br><span style="color:#c0392b">보유 중 2년 거주</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지정 공고 전 계약<br><span style="color:#1b5fa8">+ 계약금 지급</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">그날 무주택 세대면<br><span style="color:#1f8a57">거주요건 없음</span></div></div>
</div>
{FT(6, True, '소득세법 시행령 제154조① 본문·5호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '매도 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">잔금일</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
