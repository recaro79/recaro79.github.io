import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 335
SLUG = 'housing-loan-deduction-changes-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 연말정산 주택자금 공제가 이렇게 바뀝니다 — 주택담보대출 이자공제는 그 집에 실제로 살아야(기존 대출은 2029년까지 종전), 전세대출 원리금 공제는 따로 사는 배우자도 받을 수 있게(부부 합계 400만 원)'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제52조로 2027년 1월 1일 이후 지급하는 장기주택저당차입금 이자부터 차입한 사람이 과세기간 종료일 현재 그 주택에 실제 거주해야 소득공제를 받을 수 있고(취학·질병·근무상 형편 등 예외, 2026년 이전 차입분은 2029년 지급 이자까지 종전 규정), 주택임차자금 차입금 원리금 상환액 공제는 세대주와 주소를 달리하는 배우자도 요건을 갖추면 추가로 받을 수 있게 됩니다(부부 공제대상금액 합계 400만 원). 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제52조④⑤⑦(2027.1.1. 시행), 법률 제22151호 부칙 제8조·제9조'
TAGS = ['연말정산', '주택담보대출이자', '전세대출', '주택자금공제', '2027세법개정', '부산세무사']
ALTS = ['주택자금 공제 2027 개정 (표지)', '주택자금 공제 2027 개정 (상담 질문)', '주택자금 공제 2027 개정 (바뀌는 것)', '주택자금 공제 2027 개정 (O·X 퀴즈)', '주택자금 공제 2027 개정 (계산 예시)', '주택자금 공제 2027 개정 (챙길 것)', '주택자금 공제 2027 개정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
직장인 연말정산에서 금액이 큰 공제가 <b>주택담보대출 이자 공제</b>(<a href="/column/191-mortgage-interest-deduction-year-end.html">칼럼 191</a>)와 <b>전세대출 원리금 상환액 공제</b>(<a href="/column/254-jeonse-loan-repayment-deduction.html">칼럼 254</a>)입니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2027년 1월 1일부터</b> 두 공제가 한 가지씩 바뀝니다. 올해(2026년) 연말정산, 즉 <b>2027년 1~2월 연말정산은 지금 규정 그대로</b>이고, 바뀐 규정은 <b>2027년에 낸 이자·원리금(2028년 초 연말정산)</b>부터 적용됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>주택담보대출 이자 공제</b>: 2027년부터는 대출받은 사람이 <b>12월 31일 현재 그 집에 실제로 살아야</b> 공제(취학·질병 요양·근무상 형편 등은 예외). 지금은 세대주라면 거주 여부와 관계없이 공제됩니다.</li><li>다만 <b>2026년 12월 31일까지 저당권을 설정하고 빌린 대출</b>은 <b>2027~2029년에 낸 이자</b>까지 종전 규정대로 공제됩니다.</li><li><b>전세대출 원리금 공제</b>: 세대주가 공제받는 경우에도, <b>주소를 달리하는 등 요건</b>을 갖춘 배우자가 추가로 공제받을 수 있습니다. 부부 공제대상금액 <b>합계는 400만 원</b>까지입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제52조④⑤⑦, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제8조·제9조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"직장 때문에 대출받은 집은 세를 주고 다른 데서 살고 있어요. 이자 공제는 계속 받을 수 있나요?"</div>

<h2>1. 주택담보대출 이자 공제 — 실거주 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>지금(2026년 지급 이자까지)</th><th>2027년 지급 이자부터</th></tr>
<tr><td>세대주</td><td>실제 거주 여부와 관계없이 공제</td><td rowspan="2">대출받은 사람이 <b>과세기간 종료일(12.31.) 현재</b> 그 주택에 <b>실제 거주</b>해야 공제<br>(취학·질병 요양·근무상 형편 등 대통령령으로 정하는 사유는 예외)</td></tr>
<tr><td>세대주가 아닌 사람</td><td>실제 거주하는 경우만 공제</td></tr>
<tr><td>2026.12.31. 이전 저당권 설정·차입분</td><td colspan="2">2027.1.1.~2029.12.31. 과세기간에 지급한 이자는 <b>종전 규정</b>(부칙 제8조②)</td></tr>
</table></div>
<p class="small">※ 취득 당시 기준시가 6억 원 이하, 무주택 또는 1주택 세대의 세대주 등, 상환기간에 따른 한도(연 600만~2,000만 원) 등 나머지 요건은 그대로입니다. "실제 거주"의 판단 방법과 예외 사유는 개정 시행령에서 정합니다.</p>

<h2>2. 전세대출 원리금 공제 — 따로 사는 배우자도</h2>
<ul class="check">
<li>☐ 지금은 세대주(세대주가 공제받지 않으면 세대원) 한 사람만 받습니다.</li>
<li>☐ 2027년부터는 세대주가 공제를 받더라도, 그 <b>배우자</b>가 ① 원리금 공제 요건을 모두 갖추고 ② <b>세대주와 주소를 달리하는 등</b> 대통령령으로 정하는 요건을 갖추면 <b>추가로</b> 받을 수 있습니다(새 제52조⑦).</li>
<li>☐ 공제대상금액은 원리금 상환액의 <b>40%</b>이고, <b>부부 합계 400만 원</b>을 넘으면 배우자 쪽에서 넘는 만큼 줄입니다.</li>
<li>☐ 2027년 이후 원리금을 상환하는 분부터 적용합니다(부칙 제9조).</li>
</ul>

<h2>3. 계산 예시 (가상 사례 — 직장 때문에 따로 사는 부부)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2027년 원리금 상환액</th><th>공제대상금액(40%)</th><th>실제 공제</th></tr>
<tr><td>세대주(남편)</td><td>600만 원</td><td>240만 원</td><td>240만 원</td></tr>
<tr><td>배우자(아내)</td><td>500만 원</td><td>200만 원</td><td><b>160만 원</b> (합계 400만 원 한도)</td></tr>
<tr><td>합계</td><td>1,100만 원</td><td>440만 원</td><td>400만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 주택청약종합저축 소득공제(조특법 제87조②)를 함께 받으면 그 금액도 400만 원 한도에 포함됩니다. 아내의 세율이 15% 구간이라면 공제 160만 원으로 줄어드는 세금은 약 26만 4천 원(지방소득세 포함)입니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 대출받은 집에 살지 않는다면, <b>대출 시기</b>(2026년 이전인지)와 <b>살지 않는 사유</b>(근무·취학 등)를 확인해 두세요.</li>
<li>☐ 2026년 이전 대출도 <b>2030년에 낸 이자부터</b>는 새 규정(실거주)이 적용됩니다.</li>
<li>☐ 주말부부·근무지 별거 중이라면 배우자 전세대출 공제를 2027년 연말정산(2028년 초)에서 챙기세요. 세부 요건은 시행령이 나오면 이 글을 보완하겠습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>대출 약정서·이자상환증명서</td><td>차입일·상환기간·금리 방식</td></tr>
<tr><td>주민등록등본·초본</td><td>세대주·실제 거주·주소</td></tr>
<tr><td>임대차계약서·원리금 상환증명서</td><td>전세대출 공제 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffffff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 연말정산부터</div><div class="t">주택자금 공제<br>이렇게 바뀝니다</div><div class="series">세법 개정 series 7편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 님</div><div class="say">대출받은 집에<br>안 살고 있는데<br><span class="mk">이자 공제 돼요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">실거주</span>가 원칙</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">무엇이 바뀌나? →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1.부터</div><div class="h1" style="margin-top:8px">바뀌는 2가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">주담대 이자<br><span style="color:#1f8a57">12.31. 실거주 요건</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">기존 대출<br><span style="color:#1b5fa8">2029년까지 종전</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">전세대출 원리금<br><span style="color:#c0392b">배우자 추가 공제</span></div></div>
</div>
{FT(3, True, '소득세법 제52조⑤⑦')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">따로 사는 부부가 각자<br>전세대출 공제를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">400만 원씩 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 배우자도 받을 수 있지만<br><b style="font-weight:900">부부 합계 400만 원</b>까지예요.</div>
{FT(4, True, '소득세법 제52조⑦')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">주말부부 전세대출 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 금액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>남편</small><b style="color:#2fa36b;font-size:58px">240만</b></div><div class="op">+</div><div class="bx"><small>아내</small><b style="color:#ff5c8a;font-size:58px">160만</b></div></div>
<div class="total" style="top:610px"><small>부부 합계</small><b>400만 원</b><span>상환액 × 40%, 합계 한도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">아내 상환액 500만 원<br>→ <b style="color:#e0463c">한도로 160만 원</b></div>
{FT(5, True, '소득세법 제52조④⑦')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">미리</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">대출 시기 확인<br><span style="color:#1f8a57">2026년 이전인지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">안 사는 사유<br><span style="color:#1b5fa8">근무·취학 증빙</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">배우자 공제<br><span style="color:#c0392b">2028년 초 연말정산</span></div></div>
</div>
{FT(6, True, '소득세법 부칙 제8조·제9조')}</div>""",
CTA('연말정산 주택자금 공제,', '<span class="hl">미리</span> 점검하세요!', '2026.12.25'),
]
