import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 497
SERIES = '39'
SLUG = 'policyholder-died-before-insured-event-insurance-contract-inheritance-value'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '보험료를 내시던 아버지가 돌아가셨는데 보험은 그대로라면 — 보험금이 아니라 ‘보험계약 권리’가 상속재산, 낸 보험료와 이자 상당액으로 평가하고 해지하면 해약환급금으로 신고할 수 있습니다'
DESC = '아버지가 계약자·보험료 납부자이고 피보험자는 어머니나 자녀인 보험에서, 보험사고가 나기 전에 아버지가 돌아가시면 보험금의 상속·증여 규정(상증법 제8조·제34조)은 적용되지 않고, 아버지가 낸 보험료 상당액이 상속재산이 됩니다. 국세청은 상속개시일까지 낸 보험료 합계와 이자수입상당액으로 평가하되, 상속 후 보험을 해지하고 받은 해약환급금으로 신고할 수도 있다고 봅니다(재산세과-418, 상속증여세과-339). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조·제8조·제34조, 국세청 재산세과-418·상속증여세과-339·사전-2019-법령해석재산-0378'
TAGS = ['상속세', '보험', '해약환급금', '상속재산평가', '보험계약자', '부산세무사']
ALTS = ['보험사고 전 계약자 사망 (표지)', '아버지 명의 보험 문의 (상담 질문)', '보험금 받을 때까지 세금 없다 O·X 퀴즈', '상황별 과세 (목록)', '핵심 정리 (숫자 타일)', '해약환급금 신고 예시 (계산 예시)', '상속세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버지께서 <b>어머니나 자녀를 피보험자로</b> 보험에 들고 보험료를 내 오시다가 돌아가시는 경우가 있습니다. 보험금이 나온 것도 아닌데, 이 보험도 상속세 신고에 넣어야 할까요? 국세청 해석을 바탕으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>보험사고(사망·만기 등)가 나기 <b>전에 계약자·보험료 납부자</b>가 돌아가시면, 보험금의 상속·증여 규정은 적용되지 않지만 <b>보험계약 권리</b>는 상속재산입니다.</li><li>가액은 <b>돌아가신 날까지 낸 보험료 합계 + 이자수입상당액</b>으로 평가합니다(재산세과-418).</li><li>상속 후 보험을 <b>해지</b>하고 받은 <b>해약환급금</b>으로 신고할 수도 있습니다(상속증여세과-339). 즉시연금은 <b>해지환급금 상당액</b>으로 평가합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조·제8조·제34조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 어머니를 피보험자로 종신보험에 드시고 보험료를 내 오셨는데, 아버지가 먼저 돌아가셨습니다. 보험금은 안 나왔는데 이것도 상속재산인가요?"</div>

<h2>1. 보험금이 나오느냐에 따라 달라집니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>과세</th><th>근거</th></tr>
<tr><td>아버지(계약자·납부자)가 <b>피보험자</b>로 돌아가셔서 보험금이 나옴</td><td>보험금이 <b>상속재산으로 보는 보험금</b></td><td>상증법 제8조</td></tr>
<tr><td>아버지가 낸 보험으로 <b>다른 가족</b>이 보험금을 받음(아버지 생존)</td><td>보험사고일에 <b>증여</b></td><td>상증법 제34조</td></tr>
<tr><td>보험사고 <b>전에</b> 아버지(계약자·납부자)가 돌아가심 — 피보험자 생존</td><td>보험금 규정은 적용 안 됨, <b>보험계약 권리</b>가 상속재산</td><td>상증법 제2조3호, 재산세과-418</td></tr>
</table></div>
<p class="small">※ 보험금의 상속·증여 기본은 <a href="/column/44-deemed-inheritance-insurance-retirement.html">칼럼 44</a>, <a href="/column/65-insurance-proceeds-gift.html">칼럼 65</a>를 참고하세요.</p>

<h2>2. 국세청은 이렇게 평가합니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>재산세과-418<br>(2012.11.22.)</td><td>계약자(보험료 납부자)와 피보험자가 다른 보험에서 <b>보험사고 전에 계약자가 사망</b>하면 제8조·제34조는 적용되지 않고, 피상속인이 낸 보험료 상당액이 상속재산. <b>상속개시일까지 낸 보험료 합계 + 이자수입상당액</b>으로 평가하되, 상속 후 해지하고 받은 <b>해약환급금</b>으로 신고하면 그 금액으로 평가할 수 있음</td></tr>
<tr><td>상속증여세과-339<br>(2013.7.9.)</td><td>위 해석과 같은 취지</td></tr>
<tr><td>사전-2019-법령해석재산-0378<br>(2021.1.19.)</td><td><b>즉시연금보험</b> 계약자가 사망하면 그 보험계약은 상속재산으로서 <b>상속개시 당시 해지환급금 상당액</b>으로 평가. 상속개시 후 받는 연금의 과세는 상속재산 분할 내용 등에 따라 판정</td></tr>
</table></div>

<h2>3. 해약환급금으로 신고하면 (가상 사례)</h2>
<p>아버지가 낸 보험료 합계 <b>6,000만 원</b>, 상속 후 해지해 받은 해약환급금 <b>4,500만 원</b>, 상속세 과세표준이 20% 구간이라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>보험 유지(원칙)</th><th>해지 후 신고</th></tr>
<tr><td>상속재산 가액</td><td>6,000만 원 + 이자수입상당액</td><td><b>4,500만 원</b></td></tr>
<tr><td>차이(이자 상당액 제외)</td><td colspan="2">1,500만 원 × 20% = 최소 <b>300만 원</b> 세금 차이</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 이자수입상당액·해약환급금은 보험회사 확인서로 정합니다. 보장이 꼭 필요한 보험이라면 해지로 잃는 보장과 세금 차이를 함께 비교하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>계약서 명의가 아니라 <b>실제로 보험료를 누가 냈는지</b>가 중요합니다. 아버지 통장에서 빠져나간 보험료라면 아버지 몫입니다.</li>
<li>보험을 유지하면서 계약자를 상속인으로 바꾸는 경우, 이후 보험금 과세는 <b>상속재산 분할 내용과 그 뒤 보험료 납부자</b>에 따라 달라질 수 있으니 변경 전에 상의하세요.</li>
<li>보험회사에서 <b>납입보험료 확인서·해약환급금 확인서</b>를 발급받아 두세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 보험증권(계약자·피보험자·수익자)</li>
<li>☐ 납입보험료 내역·출금 통장</li>
<li>☐ 사망일 기준 해약환급금 확인서</li>
<li>☐ 해지했다면 해지 환급 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보험계약 내용 확인서</td><td>보험사고 발생 여부</td></tr>
<tr><td>납입·환급 확인서</td><td>상속재산 가액</td></tr>
<tr><td>가족 보험 목록</td><td>누락 재산 점검</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#c4d9f2;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">보험금 나오기 전 계약자 사망</div><div class="t">보험계약 권리도<br>상속재산이에요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-pink">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a8325e">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 님</div><div class="say">아버지가 내시던<br>어머니 종신보험,<br><span class="mk">이것도 상속재산인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">아버지가 낸 보험료만큼<br><span class="hl">상속재산이에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5c1030">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">보험금이 안 나왔으면<br>상속세 신고에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">넣지 않아도</span> 된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 보험계약 권리가<br><b style="font-weight:900">상속재산</b>이에요</div>
{FT(3, True, '재산세과-418')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상황별로 달라요</div><div class="h1" style="margin-top:8px">아버지가 낸 보험</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">아버지 사망 보험금<br>상속재산으로 보는 보험금</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">가족이 보험금 수령<br>보험사고일에 증여</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">보험사고 전 사망<br><span style="color:#2456b3">보험계약 권리 상속</span></div></div>
</div>
{FT(4, True, '상증법 제8조·제34조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">보험계약 권리 평가</div><div class="h1" style="margin-top:8px">한눈에 정리</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">원칙</div><div class="amt" style="font-size:52px">낸 보험료</div></div>
 <div class="tile t-green"><div class="who">더하기</div><div class="amt" style="font-size:52px">이자 상당</div></div>
 <div class="tile t-orange"><div class="who">해지하면</div><div class="amt" style="font-size:52px">해약환급금</div></div>
 <div class="tile t-violet"><div class="who">즉시연금</div><div class="amt" style="font-size:52px">해지환급금</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">보험회사 확인서를 꼭 받아 두세요</div>
{FT(5, True, '재산세과-418 · 사전-2019-법령해석재산-0378')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">낸 보험료 6,000만 원 예시</div><div class="h1" style="font-size:62px;margin-top:6px">해지하고 신고하면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>유지(원칙)</small><b style="font-size:50px">6,000만+α</b></div><div class="op">→</div><div class="bx"><small>해약환급금</small><b style="font-size:50px">4,500만</b></div></div>
<div class="total" style="top:610px"><small>20% 구간 가정</small><b>최소 300만 원 차이</b><span>이자 상당액 제외한 가상 사례</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">필요한 보장은<br><b style="color:#e0463c">함께 비교하세요!</b></div>
{FT(6, True, '상속증여세과-339')}</div>""",
CTA('가족 보험을 정리하신다면,', '<span class="hl">보험료 낸 분</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
