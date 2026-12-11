import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 304
SLUG = 'buyer-pays-capital-gains-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '"양도세는 매수인이 내기로" 특약하셨다면 — 매수인이 대신 낸 양도세도 양도가액에 더해져 세금이 다시 늘어납니다, 납세의무자는 여전히 파는 사람, 약정 없이 대신 내 주면 증여세(국세청 해석)'
DESC = '부동산 매매계약에서 매수인이 양도소득세를 부담하기로 약정하고 실제로 지급했다면, 그 양도소득세 상당액을 포함한 금액이 양도가액이 됩니다. 이 경우에도 양도소득세 납세의무자는 파는 사람이고, 매매 약정 없이 매수인이 아무 조건 없이 대신 내 주면 증여세 문제가 생길 수 있습니다(국세청 부동산거래관리과-899, 사전-2021-법령해석재산-1064, 서면4팀-2093). 사례로 늘어나는 세금을 계산했습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제88조·제96조, 국세청 해석(부동산거래관리과-899 등)'
TAGS = ['양도세매수인부담', '양도가액', '매매특약', '양도소득세', '부동산계약', '부산세무사']
ALTS = ['양도세 매수인 부담 특약 (표지)', '양도세 매수인 부담 특약 (상담 질문)', '양도세 매수인 부담 특약 (핵심)', '양도세 매수인 부담 특약 (O·X 퀴즈)', '양도세 매수인 부담 특약 (계산)', '양도세 매수인 부담 특약 (계약 체크)', '양도세 매수인 부담 특약 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
토지 거래를 하다 보면 <b>"매도인 손에 5억 원이 남게, 양도세는 매수인이 내 주는 조건"</b>으로 계약하시는 경우가 있습니다. 그런데 이렇게 하면 <b>매수인이 대신 내 준 양도세만큼 양도가액이 늘어나</b> 세금이 다시 커집니다. 오늘은 양도세 매수인 부담 특약의 세금 효과를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>매수인이 양도세를 부담하기로 약정하고 실제로 지급하면, 그 양도세 상당액을 <b>포함한 금액이 양도가액</b>입니다.</li><li>그래도 양도소득세 <b>납세의무자는 파는 사람(양도자)</b>입니다. 매수인이 내지 않으면 매도인이 내야 합니다.</li><li>매매 약정과 관계없이 매수인이 <b>아무 조건 없이 대신 내 주면</b> 그 금액은 <b>증여</b>로 볼 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조·제96조, 국세청 부동산거래관리과-899(2010.7.9.)·사전-2021-법령해석재산-1064(2021.10.1.)·서면4팀-2093(2007.7.9.) / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"땅을 5억 원에 팔면서 양도세는 매수인이 내 주기로 했습니다. 그럼 저는 세금 걱정 없는 거죠?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>세법상 처리</th><th>근거</th></tr>
<tr><td>매매계약에서 매수인이 양도세를 부담하기로 <b>약정하고 실제 지급</b></td><td>그 양도세 상당액을 <b>포함한 가액</b>을 양도가액으로 봄</td><td>국세청 부동산거래관리과-36(2010.1.14.), 사전-2021-법령해석재산-1064</td></tr>
<tr><td>매수인이 부담하기로 했지만 내지 않음</td><td>납세의무자는 여전히 <b>양도한 사람</b></td><td>부동산거래관리과-899(2010.7.9.)</td></tr>
<tr><td>약정 없이 계약 후 매수인이 <b>조건 없이 대신 납부</b></td><td>대신 낸 양도세를 양도자에게 <b>증여</b>한 것으로 보아 증여세 과세 가능(사실판단)</td><td>서면4팀-2093(2007.7.9.)</td></tr>
<tr><td>매수인이 주택신축판매업자 등 사업자</td><td>매수인은 그 세액 상당액을 <b>매입원가</b>로 필요경비 산입</td><td>소득세법 기본통칙 97-6(위 해석에 인용)</td></tr>
</table></div>
<p class="small">※ 양도가액은 양도자와 양수자가 실제로 거래한 가액, 즉 자산의 양도와 대가관계에 있는 금전과 그 밖의 재산가액입니다(소득세법 제88조 5호·제96조①).</p>

<h2>2. 세금이 얼마나 늘어날까요 — 계산 예시</h2>
<p>김○○ 님(가칭)이 10년 보유한 토지(취득가액 3억 원, 비사업용 토지 아님)를 5억 원에 팔면서, 매수인이 "5억 원 기준 양도세"를 부담하기로 약정하고 실제로 지급한 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>5억 원 기준</th><th>양도세를 더한 양도가액 기준</th></tr>
<tr><td>양도가액</td><td>500,000,000원</td><td>539,910,000원</td></tr>
<tr><td>양도차익</td><td>200,000,000원</td><td>239,910,000원</td></tr>
<tr><td>장기보유특별공제(10년 20%)</td><td>△40,000,000원</td><td>△47,982,000원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>157,500,000원</td><td>189,428,000원</td></tr>
<tr><td>양도소득세</td><td>39,910,000원</td><td><b>52,042,640원</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 지방소득세는 따로 붙습니다(<a href="/column/174-capital-gains-local-income-tax.html">칼럼 174</a>).</p>
<p>매수인이 5억 원 기준 양도세 <b>3,991만 원</b>만 부담하기로 했다면, 양도가액이 늘어나며 생긴 차액 <b>약 1,213만 원</b>은 누가 낼지가 남습니다. 그래서 특약을 둘 때에는 <b>"양도세 전액"인지 "얼마까지"인지</b>를 계약서에 분명히 적어 두셔야 다툼이 없습니다.</p>

<h2>3. 계약 전에 확인하세요</h2>
<ul class="check">
<li>☐ 양도세 부담 특약을 <b>매매계약서에 명시</b>하고, 부담 범위(전액·한도)를 정했다.</li>
<li>☐ 양도가액에 매수인 부담 양도세를 <b>더해서 신고</b>해야 한다는 점을 알았다.</li>
<li>☐ 매수인이 내지 않으면 <b>매도인이 납세의무자</b>라는 점을 대비했다(지급 시기·담보 등).</li>
<li>☐ 지방소득세도 함께 부담하는지 정했다.</li>
</ul>
<p>양도세 부담 특약은 계산과 계약 문구가 함께 맞아야 합니다. 계약서에 도장 찍기 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서(특약 문구 포함)</td><td>양도가액·부담 범위</td></tr>
<tr><td>취득 계약서·필요경비 증빙</td><td>양도차익</td></tr>
<tr><td>등기부등본</td><td>보유기간·장기보유특별공제</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">양도세 매수인 부담 특약</div><div class="t">"세금은 사는 분이"<br>정말 끝일까요?</div><div class="series">양도세 절세 series 34편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 님</div><div class="say">양도세는 <span class="mk">매수인</span>이<br>내 주기로 했어요.<br>저는 걱정 없죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">그 세금만큼<br><span class="hl">양도가액</span>이 늘어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 보기 →</div>
{FT(2, False)}</div>''',
# 3 핵심
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">국세청 해석</div><div class="h1" style="margin-top:8px">세 가지 핵심</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">매수인이 낸 양도세<br><span style="color:#c0392b">양도가액에 포함</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">납세의무자는<br><span style="color:#1b5fa8">여전히 파는 사람</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">약정 없이 대신 내면<br><span style="color:#1f8a57">증여세 문제</span></div></div>
</div>
{FT(3, True, '국세청 부동산거래관리과-899, 서면4팀-2093')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">매수인이 양도세를<br>안 내면 매도인은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">책임이 없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 특약이 있어도<br><b style="font-weight:900">납세의무자는 매도인</b>이에요.</div>
{FT(4, True, '국세청 부동산거래관리과-899(2010.7.9.)')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5억 원 토지 · 10년 보유 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금이 다시 늘어요</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>5억 기준</small><b style="color:#2fa36b;font-size:60px">3,991만</b></div><div class="op">→</div><div class="bx"><small>세금 더한 가액</small><b style="color:#ff5c8a;font-size:60px">5,204만</b></div></div>
<div class="total" style="top:610px"><small>늘어난 양도세</small><b>약 1,213만 원</b><span>누가 낼지 계약서에 정해야</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">양도가액</b><br>5억 + 3,991만<br>= 5억 3,991만 원</div>
{FT(5, True, '소득세법 제95조·제96조·제104조')}</div>''',
# 6 계약 체크
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">도장 찍기 전에</div><div class="h1" style="margin-top:8px">계약 체크</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">부담 범위<br><span style="color:#1f8a57">전액? 한도?</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지급 시기<br><span style="color:#1b5fa8">신고·납부 기한 전</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">지방소득세<br><span style="color:#c0392b">포함 여부</span></div></div>
</div>
{FT(6, True, '소득세법 제96조, 국세청 해석')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">특약</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
