import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 458
SLUG = 'corporate-owned-executive-life-insurance-tax-treatment'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '회사 돈으로 대표님 종신보험·정기보험에 가입하셨다면 — 계약자·수익자가 법인이면 만기환급금 상당액은 자산, 나머지는 기간에 따라 비용, 재직 중 대표님 명의로 바꾸면 근로소득, 퇴직 때 넘겨주면 퇴직소득(한도 초과분은 근로소득)'
DESC = '내국법인이 임원(대표이사 포함)을 피보험자로 하고 계약자와 수익자를 법인으로 하는 보장성보험에 가입한 경우, 납입보험료 중 만기환급금에 상당하는 보험료 상당액은 자산으로 계상하고 나머지는 보험기간의 경과에 따라 손금에 산입합니다(국세청 법인세과-233). 계약자·수익자를 임원으로 변경하면 기 불입 보험료 상당액은 근로소득으로 본 해석이 있고(소득세과-3449), 임원 퇴직 시 종신보험 계약자·수익자를 임원으로 변경해 얻는 이익은 퇴직소득이며 임원 퇴직소득 한도를 넘는 부분은 근로소득입니다(서면-2016-법령해석소득-3158). 2027-01-01 현행 법령 기준.'
OGDESC = '법인세법 제19조, 시행령 제43조, 소득세법 제20조·제22조, 국세청 법인세과-233, 소득세과-3449, 서면-2016-법령해석소득-3158'
TAGS = ['법인세', 'CEO보험', '종신보험', '임원퇴직금', '손금', '부산세무사']
ALTS = ['법인 대표 보험 세무 (표지)', '법인 대표 보험 (상담 질문)', '보험료 처리 기준 (목록)', '명의 변경 O·X 퀴즈', '상황별 처리 (숫자 타일)', '퇴직 시 보험 지급 예시', '법인 대표 보험 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
법인 대표님들이 "회사 비용으로 처리된다"는 안내를 받고 대표님을 피보험자로 하는 <b>종신보험·정기보험</b>(이른바 CEO 보험)에 가입하시는 경우가 많습니다. 보험료가 모두 비용이 되는지, 나중에 대표님이 보험을 가져가면 어떤 세금이 생기는지 국세청 해석으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>피보험자는 임원, <b>계약자·수익자는 법인</b>인 보험이라면 보험료 중 <b>만기환급금에 상당하는 부분은 자산</b>, <b>나머지는 보험기간 경과에 따라 비용(손금)</b>입니다(법인세과-233).</li><li>재직 중에 계약자·수익자를 <b>대표님 명의로 바꾸면</b> 회사가 낸 보험료 상당액이 대표님 <b>근로소득</b>이 된다는 해석이 있습니다(소득세과-3449).</li><li><b>퇴직할 때</b> 보험을 넘겨주면 <b>퇴직소득</b>이고, 임원 퇴직소득 <b>한도를 넘는 부분은 근로소득</b>입니다(서면-2016-법령해석소득-3158).</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제19조, 시행령 제43조, 소득세법 제20조·제22조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"보험설계사가 회사 명의로 제 종신보험을 들면 보험료가 전부 비용 처리되고, 나중에 퇴직금 대신 보험을 가져가면 된다고 하던데 맞나요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>법인세과-233<br>(2013.5.20.)</td><td>임원(대표이사 포함)을 피보험자로, 계약자·수익자를 법인으로 하는 보장성보험: 납입보험료 중 <b>만기환급금 상당액은 자산</b>, 기타 부분은 <b>보험기간 경과에 따라 손금</b></td></tr>
<tr><td>서면인터넷방문상담2팀-695<br>(2008.4.15.)</td><td>보장성·저축성 보험 모두 같은 기준으로 회신</td></tr>
<tr><td>소득세과-3449<br>(2008.9.29.)</td><td>법인이 계약자·수익자인 임원 종신보험을 대표이사 변경 등으로 계약자·수익자를 임원으로 바꾸면 법인이 낸 보험료 상당액은 <b>임원의 근로소득</b>, 수입시기는 <b>변경일</b>(서면1팀-309 인용)</td></tr>
<tr><td>서면-2016-법령해석소득-3158<br>(2016.11.15.)</td><td>임원 <b>퇴직 시</b> 종신보험 계약자·수익자를 임원으로 바꿔 얻는 이익은 <b>퇴직소득</b>(소득세법 제22조①2호). 보험 평가액을 포함한 퇴직소득이 임원 퇴직소득 한도(제22조③)를 넘으면 <b>초과분은 근로소득</b></td></tr>
</table></div>
<p class="small">※ 해석은 질의 당시 사실관계를 전제로 합니다. 보험 종류(만기환급금 유무), 수익자 지정, 회사 퇴직급여 규정에 따라 처리가 달라질 수 있습니다.</p>

<h2>2. 상황별로 정리하면</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>회사(법인세)</th><th>대표님(소득세)</th></tr>
<tr><td>계약자·수익자 = 법인</td><td>만기환급금 상당액은 자산, 나머지는 기간 경과분 손금</td><td>과세 없음</td></tr>
<tr><td>재직 중 계약자·수익자를 대표님으로 변경</td><td>보험료 상당액을 대표님 급여로 처리</td><td><b>근로소득</b>(변경일 귀속)</td></tr>
<tr><td>퇴직 시 보험을 퇴직금으로 넘김</td><td>퇴직급여로 처리(정관·법정 한도 검토)</td><td><b>퇴직소득</b>, 한도 초과분은 근로소득</td></tr>
</table></div>
<p>"보험료가 전부 비용"이라는 설명은 정확하지 않을 수 있습니다. 만기환급금 상당액은 자산이고, 보험이 결국 대표님께 넘어가면 그때 <b>대표님 소득세</b>가 생깁니다.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>임원 퇴직금은 <b>정관(또는 정관에서 위임한 퇴직급여 규정)</b>에 정한 금액, 규정이 없으면 법정 한도(퇴직 전 1년 총급여 × 10% × 근속연수)까지만 회사 비용으로 인정됩니다(법인세법 시행령 제44조④). 보험으로 줄 때도 이 한도를 함께 검토하세요(<a href="/column/439-executive-retirement-pay-articles-board-delegation.html">칼럼 439</a>).</li>
<li>보험을 넘길 때 <b>평가액</b>(해지환급금 등)을 얼마로 보느냐에 따라 퇴직소득 금액이 달라집니다. 넘기기 전에 보험사 자료로 확인하세요.</li>
<li>중도에 해지하면 받은 해지환급금과 자산으로 잡아 둔 금액의 차이가 그해 손익이 됩니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 보험증권(계약자·피보험자·수익자)</li>
<li>☐ 연도별 <b>납입보험료·해지환급금 내역</b></li>
<li>☐ 정관·<b>임원 퇴직급여 규정</b></li>
<li>☐ 회계 처리 내역(자산·비용 구분)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보험증권·약관</td><td>만기환급금 유무</td></tr>
<tr><td>해지환급금 예시표</td><td>자산 계상·평가액</td></tr>
<tr><td>퇴직급여 규정</td><td>보험 지급 근거·한도</td></tr>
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
<div class="cv-txt"><div class="kick">회사 명의 대표님 종신보험</div><div class="t">보험료가 전부<br>비용일까요?</div><div class="series">법인세 절세 series 33편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">노○○ 대표님</div><div class="say">회사 명의 종신보험,<br>보험료 전부 비용이고<br><span class="mk">퇴직 때 가져가도 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">일부는 자산,<br>넘길 땐 <span class="hl">소득세</span>가 있어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">처리 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">계약자·수익자 = 법인</div><div class="h1" style="margin-top:8px">보험료 처리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">만기환급금 상당액<br><span style="color:#1b5fa8">자산으로 계상</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">나머지 보험료<br><span style="color:#1f8a57">기간 경과분 비용</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">대표님께 넘기면<br><span style="color:#c0392b">대표님 소득세</span></div></div>
</div>
{FT(3, True, '국세청 법인세과-233')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">재직 중 보험 명의를<br>대표님으로 바꿔도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">세금은 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 회사가 낸 보험료 상당액이<br><b style="font-weight:900">근로소득</b>이 될 수 있어요</div>
{FT(4, True, '국세청 소득세과-3449')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">상황별 한눈에</div><div class="h1" style="margin-top:8px">대표님 소득은?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">법인 명의 유지</div><div class="amt" style="font-size:50px">과세 X</div></div>
 <div class="tile t-red"><div class="who">재직 중 명의 변경</div><div class="amt" style="font-size:50px">근로소득</div></div>
 <div class="tile t-blue"><div class="who">퇴직 시 넘김</div><div class="amt" style="font-size:50px">퇴직소득</div></div>
 <div class="tile t-red"><div class="who">한도 초과분</div><div class="amt" style="font-size:50px">근로소득</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">회사 비용 한도(정관·규정)도 함께 검토</div>
{FT(5, True, '서면-2016-법령해석소득-3158')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">퇴직 때 보험을 넘겨받으면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마가 소득?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>보험 평가액</small><b style="font-size:50px">+ 퇴직금</b></div><div class="op">≤</div><div class="bx"><small>임원 한도</small><b style="font-size:50px">퇴직소득</b></div></div>
<div class="total" style="top:610px"><small>한도를 넘는 부분</small><b>근로소득</b><span>보험 평가액도 퇴직소득에 포함</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">넘기기 전에<br><b style="color:#e0463c">평가액·규정 확인</b></div>
{FT(6, True, '소득세법 제22조①③')}</div>""",
CTA('대표님 보험에 가입하셨다면,', '<span class="hl">처리 방법</span>부터 점검하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
