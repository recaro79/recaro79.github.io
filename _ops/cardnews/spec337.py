import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 337
SLUG = 'monthly-rent-credit-limit-14m-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 월세 세액공제 한도가 연 1,000만 원에서 1,400만 원으로 늘어납니다 — 총급여 8천만 원 이하 무주택 세대주, 15%(총급여 5,500만 원 이하·청년은 17%), 따로 사는 배우자와 합쳐 1,400만 원'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제95조의2로 2027년 1월 1일 이후 지급하는 월세액부터 세액공제 대상 한도가 연 1,000만 원에서 1,400만 원으로 늘고, 대통령령으로 정하는 청년 근로자가 2027~2029년에 지급하는 월세액은 총급여와 관계없이(8천만 원 이하 요건 안에서) 17%를 적용합니다. 세대주와 주소를 달리하는 배우자 추가 공제도 부부 합계 1,400만 원까지입니다. 2026년 지급분은 종전 1,000만 원. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제95조의2(2027.1.1. 시행), 법률 제22152호 부칙 제55조'
TAGS = ['연말정산', '월세세액공제', '청년', '무주택세대주', '2027세법개정', '부산세무사']
ALTS = ['월세 세액공제 2027 (표지)', '월세 세액공제 2027 (상담 질문)', '월세 세액공제 2027 (바뀌는 것)', '월세 세액공제 2027 (O·X 퀴즈)', '월세 세액공제 2027 (계산 예시)', '월세 세액공제 2027 (챙길 것)', '월세 세액공제 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집 없이 월세를 사는 직장인은 연말정산 때 낸 월세의 15~17%를 세금에서 돌려받습니다(<a href="/column/166-monthly-rent-tax-credit-2026.html">칼럼 166</a>). 그런데 공제 대상 월세가 <b>연 1,000만 원</b>까지라, 월세가 월 약 83만 원을 넘으면 넘는 부분은 혜택이 없었습니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년 1월 1일 이후 내는 월세</b>부터 한도가 <b>연 1,400만 원</b>으로 늘어나고, <b>청년 근로자</b>는 공제율 17%를 받을 수 있게 됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>한도</b>: 공제 대상 월세 <b>연 1,000만 원 → 1,400만 원</b>(2027년 1월 1일 이후 지급분, 2028년 초 연말정산부터).</li><li><b>공제율</b>: 총급여 8천만 원 이하 15%, 총급여 5,500만 원 이하는 17%, 여기에 <b>대통령령으로 정하는 청년 근로자</b>가 <b>2027~2029년</b>에 낸 월세도 <b>17%</b>.</li><li><b>부부</b>: 세대주와 주소를 달리하는 배우자 추가 공제(2026년 신설)도 <b>부부 합계 1,400만 원</b>까지.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제95조의2, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제55조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"월세가 110만 원인데, 1년에 1,000만 원까지만 공제된다고 해서 아쉬웠어요. 내년부터 바뀌나요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 지급분까지</th><th>2027년 지급분부터</th></tr>
<tr><td>공제 대상 한도</td><td>연 1,000만 원</td><td><b>연 1,400만 원</b></td></tr>
<tr><td>공제율 15%</td><td colspan="2">총급여 8천만 원 이하(종합소득금액 7천만 원 초과자 제외) — 같음</td></tr>
<tr><td>공제율 17%</td><td>총급여 5,500만 원 이하(종합소득금액 4,500만 원 초과자 제외)</td><td>같은 요건 + <b>청년 근로자의 2027~2029년 지급분</b></td></tr>
<tr><td>배우자 추가 공제</td><td>부부 합계 1,000만 원</td><td>부부 합계 <b>1,400만 원</b></td></tr>
</table></div>
<p class="small">※ 과세기간 종료일 현재 무주택 세대의 세대주(세대주가 주택자금 공제를 받지 않으면 세대원) 등 나머지 요건은 그대로입니다. "청년"의 나이 기준 등은 개정 시행령에서 정합니다. 2026년에 낸 월세(2027년 1~2월 연말정산)는 종전 한도 1,000만 원을 적용합니다(부칙 제55조).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>무주택 세대주가 <b>월세 110만 원</b>(연 1,320만 원)을 낸다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>총급여</th><th>공제율</th><th>2026년 지급분</th><th>2027년 지급분</th><th>늘어나는 공제</th></tr>
<tr><td>5,000만 원</td><td>17%</td><td>1,000만 × 17% = 170만 원</td><td>1,320만 × 17% = <b>224만 4천 원</b></td><td>54만 4천 원</td></tr>
<tr><td>7,000만 원</td><td>15%</td><td>1,000만 × 15% = 150만 원</td><td>1,320만 × 15% = <b>198만 원</b></td><td>48만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 세액공제는 결정세액(산출세액에서 다른 공제를 뺀 금액)을 넘을 수 없습니다. 총급여 7,000만 원인 분이 대통령령으로 정하는 청년에 해당하면 2027~2029년 지급분은 17%(224만 4천 원)를 적용합니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>임대차계약서</b> 주소와 <b>주민등록 주소</b>가 같아야 합니다. 전입신고를 꼭 해 두세요.</li>
<li>☐ 월세는 <b>계좌이체 내역</b>으로 증명하는 것이 가장 확실합니다.</li>
<li>☐ 회사 연말정산 때 놓쳤다면 5월 종합소득세 신고나 경정청구(5년 안)로 돌려받을 수 있습니다.</li>
<li>☐ 전세대출 원리금 공제 등 다른 주택자금 공제 개정은 <a href="/column/335-housing-loan-deduction-changes-2027.html">칼럼 335</a>를 참고하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대차계약서</td><td>주소·월세액·주택 규모</td></tr>
<tr><td>주민등록등본</td><td>세대주·전입일</td></tr>
<tr><td>월세 이체 내역</td><td>실제 지급액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 월세 세액공제</div><div class="t">한도 1,000만<br>→ 1,400만 원</div><div class="series">세법 개정 series 9편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 님</div><div class="say">월세 110만 원,<br>1,000만 원까지만<br><span class="mk">공제된다던데요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">1,400만 원</span>까지</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 지급분부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">공제 한도<br><span style="color:#1f8a57">연 1,400만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">청년 근로자<br><span style="color:#1b5fa8">17% (2027~2029)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">부부 합계<br><span style="color:#c0392b">1,400만 원</span></div></div>
</div>
{FT(3, True, '조특법 제95조의2')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 낸 월세도<br>다음 달 연말정산에서<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">1,400만 원 한도?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년 지급분은<br><b style="font-weight:900">종전 1,000만 원</b> 한도예요.</div>
{FT(4, True, '조특법 부칙 제55조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월세 110만 원·총급여 5천만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년분</small><b style="color:#ff5c8a;font-size:58px">170만</b></div><div class="op">→</div><div class="bx"><small>2027년분</small><b style="color:#2fa36b;font-size:54px">224.4만</b></div></div>
<div class="total" style="top:610px"><small>늘어나는 공제</small><b>54만 4천 원</b><span>연 1,320만 원 × 17%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">결정세액을<br><b style="color:#e0463c">넘을 수는 없어요</b></div>
{FT(5, True, '조특법 제95조의2①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">월세 사시면</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">전입신고<br><span style="color:#1f8a57">계약서 주소 = 주민등록</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">계좌이체<br><span style="color:#1b5fa8">지급 증빙</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">놓쳤다면<br><span style="color:#c0392b">5월 신고·경정청구</span></div></div>
</div>
{FT(6, True, '조특법 제95조의2')}</div>""",
CTA('월세 세액공제,', '<span class="hl">빠짐없이</span> 챙기세요!', '2026.12.25'),
]
