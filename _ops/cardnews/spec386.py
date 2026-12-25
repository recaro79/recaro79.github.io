import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 386
SLUG = 'deceased-loan-receivable-inheritance-valuation'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '아버지가 친척·지인에게 빌려주신 돈도 상속재산입니다 — 대여금 채권은 원금에 받을 이자까지 더해 평가, 돌려받을 수 없는 돈은 입증하면 뺍니다'
DESC = '상속세 및 증여세법 제2조제3호에 따라 피상속인이 다른 사람에게 빌려준 대여금 채권도 상속재산입니다. 시행령 제58조제2항·시행규칙 제18조의2제2항에 따라 회수기간 5년 이하 채권은 원본에 상속개시일까지의 미수이자를 더해 평가하고, 5년을 넘으면 연도별 회수액을 현재가치로 할인합니다. 상속개시일 현재 회수불가능한 것으로 인정되는 채권은 상속재산가액에 넣지 않습니다. 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조제3호, 시행령 제58조제2항, 시행규칙 제18조의2제2항'
TAGS = ['상속재산', '대여금채권', '상속세신고', '미수이자', '차용증', '부산세무사']
ALTS = ['피상속인 대여금 채권 상속재산 (표지)', '피상속인 대여금 채권 상속재산 (상담 질문)', '피상속인 대여금 채권 상속재산 (평가 방법)', '피상속인 대여금 채권 상속재산 (O·X 퀴즈)', '피상속인 대여금 채권 상속재산 (계산 예시)', '피상속인 대여금 채권 상속재산 (챙길 것)', '피상속인 대여금 채권 상속재산 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상속세 신고를 준비하다 보면 "아버지가 작은아버지께 몇 년 전에 1억 원을 빌려주셨다"는 이야기가 나오곤 합니다. 통장에는 없는 돈이라 놓치기 쉽지만, <b>돌아가신 분이 남에게 빌려준 돈(대여금 채권)</b>도 <b>상속재산</b>입니다. 원금뿐 아니라 <b>받기로 한 이자</b>까지 더해 평가하고, 반대로 <b>도저히 돌려받을 수 없는 돈</b>은 입증하면 상속재산에서 뺄 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속재산은 피상속인에게 귀속되는 <b>모든 재산과 권리</b>입니다. 남에게 빌려준 돈을 돌려받을 권리(<b>대여금 채권</b>)도 포함됩니다.</li><li>회수기간이 <b>5년 이하</b>인 채권은 <b>원금 + 상속개시일까지의 미수이자</b>로, 5년을 넘으면 해마다 받을 금액을 <b>현재가치로 할인</b>해 평가합니다.</li><li>상속개시일 현재 <b>회수불가능한 것으로 인정</b>되는 채권(일부 포함)은 상속재산가액에 넣지 않습니다. 객관적인 자료로 입증하셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조제3호, 시행령 제58조제2항, 시행규칙 제18조의2제2항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 3년 전 작은아버지 가게 자금으로 1억 원을 빌려주시고 이자는 연 3%로 하셨는데, 2년 치 이자를 아직 못 받으셨습니다. 이것도 상속세 신고에 넣어야 하나요?"</div>

<h2>1. 대여금 채권은 이렇게 평가합니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>평가 방법</th><th>근거</th></tr>
<tr><td>원금 회수기간 5년 이하(일반적인 경우)</td><td><b>원금 + 상속개시일까지의 미수이자</b></td><td>시행규칙 제18조의2②2호</td></tr>
<tr><td>원금 회수기간 5년 초과, 또는 회생·화의 등으로 채권 내용이 바뀐 경우</td><td>해마다 회수할 금액(원금+이자)을 적정할인율로 <b>현재가치로 할인</b>한 합계</td><td>시행규칙 제18조의2②1호</td></tr>
<tr><td>상속개시일 현재 회수불가능한 것으로 인정되는 채권</td><td>그 금액은 <b>상속재산가액에 넣지 않음</b>(전부 또는 일부)</td><td>시행령 제58조② 단서</td></tr>
</table></div>
<p class="small">※ 외상매출금·받을어음도 같은 방법으로 평가합니다(시행령 제58조②). 사업을 하시던 분이라면 거래처에서 받을 돈도 함께 확인하세요.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>사연처럼 원금 <b>1억 원</b>, 약정 이자 <b>연 3%</b>, 상속개시일까지 받지 못한 이자 <b>2년분</b>, 원금은 2년 뒤 갚기로 한 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>원금</td><td>1억 원</td></tr>
<tr><td>미수이자(1억 × 3% × 2년)</td><td>600만 원</td></tr>
<tr><td>상속재산 평가액</td><td><b>1억 600만 원</b></td></tr>
<tr><td>상속세 영향(과세표준이 20% 구간이라면)</td><td>1억 600만 × 20% = 약 <b>2,120만 원</b> 증가</td></tr>
<tr><td>상속세 영향(30% 구간이라면)</td><td>약 <b>3,180만 원</b> 증가</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 세액은 다른 상속재산·공제와 세율 구간에 따라 달라집니다. 상속세율은 과세표준 1억 원 이하 10%, 5억 원 이하 20%, 10억 원 이하 30%, 30억 원 이하 40%, 30억 원 초과 50%입니다.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>신고에서 빠뜨리면</b> 나중에 세무서 조사에서 상속재산 누락으로 보아 상속세와 <b>과소신고·납부지연 가산세</b>가 붙을 수 있습니다(<a href="/column/32-inheritance-tax-after-filing.html">칼럼 32</a>).</li>
<li>돌아가시기 전 통장에서 큰돈이 빠져나갔는데 <b>쓴 곳을 밝히지 못하면</b> 상속재산으로 추정될 수 있습니다. 빌려준 돈이었다면 <b>차용증·이체 내역</b>으로 대여금 채권임을 밝히고 채권으로 신고하는 것이 좋습니다(<a href="/column/189-pre-death-withdrawal-presumed-inheritance.html">칼럼 189</a>).</li>
<li>상속인들이 빌려 간 분에게 <b>돈을 받지 않기로(면제)</b> 하면, 빌려 간 분에게 <b>채무면제 이익 증여세</b> 문제가 생길 수 있습니다(<a href="/column/72-debt-forgiveness-gift.html">칼럼 72</a>).</li>
<li>회수불가능을 주장하실 때는 <b>상속개시일 현재</b> 채무자의 재산·소득 상태 등 <b>객관적 자료</b>가 필요합니다. 단순히 "못 받을 것 같다"는 말만으로는 인정받기 어렵습니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>차용증·금전소비대차계약서</b>(금액·이자율·상환일)를 찾아 두세요.</li>
<li>☐ 빌려준 날의 <b>이체 내역</b>과 이자를 받아 온 <b>입금 내역</b>을 정리하세요.</li>
<li>☐ 상속개시일까지 <b>받지 못한 이자</b>를 계산해 두세요.</li>
<li>☐ 못 받을 돈이라면 채무자 상황을 보여 주는 <b>객관적 자료</b>를 모으세요.</li>
<li>☐ 상속재산 전체 정리는 <a href="/column/280-inheritance-tax-calculation-7-steps.html">칼럼 280(상속세 계산 7단계)</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>차용증·계약서</td><td>원금·이자율·상환기간</td></tr>
<tr><td>피상속인 통장 거래내역(최근 10년)</td><td>대여·이자 수령 흐름</td></tr>
<tr><td>채무자의 상환 계획·재산 상황 자료</td><td>회수 가능성</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">통장엔 없지만 놓치기 쉬운</div><div class="t">빌려준 돈도<br>상속재산입니다</div><div class="series">상속세 절세 series 18편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">아버지가 작은아버지께<br>1억 원을 빌려주셨어요.<br><span class="mk">이것도 신고하나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">네, <span class="hl">원금 + 못 받은 이자</span><br>상속재산이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">평가 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">대여금 채권</div><div class="h1" style="margin-top:8px">평가 방법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">회수기간 5년 이하<br><span style="color:#1f8a57">원금 + 미수이자</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">5년 초과<br><span style="color:#1b5fa8">현재가치로 할인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">회수불가능 인정분<br><span style="color:#c0392b">상속재산에서 제외</span></div></div>
</div>
{FT(3, True, '상증법 시행령 제58조②, 시행규칙 제18조의2②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">빌려준 돈은<br>원금만 신고하면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 상속개시일까지<br><b style="font-weight:900">받지 못한 이자도 더합니다.</b></div>
{FT(4, True, '상증법 시행규칙 제18조의2②2호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">원금 1억, 연 3%, 이자 2년 미수 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">평가액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>원금</small><b style="font-size:54px">1억</b></div><div class="op">+</div><div class="bx"><small>미수이자</small><b style="font-size:54px">600만</b></div></div>
<div class="total" style="top:610px"><small>상속재산 평가액</small><b>1억 600만 원</b><span>20% 구간이면 세금 약 2,120만 원 증가</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">빠뜨리면<br><b style="color:#e0463c">가산세까지</b></div>
{FT(5, True, '상증법 제2조3호, 제26조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">신고 전에</div><div class="h1" style="margin-top:8px">챙기실 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">차용증·<br><span style="color:#1b5fa8">이체 내역</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">받지 못한<br><span style="color:#1f8a57">이자 계산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">못 받을 돈이면<br><span style="color:#c0392b">객관적 자료로 입증</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">돈을 면제해 주면 증여세 주의!</div>
{FT(6, True, '상증법 시행령 제58조② 단서')}</div>""",
CTA('빌려준 돈이 있었다면,', '<span class="hl">상속재산</span>에 넣으세요!', '2026.12.25'),
]
