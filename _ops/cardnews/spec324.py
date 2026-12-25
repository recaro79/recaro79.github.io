import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 324
SLUG = 'death-during-real-estate-contract-inheritance'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '부동산을 팔거나 사는 도중에 부모님이 돌아가셨다면 — 판 쪽은 "받을 잔금", 산 쪽은 "이미 낸 계약금·중도금"이 상속재산입니다, 낸 돈은 금융재산 상속공제 대상이 아닙니다'
DESC = '피상속인이 부동산 양도계약을 맺고 잔금을 받기 전에 사망하면 양도대금 전액에서 상속개시 전에 받은 계약금·중도금을 뺀 잔액이 상속재산가액이고, 양수계약을 맺고 잔금을 치르기 전에 사망하면 이미 지급한 계약금·중도금이 상속재산에 포함됩니다(상속세 및 증여세법 기본통칙 2-0…3). 국세청은 이때 지급한 계약금·중도금은 권리로서 상속재산이며 금융재산 상속공제 대상이 아니라고 회신했습니다(서면인터넷방문상담4팀-1003, 2008.4.22.). 2026-12-25 현행 법령 기준.'
OGDESC = '상증법 제2조·제22조, 기본통칙 2-0…2·2-0…3, 서면4팀-1003, 재삼46014-2646'
TAGS = ['상속세', '상속재산', '매매계약중사망', '잔금', '금융재산상속공제', '부산세무사']
ALTS = ['매매계약 도중 사망과 상속재산 (표지)', '매매계약 도중 사망과 상속재산 (상담 질문)', '매매계약 도중 사망과 상속재산 (판 경우·산 경우)', '매매계약 도중 사망과 상속재산 (O·X 퀴즈)', '매매계약 도중 사망과 상속재산 (계산 예시)', '매매계약 도중 사망과 상속재산 (꼭 챙길 것)', '매매계약 도중 사망과 상속재산 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연세 드신 부모님께서 집이나 땅을 <b>팔기로 계약</b>하셨는데 잔금을 받기 전에 돌아가시거나, 반대로 새 집을 <b>사기로 계약</b>하고 중도금까지 내신 뒤 돌아가시는 일이 생각보다 자주 있습니다. 이럴 때 상속세 신고서에는 <b>"그 부동산"</b>을 적어야 할까요, <b>"돈"</b>을 적어야 할까요? 국세청 기본통칙과 해석으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>팔던 중</b> 돌아가셨다면: <b>양도대금 전액 − 사망 전에 받은 계약금·중도금</b> = 상속재산(받을 잔금). 이미 받은 돈은 남아 있는 예금·현금 등으로 따로 잡힙니다.</li><li><b>사던 중</b> 돌아가셨다면: 이미 <b>낸 계약금·중도금</b>이 상속재산(부동산을 받을 권리)입니다.</li><li>사던 중 낸 계약금·중도금은 <b>금융재산이 아니어서</b> 금융재산 상속공제(최대 2억 원)를 받을 수 없습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조3호·제22조, 같은 법 기본통칙 2-0…3, 국세청 서면인터넷방문상담4팀-1003(2008.4.22.) / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 상가를 10억 원에 팔기로 하고 중도금까지 받으셨는데, 잔금 날을 앞두고 돌아가셨습니다. 상속세 신고 때 상가를 10억 원으로 적어야 하나요?"</div>

<h2>1. 판 경우와 산 경우, 상속재산이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>상속재산으로 잡는 것</th><th>금액</th></tr>
<tr><td><b>팔기로 계약</b>하고 잔금 전 사망</td><td>매수인에게 <b>받을 잔금</b>(채권)</td><td>양도대금 전액 − 사망 전 받은 계약금·중도금<br>(양도대금이 불분명하면 그 부동산의 세법상 평가액 기준)</td></tr>
<tr><td><b>사기로 계약</b>하고 잔금 전 사망</td><td>부동산을 넘겨받을 <b>권리</b></td><td>이미 지급한 계약금 + 중도금</td></tr>
<tr><td>잔금까지 치렀지만 <b>등기 전</b> 사망</td><td>그 <b>부동산</b></td><td>부동산 평가액</td></tr>
</table></div>
<p class="small">※ 근거: 상속세 및 증여세법 기본통칙 2-0…3①②. 잔금까지 지급했으나 소유권이전등기를 마치지 못하고 사망한 경우 그 부동산이 상속재산에 포함된다는 국세청 회신(재삼46014-2646, 1996.11.28.)이 서면4팀-1003에 인용되어 있습니다. 상속 뒤 상속인 명의로 "매매"·"증여"를 원인으로 등기하더라도 피상속인의 재산이었다면 상속재산에 포함되고, 그 재산에 별도로 증여세를 매기지는 않습니다(기본통칙 2-0…2①).</p>

<h2>2. 낸 계약금·중도금은 금융재산이 아닙니다</h2>
<p>국세청은 피상속인이 집을 사기로 하고 계약금·중도금을 낸 뒤 사망한 사례에서, 그 계약금·중도금은 <b>권리로서 상속재산</b>에 포함되며 <b>금융재산 상속공제 대상이 아니라고</b> 회신했습니다(서면4팀-1003). 예금으로 남아 있었다면 받을 수 있었던 공제를 받지 못할 수 있다는 뜻입니다. 금융재산 상속공제의 계산 방법은 <a href="/column/17-financial-asset-deduction.html">칼럼 17</a>을 참고하세요.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>사례</th><th>계산</th><th>상속재산(원)</th></tr>
<tr><td>A. 상가 10억 원에 매도, 계약금 1억·중도금 4억 수령 후 사망</td><td>10억 − (1억 + 4억)</td><td><b>500,000,000</b> (받을 잔금)</td></tr>
<tr><td>B. 아파트 8억 원에 매수, 계약금 8천만·중도금 3억 2천만 지급 후 사망</td><td>8천만 + 3억 2천만</td><td><b>400,000,000</b> (권리, 금융재산공제 제외)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 사례 A에서 사망 전에 받은 5억 원은 상가가 아니라, 상속개시일 현재 남아 있는 예금 등으로 상속재산에 들어갑니다. 사망 전 1~2년 안에 재산을 처분한 돈의 쓰임새를 밝히지 못하면 상속재산으로 추정될 수 있습니다(<a href="/column/189-pre-death-withdrawal-presumed-inheritance.html">칼럼 189</a>).</p>

<h2>4. 꼭 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>매매계약서</b>와 계약금·중도금을 주고받은 <b>통장 내역</b>을 보관했다.</li>
<li>☐ 판 경우: 사망 전에 받은 계약금·중도금이 <b>지금 어디에</b> 있는지(예금·대출 상환 등) 정리했다.</li>
<li>☐ 산 경우: 남은 잔금을 누가 어떤 돈으로 냈는지, 등기를 누구 명의로 했는지 정리했다.</li>
<li>☐ 상속세 신고기한(사망일이 속하는 달 말일부터 <b>6개월</b>)과 취득세 기한을 확인했다(<a href="/column/151-inheritance-tax-deadlines-timeline.html">칼럼 151</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>부동산 매매계약서</td><td>매매대금·계약금·중도금·잔금일</td></tr>
<tr><td>피상속인 통장 거래내역</td><td>계약금·중도금 입출금, 남은 잔액</td></tr>
<tr><td>등기사항증명서</td><td>등기 원인·명의</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-lilac">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">매매계약 도중 돌아가셨다면</div><div class="t">상속재산은<br>집일까 돈일까</div><div class="series">상속세 절세 series 15편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 고객님</div><div class="say">아버지가 상가를 팔다가<br><span class="mk">잔금 전에</span> 돌아가셨어요</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">상가가 아니라<br><span class="hl">받을 잔금</span>이 상속재산이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">경우별 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">무엇이 상속재산?</div><div class="h1" style="margin-top:8px">경우별 한눈에</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">팔던 중 사망<br><span style="color:#1f8a57">받을 잔금</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사던 중 사망<br><span style="color:#1b5fa8">낸 계약금·중도금</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">잔금 냈는데 등기 전<br><span style="color:#c0392b">그 부동산</span></div></div>
</div>
{FT(3, True, '상증법 기본통칙 2-0…3')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">집 사려고 낸 중도금도<br>예금처럼 금융재산<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제를 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 낸 계약금·중도금은 <b style="font-weight:900">권리</b>라서<br>금융재산 상속공제 대상이 아니에요.</div>
{FT(4, True, '상증법 제22조, 서면4팀-1003')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10억 상가, 5억 받고 사망 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">상속재산은</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도대금</small><b style="color:#ff5c8a;font-size:60px">10억</b></div><div class="op">−</div><div class="bx"><small>받은 계약·중도금</small><b style="color:#2fa36b;font-size:60px">5억</b></div></div>
<div class="total" style="top:610px"><small>받을 잔금 = 상속재산</small><b>5억 원</b><span>받은 5억 원은 남은 예금 등으로 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">상가 10억</b>으로<br>적는 게 아니에요</div>
{FT(5, True, '상증법 기본통칙 2-0…3①')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">신고 전에</div><div class="h1" style="margin-top:8px">꼭 챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">매매계약서<br><span style="color:#1f8a57">대금·지급일 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">받은 돈의 행방<br><span style="color:#1b5fa8">통장 내역 정리</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">신고기한<br><span style="color:#c0392b">달 말일부터 6개월</span></div></div>
</div>
{FT(6, True, '상증법 제67조')}</div>''',
CTA('계약 중 상속이라면', '<span class="hl">계약서·통장</span>부터!', '2026.12.25'),
]
