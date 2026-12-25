import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 384
SLUG = 'expropriation-diligent-business-relief-extended-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '2026년 말로 끝날 예정이던 감면, 이렇게 연장됐습니다 — 땅 수용 양도세 감면·대토보상은 2028년 말 양도분까지, 성실사업자 의료비·교육비·월세 세액공제는 2029년 지출분까지'
DESC = '2026.12.22. 공포된 개정 조세특례제한법(2027.1.1. 시행)으로 공익사업 수용 등 양도세 감면(제77조, 15%·채권 20%·만기 특약 35~45%)과 대토보상 40% 감면·과세이연(제77조의2)의 기한이 2026.12.31.에서 2028.12.31. 이전 양도분으로, 성실사업자 등 의료비·교육비·월세 세액공제(제122조의3)는 2029.12.31.이 속하는 과세연도까지 연장되었습니다. 2026-12-25 현행 법령 기준.'
OGDESC = '조세특례제한법 제77조·제77조의2·제122조의3(2026.12.22. 개정, 2027.1.1. 시행), 부칙 제55조'
TAGS = ['세법개정2027', '수용감면', '대토보상', '성실사업자', '의료비세액공제', '부산세무사']
ALTS = ['2026년 말 일몰 감면 연장 (표지)', '2026년 말 일몰 감면 연장 (상담 질문)', '2026년 말 일몰 감면 연장 (수용 감면)', '2026년 말 일몰 감면 연장 (O·X 퀴즈)', '2026년 말 일몰 감면 연장 (감면액 예시)', '2026년 말 일몰 감면 연장 (성실사업자)', '2026년 말 일몰 감면 연장 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"감면이 올해 12월 31일까지라는데, 보상 협의를 서둘러야 하나요?" 요즘 이런 질문을 많이 받습니다. 2026년 12월 22일 공포된 개정 조세특례제한법(<b>2027.1.1. 시행</b>)으로, 올해 말 끝날 예정이던 감면 가운데 <b>땅 수용 감면·대토보상 특례</b>와 <b>성실사업자 의료비·교육비·월세 세액공제</b>가 연장되었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공익사업에 땅이 수용되거나 협의 양도할 때 받는 <b>양도세 감면(현금 15%·채권 20%·만기 특약 35~45%)</b>은 <b>2028.12.31. 이전 양도분</b>까지로 2년 연장됩니다.</li><li>보상금 대신 땅으로 받는 <b>대토보상 40% 감면·과세이연</b>도 <b>2028.12.31. 이전 양도분</b>까지 연장됩니다.</li><li>성실사업자·성실신고확인서 제출자의 <b>의료비·교육비·월세 세액공제</b>는 <b>2029년 지출분</b>까지 연장되고, 월세 공제 대상 한도는 2027년 지급분부터 <b>1,400만 원</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제77조·제77조의2·제122조의3, 2026.12.22. 개정·2027.1.1. 시행, 부칙 제55조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"도로 공사로 땅이 수용될 예정인데 감정평가가 아직이라 내년에야 보상금이 나올 것 같습니다. 감면이 올해까지라던데 손해를 보나요?"</div>

<h2>1. 무엇이 연장되나요?</h2>
<div class="tbl"><table>
<tr><th>제도</th><th>현행 기한</th><th>개정 후</th><th>근거</th></tr>
<tr><td>공익사업 수용 등 양도세 감면(사업인정고시일 2년 전 취득 토지등)</td><td>2026.12.31. 이전 양도</td><td><b>2028.12.31. 이전 양도</b></td><td>조특법 제77조①</td></tr>
<tr><td>대토보상 40% 감면 또는 과세이연</td><td>2026.12.31. 이전 양도</td><td><b>2028.12.31. 이전 양도</b></td><td>조특법 제77조의2①</td></tr>
<tr><td>성실사업자 등 의료비·교육비 세액공제(15%, 난임 30% 등)</td><td>2026년 과세연도 지출분</td><td><b>2029년 과세연도 지출분</b></td><td>조특법 제122조의3①</td></tr>
<tr><td>성실사업자 등 월세 세액공제(15%·17%)</td><td>2026년 과세연도 지급분, 한도 1,000만 원</td><td><b>2029년 과세연도</b>까지, 2027년 지급분부터 한도 <b>1,400만 원</b>, 청년 17%</td><td>조특법 제122조의3③, 부칙 제55조</td></tr>
</table></div>

<h2>2. 수용 감면액 예시 (가상 사례)</h2>
<p>수용되는 땅의 양도소득세 산출세액이 <b>1억 원</b>이라고 가정하면, 보상받는 방법에 따라 감면액이 이렇게 달라집니다(감면 종합한도 안이라고 가정).</p>
<div class="tbl"><table>
<tr><th>보상 방법</th><th>감면율</th><th>감면액</th></tr>
<tr><td>현금 보상</td><td>15%</td><td>1,500만 원</td></tr>
<tr><td>채권 보상</td><td>20%</td><td>2,000만 원</td></tr>
<tr><td>채권 3년 이상 만기 보유 특약(공공주택 특별법 등)</td><td>35%</td><td>3,500만 원</td></tr>
<tr><td>채권 5년 이상 만기 보유 특약</td><td>45%</td><td><b>4,500만 원</b></td></tr>
<tr><td>대토보상(땅으로 받는 부분)</td><td>40% 감면 또는 과세이연 선택</td><td>4,000만 원(감면 선택 시)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 만기 보유 특약을 어기면 감면받은 세액 중 15%(5년 만기는 25%) 상당액과 이자상당액을 추징합니다(조특법 제77조④·⑤). 수용 감면의 자세한 요건은 <a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>, 대토보상은 <a href="/column/128-land-compensation-tax-deferral.html">칼럼 128</a>을 보세요.</p>

<h2>3. 성실사업자 의료비·교육비·월세 공제</h2>
<ul>
<li>대상은 <b>성실사업자</b>(직전 3년 평균 대비 수입금액 요건, 2년 이상 계속 사업, 체납·조세범 처벌 사실 없음 등)와 <b>성실신고확인서를 제출한 사업자</b>입니다(조특법 제122조의3①).</li>
<li>의료비·교육비는 지출액의 <b>15%</b>(미숙아·선천성이상아 의료비 20%, 난임시술비 30%)를 사업소득 소득세에서 공제합니다.</li>
<li>월세는 종합소득금액 7,000만 원 이하이면 <b>15%</b>, 4,500만 원 이하이거나 청년이면 <b>17%</b>를 공제합니다(같은 조 ③). 청년 범위는 시행령으로 정할 예정입니다.</li>
<li>자세한 공제 요건은 <a href="/column/309-diligent-business-owner-medical-education-credit.html">칼럼 309</a>, 월세 세액공제 개정은 <a href="/column/337-monthly-rent-credit-limit-14m-2027.html">칼럼 337</a>을 보세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 수용 예정 토지는 <b>사업인정고시일</b>과 <b>취득일</b>(고시일 2년 전 취득인지)을 먼저 확인하세요.</li>
<li>☐ 보상금 수령이 2027년 이후로 밀려도 <b>2028년 12월 31일 이전 양도</b>라면 감면받을 수 있습니다.</li>
<li>☐ 채권·대토 보상을 고르실 때는 감면율과 <b>특약 위반·전매 시 추징</b>을 함께 비교하세요.</li>
<li>☐ 사장님은 병원비·학원비 영수증을 모아 두시고, <b>성실신고확인 대상</b>인지 확인하세요(<a href="/column/06-faithful-return-confirmation.html">칼럼 06</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업인정고시 공고문·보상 협의 안내문</td><td>고시일·보상 방법</td></tr>
<tr><td>토지 등기부·취득 계약서</td><td>취득일·취득가액</td></tr>
<tr><td>의료비·교육비 영수증, 임대차계약서</td><td>성실사업자 세액공제</td></tr>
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
<img class="ch" src="ch/wink-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2026년 말 끝날 감면들</div><div class="t">수용 감면·대토<br>2028년까지 연장</div><div class="series">세법 개정 series 32편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">땅 보상금이 내년에 나와요.<br>감면이 올해까지라던데<br><span class="mk">손해 보나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">2028년 말</span> 양도분까지<br>연장됐어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2028.12.31. 이전 양도분까지</div><div class="h1" style="margin-top:8px">연장된 양도세 감면</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">공익사업 수용·협의 양도<br><span style="color:#c0392b">15~45% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">대토보상<br><span style="color:#1b5fa8">40% 감면 or 과세이연</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">사업인정고시일<br><span style="color:#1f8a57">2년 전 취득 토지</span></div></div>
</div>
{FT(3, True, '조특법 제77조①·제77조의2①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">보상금을 2027년에<br>받으면 수용 감면을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">못 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 개정으로<br><b style="font-weight:900">2028년 12월 31일 이전 양도</b>까지 감면돼요.</div>
{FT(4, True, '조특법 제77조①, 2026.12.22. 개정')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도세 1억 원 기준 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">보상 방법별 감면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>현금 15%</small><b style="font-size:54px">1,500만</b></div><div class="op">vs</div><div class="bx"><small>채권 20%</small><b style="font-size:54px">2,000만</b></div></div>
<div class="total" style="top:610px"><small>채권 5년 만기 보유 특약 45%</small><b>4,500만 원</b><span>특약 위반 시 일부 추징</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">대토보상은<br><b style="color:#e0463c">40% 감면 or 과세이연</b></div>
{FT(5, True, '조특법 제77조①④·제77조의2①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">성실사업자 사장님</div><div class="h1" style="margin-top:8px">2029년까지 연장</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">의료비·교육비<br><span style="color:#1b5fa8">15% 세액공제</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">월세 15~17%<br><span style="color:#1f8a57">한도 1,400만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">성실신고확인서<br><span style="color:#c0392b">제출자도 대상</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">월세 한도는 2027년 지급분부터!</div>
{FT(6, True, '조특법 제122조의3①③')}</div>""",
CTA('기한 때문에 서두르기 전에,', '<span class="hl">연장 여부</span> 확인!', '2026.12.25'),
]
