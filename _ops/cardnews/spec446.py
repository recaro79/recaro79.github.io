import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 446
SLUG = 'house-and-land-different-owners-one-house-exemption'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '집(건물)은 부모님, 땅은 자녀 명의라면 — 1세대 1주택 주택 수는 건물 주인 기준, 따로 사는 자녀가 땅만 팔면 비과세가 안 되고, 집은 두고 땅만 팔아도 비과세가 안 됩니다'
DESC = '주택과 그 부수토지의 소유자가 다른 경우 1세대 1주택 비과세 판정 시 주택의 소유자는 건물소유자를 기준으로 판단합니다(국세청 부동산거래관리과-395). 양도일 현재 주택 소유자와 부수토지 소유자가 별도세대이면 그 부수토지에는 1세대 1주택 비과세가 적용되지 않습니다(서면인터넷방문상담4팀-2385). 같은 세대원이 건물과 토지를 나눠 가진 경우 보유·거주기간은 같은 세대원으로서 함께 보유·거주한 기간만 통산합니다(부동산거래관리과-764). 주택은 두고 부수토지만 양도하면 비과세를 적용할 수 없습니다(서면-2016-부동산-5151). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제89조①3호, 시행령 제154조, 국세청 부동산거래관리과-395·764, 서면4팀-2385, 서면-2016-부동산-5151'
TAGS = ['양도소득세', '1세대1주택', '부수토지', '건물토지소유자다름', '비과세', '부산세무사']
ALTS = ['건물·땅 소유자 다른 주택 비과세 (표지)', '건물·땅 소유자 다름 (상담 질문)', '국세청 판단 기준 (목록)', '땅만 양도 O·X 퀴즈', '경우별 비과세 여부 (숫자 타일)', '별도세대 자녀 땅 양도 (예시)', '건물·땅 소유자 다름 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
오래된 단독주택을 보면 <b>건물은 아버지, 땅은 아들</b>처럼 건물과 땅(부수토지)의 주인이 다른 경우가 꽤 있습니다. 예전에 땅만 먼저 물려주셨거나, 자녀 땅 위에 부모님이 집을 지으신 경우입니다. 이런 집을 팔 때 "1세대 1주택 비과세가 되느냐", "땅 주인인 자녀도 집을 가진 것이냐"는 질문을 자주 받습니다. 국세청 해석으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주택 수를 셀 때 그 집의 주인은 <b>건물 소유자</b>입니다. 땅만 가진 사람은 그 집을 가진 것으로 보지 않습니다(부동산거래관리과-395).</li><li>건물 주인과 땅 주인이 <b>따로 사는 별도세대</b>라면, 땅 주인이 판 땅에는 <b>1세대 1주택 비과세가 적용되지 않습니다</b>(서면인터넷방문상담4팀-2385).</li><li><b>같은 세대</b>가 나눠 가졌다면 비과세를 따질 수 있지만, 보유·거주기간은 <b>같은 세대원으로 함께한 기간만</b> 합칩니다. 집은 두고 <b>땅만 팔면</b> 비과세가 안 됩니다(부동산거래관리과-764, 서면-2016-부동산-5151).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제89조①3호, 시행령 제154조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"30년 전에 아버지가 제 명의 땅 위에 집을 지으셨고, 건물은 아버지 명의입니다. 저는 결혼해서 따로 살면서 아파트도 한 채 있어요. 이번에 부모님 집을 팔기로 했는데, 제 땅값에도 비과세가 되나요? 제 아파트는 2주택이 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<p>소득세법 제89조①3호는 1세대 1주택과 <b>이에 딸린 토지</b>(건물이 정착된 면적에 지역별 배율을 곱한 면적 이내, "주택부수토지")의 양도소득을 비과세합니다. 양도 당시 실지거래가액 합계 <b>12억 원을 넘는 고가주택</b>은 넘는 부분에 과세됩니다. 부수토지의 면적 한도는 <a href="/column/123-house-attached-land-exemption-range.html">칼럼 123</a>을 참고하세요.</p>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>부동산거래관리과-395<br>(2012.7.25.)</td><td>주택과 그 부수토지의 소유자가 다른 경우에는 <b>건물소유자를 기준으로</b> 해당 주택의 소유자를 판단</td></tr>
<tr><td>서면인터넷방문상담4팀-2385<br>(2005.11.30.)</td><td>양도일 현재 주택 소유자와 주택부속토지 소유자가 <b>별도세대원</b>이면, 별도세대원이 소유한 주택부속토지에는 <b>1세대 1주택 비과세 적용 불가</b></td></tr>
<tr><td>부동산거래관리과-764<br>(2010.6.3.)</td><td>양도일 현재 <b>같은 세대원</b>이 주택과 부수토지를 각각 소유한 경우, 부수토지의 보유기간·거주기간은 <b>같은 세대원으로서 함께 보유·거주한 기간만</b> 통산</td></tr>
<tr><td>서면-2016-부동산-5151<br>(2016.10.17.)</td><td>2년 이상 보유한 1주택과 부수토지 중 <b>부수토지만 양도</b>하면 1세대 1주택 비과세 적용 불가</td></tr>
</table></div>

<h2>3. 경우별로 정리하면</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>결과</th></tr>
<tr><td>건물은 부모님, 땅은 <b>따로 사는 자녀</b> — 집과 땅을 함께 팖</td><td>부모님 건물분은 부모님 세대 기준으로 비과세 판단, <b>자녀 땅분은 비과세 안 됨</b>(양도세 과세)</td></tr>
<tr><td>위 경우 자녀가 <b>자기 아파트</b>를 팖</td><td>부모님 집은 건물 주인(부모님) 것이므로 자녀의 주택 수에 들어가지 않음</td></tr>
<tr><td>건물은 아버지, 땅은 <b>함께 사는</b> 어머니</td><td>1세대 1주택 비과세 판단 가능, 보유·거주기간은 같은 세대로 함께한 기간만 합산</td></tr>
<tr><td>집은 그대로 두고 <b>땅만</b> 팖</td><td>비과세 안 됨</td></tr>
</table></div>
<p class="small">※ 위 표는 해석의 취지를 정리한 것으로, 실제 비과세 여부는 보유·거주기간, 다른 주택 보유, 고가주택 여부 등을 함께 따져야 합니다. 따로 사는 자녀의 땅은 주택부수토지로서 비과세되지 않으므로 토지로 과세되며, 비사업용 토지 해당 여부도 따로 확인이 필요합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>같은 세대인지는 주민등록보다 <b>실제로 생계를 같이하는지</b>로 판단합니다. 자녀가 결혼해 분가했는지 먼저 확인하세요.</li>
<li>집을 팔기 전에 땅을 건물 주인에게 넘기는 방법을 생각하신다면, 증여라면 증여세가, 매매라면 양도세가 먼저 생기고 그 뒤 보유기간 계산도 달라질 수 있습니다. <b>미리 상담</b>하시고 결정하세요.</li>
<li>자녀 명의 땅 위 부모님 집은 나중에 <b>상속</b>이 일어날 때도 건물·토지를 따로 평가합니다. 상속 계획과 함께 보시는 것이 좋습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 건물·토지 <b>등기부등본</b>(각각의 소유자·취득일)</li>
<li>☐ 소유자들의 <b>주민등록표</b>(같은 세대 여부, 분가 시점)</li>
<li>☐ 건축물대장(건물 바닥면적)·토지대장(면적)</li>
<li>☐ 세대원 각자의 다른 주택 보유 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본</td><td>건물·토지 소유자와 취득일</td></tr>
<tr><td>주민등록표</td><td>같은 세대로 함께한 기간</td></tr>
<tr><td>매매계약서(예정)</td><td>건물·토지 가액 구분</td></tr>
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
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">집은 부모님, 땅은 자녀 명의</div><div class="t">주택 주인은<br>건물 주인 기준</div><div class="series">양도세 절세 series 60편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">배○○ 고객님</div><div class="say">제 땅 위에 아버지 집이 있어요.<br>저는 분가해서 따로 살아요.<br><span class="mk">제 땅값도 비과세?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">따로 사시면<br><span class="hl">땅분은 과세</span>돼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">건물·땅 주인이 다를 때</div><div class="h1" style="margin-top:8px">국세청 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">주택 주인은<br><span style="color:#1b5fa8">건물 소유자 기준</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">별도세대 땅 주인<br><span style="color:#c0392b">땅분 비과세 안 됨</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">같은 세대면<br><span style="color:#1f8a57">함께한 기간만 합산</span></div></div>
</div>
{FT(3, True, '국세청 부동산거래관리과-395·764, 서면4팀-2385')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">2년 넘게 가진 1주택,<br>집은 두고 마당 땅만<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">팔아도 비과세?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 부수토지만 팔면<br><b style="font-weight:900">1세대 1주택 비과세가 안 돼요</b></div>
{FT(4, True, '국세청 서면-2016-부동산-5151')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">경우별 한눈에</div><div class="h1" style="margin-top:8px">비과세 될까요?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">같은 세대가 나눠 소유</div><div class="amt" style="font-size:54px">판단 O</div></div>
 <div class="tile t-red"><div class="who">별도세대 땅 주인</div><div class="amt" style="font-size:54px">X</div></div>
 <div class="tile t-red"><div class="who">땅만 따로 양도</div><div class="amt" style="font-size:54px">X</div></div>
 <div class="tile t-blue"><div class="who">땅 주인 주택 수</div><div class="amt" style="font-size:54px">미포함</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">보유·거주기간, 고가주택 여부는 따로 확인</div>
{FT(5, True, '소득세법 제89조①3호, 시행령 제154조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부모님 집을 함께 팔 때 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">누구 몫이 비과세?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>건물 · 부모님</small><b style="font-size:50px">비과세 판단</b></div><div class="op">+</div><div class="bx"><small>땅 · 분가한 자녀</small><b style="font-size:50px">과세</b></div></div>
<div class="total" style="top:610px"><small>따로 사는 자녀의 땅</small><b>비과세 안 됨</b><span>토지로 과세, 비사업용 토지 여부도 확인</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">팔기 전에<br><b style="color:#e0463c">세대·명의부터 점검</b></div>
{FT(6, True, '국세청 서면인터넷방문상담4팀-2385')}</div>""",
CTA('집과 땅 주인이 다르시다면,', '<span class="hl">팔기 전에</span> 꼭 상담하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
