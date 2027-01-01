import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 474
SERIES = '69'
SLUG = 'sale-day-move-in-parents-household-same-day-order'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '집 판 날 부모님 집으로 전입하셨다면 — 같은 날이면 "먼저 팔고 나중에 합가"로 봐서 1세대1주택 비과세, 하루라도 먼저 합가하면 달라질 수 있습니다'
DESC = '1주택자가 주택을 양도한 날 주택을 가진 부모님 세대로 전입해 양도일과 세대합가일이 같으면, 먼저 주택을 양도하고 세대를 합친 것으로 보아 1세대1주택 비과세를 적용합니다(국세청 사전-2026-법규재산-0239, 2026.3.25.). 일시적 2주택자가 같은 날 부모님 세대로 전입한 경우도 같고, 같은 날 주택을 취득하면서 종전주택을 양도하면 양도를 먼저 한 것으로 봅니다(사전-2024-법규재산-0827). 같은 날 다른 주택을 가진 세대원이 분가하면 분가를 먼저 한 것으로 봅니다(부동산납세과-651). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제88조6호·제89조①3호, 시행령 제154조①·제155조①④, 국세청 사전-2026-법규재산-0239·사전-2024-법규재산-0827·부동산납세과-651'
TAGS = ['양도소득세', '1세대1주택', '세대합가', '전입', '일시적2주택', '부산세무사']
ALTS = ['집 판 날 부모님 집 전입 (표지)', '잔금일 전입 문의 (상담 질문)', '같은 날 합가하면 2주택 O·X 퀴즈', '같은 날 순서 정리 (목록)', '핵심 숫자 (숫자 타일)', '하루 차이 세액 비교 (계산 예시)', '세대합가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집을 팔고 새 집 입주 전까지 잠시 <b>부모님 댁으로 들어가는</b> 분들이 많습니다. 그런데 부모님도 집이 있으니, 같은 세대가 되는 순간 "2주택이 되어 비과세가 안 되는 것 아닌가" 걱정하십니다. 국세청은 <b>같은 날</b> 일어난 일의 순서를 납세자에게 유리하게 정리해 두었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>집을 판 날(잔금일) 부모님 세대로 전입해 <b>양도일과 합가일이 같으면</b>, <b>먼저 팔고 나중에 합친 것</b>으로 보아 1세대1주택 비과세를 적용합니다(사전-2026-법규재산-0239).</li><li>일시적 2주택자도 같습니다. 또 <b>같은 날 새 집을 취득하고 종전 집을 팔면</b> 종전 집을 먼저 판 것으로 봅니다(사전-2024-법규재산-0827).</li><li>다만 <b>하루라도 먼저 전입</b>하면 양도일 현재 부모님 집과 합쳐 2주택이 됩니다. 이때는 60세 이상 부모님 동거봉양 특례(시행령 제155조④) 요건을 따로 따져야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조·제89조, 시행령 제154조·제155조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"다음 달 잔금을 받으면서 바로 그날 부모님 댁으로 전입신고를 하려 합니다. 부모님도 집이 있는데 제 집 비과세가 날아가지 않을까요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제88조6호</td><td>1세대: 거주자와 배우자가 같은 주소·거소에서 생계를 같이하는 가족과 구성하는 가족 단위</td></tr>
<tr><td>소득세법 시행령 제154조①</td><td>1세대가 <b>양도일 현재</b> 국내에 1주택을 보유하고 보유기간 2년 이상(취득 당시 조정대상지역이면 거주 2년 이상) 등 요건</td></tr>
<tr><td>소득세법 시행령 제155조①</td><td>일시적 2주택: 종전주택 취득 1년 후 신규주택 취득, 신규주택 취득일부터 3년(조정→조정 2년) 안에 종전주택 양도</td></tr>
<tr><td>소득세법 시행령 제155조④</td><td>1주택자가 1주택을 가진 <b>60세 이상 직계존속</b>(배우자의 직계존속 포함, 어느 한 분이 60세 미만인 경우 등 포함)을 동거봉양하려고 세대를 합쳐 2주택이 되면 <b>합친 날부터 10년 안</b>에 먼저 파는 주택은 1세대1주택으로 봄</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2026-법규재산-0239<br>(2026.3.25.)</td><td>1주택자가 양도일에 1주택을 보유한 부모님과 세대를 합가해 <b>양도일과 합가일이 같은 날</b>이면 <b>먼저 양도하고 합가한 것</b>으로 보아 시행령 제154조① 적용</td></tr>
<tr><td>사전-2024-법규재산-0827<br>(2024.11.20.)</td><td>같은 날 주택을 취득하면서 종전주택을 양도하면 <b>종전주택을 먼저 양도</b>한 것으로 봄. 일시적 2주택자가 신규주택 취득 후 3년 안에 종전주택을 양도한 날 부모님 세대로 전입한 경우도 먼저 양도 후 전입으로 봄</td></tr>
<tr><td>부동산납세과-651<br>(2014.8.29.)</td><td>2주택 세대가 1주택을 양도한 날, 다른 1주택을 가진 세대원이 분가하면 <b>먼저 분가하고 양도</b>한 것으로 봄(실제 별도세대 여부는 사실판단)</td></tr>
</table></div>

<h2>3. 하루 차이로 이렇게 달라질 수 있습니다 (가상 사례)</h2>
<p>10년 전 5억 원에 산 집(비조정대상지역, 10년 거주)을 10억 원에 파는 1주택자입니다. 부모님은 1주택을 가지고 계시고, 두 분 모두 <b>60세 미만</b>이라 동거봉양 특례가 안 되는 경우로 가정했습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>잔금일 = 전입일</th><th>잔금일 전날 전입</th></tr>
<tr><td>판정</td><td>먼저 양도 → 1세대1주택</td><td>양도일 현재 부모님 집과 2주택</td></tr>
<tr><td>양도차익 5억 원 과세</td><td><b>비과세</b>(12억 원 이하)</td><td>장기보유특별공제 표1 20% → 과세표준 3억 9,750만 원</td></tr>
<tr><td><b>세금(지방소득세 포함)</b></td><td><b>0원</b></td><td><b>약 1억 4,637만 원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 부모님 중 한 분이라도 60세 이상이면 동거봉양 합가 특례로 비과세될 수 있으니, 전입 날짜를 정하기 전에 꼭 상담하세요. 세율: 소득세법 제55조①·제104조①, 장기보유특별공제: 제95조②.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>양도일은 원칙적으로 <b>잔금을 받은 날</b>(잔금 전에 등기하면 등기접수일)입니다. 전입신고일을 잔금일과 맞추거나 그 뒤로 하세요.</li>
<li>부모님 댁에 <b>주소만 옮기고 실제로 따로 사는 경우</b> 등 세대 판정은 사실관계로 봅니다.</li>
<li>새 집 분양권·입주권이 있거나 조정대상지역 주택이라면 요건이 달라지니 미리 확인하세요.</li>
<li>동거봉양 합가 특례는 <a href="/column/04-temporary-two-house.html">칼럼 04</a>(일시적 2주택)와 함께 보세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 매매계약서(잔금일), 잔금 영수 내역</li>
<li>☐ 전입신고 예정일(잔금일과 같은 날 또는 이후)</li>
<li>☐ 부모님 주택 보유 현황과 나이(60세 이상 여부)</li>
<li>☐ 세대원 주민등록등본</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서</td><td>양도일(잔금일)</td></tr>
<tr><td>주민등록등본·초본</td><td>세대 구성, 전입일</td></tr>
<tr><td>부모님 등기사항증명서</td><td>주택 수, 동거봉양 특례</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집 판 날 부모님 집으로</div><div class="t">같은 날 전입이면<br>비과세 OK</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">백○○ 고객님</div><div class="say">잔금일에 바로<br>부모님 댁 전입하려고요.<br><span class="mk">2주택 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">같은 날이면<br><span class="hl">먼저 판 걸로</span> 봐요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">잔금일에 부모님 세대로<br>전입하면 <span style="background:linear-gradient(transparent 60%,#fff 60%)">2주택</span>이라<br>과세된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 같은 날이면<br><b style="font-weight:900">양도 먼저 → 비과세</b></div>
{FT(3, True, '사전-2026-법규재산-0239')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">같은 날 일어났다면</div><div class="h1" style="margin-top:8px">순서는 이렇게</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">양도 + 부모님 합가<br><span style="color:#1f8a57">양도 먼저</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">새 집 취득 + 종전 집 양도<br><span style="color:#1b5fa8">양도 먼저</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">양도 + 세대원 분가<br><span style="color:#b36b12">분가 먼저</span></div></div>
</div>
{FT(4, True, '사전-2024-법규재산-0827, 부동산납세과-651')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">하루 먼저 합가했다면</div><div class="h1" style="margin-top:8px">이것부터 확인</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">부모님 나이</div><div class="amt" style="font-size:50px">60세 이상</div></div>
 <div class="tile t-green"><div class="who">합가 후 양도</div><div class="amt" style="font-size:50px">10년 안</div></div>
 <div class="tile t-orange"><div class="who">양도일</div><div class="amt" style="font-size:50px">잔금일</div></div>
 <div class="tile t-violet"><div class="who">전입일</div><div class="amt" style="font-size:50px">같은 날↑</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">동거봉양 합가 특례(시행령 제155조④)</div>
{FT(5, True, '소득세법 시행령 제155조④')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">양도차익 5억 (가상·부모님 60세 미만)</div><div class="h1" style="font-size:62px;margin-top:6px">하루 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>같은 날 전입</small><b style="font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>전날 전입</small><b style="font-size:50px">1.46억</b></div></div>
<div class="total" style="top:610px"><small>하루 먼저 합가하면</small><b>약 1억 4,637만 원</b><span>지방소득세 포함 · 표1 20% · 일반세율 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">전입신고는<br><b style="color:#e0463c">잔금일 당일 이후로!</b></div>
{FT(6, True, '소득세법 제55조①·제95조②·제104조①')}</div>""",
CTA('집을 팔고 부모님 댁으로 가신다면,', '<span class="hl">전입 날짜</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
