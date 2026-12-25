import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 329
SLUG = 'dependent-income-limit-3m-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 부모님·배우자 기본공제 소득 기준이 연 100만 원에서 300만 원으로 넓어집니다 — 근로소득만 있으면 총급여 750만 원까지, 2026년 연말정산(2027년 2월)은 종전 기준 그대로'
DESC = '2026년 12월 22일 공포된 소득세법 개정(법률 제22151호)으로 배우자·부양가족 기본공제(1명당 연 150만 원)의 소득 요건이 해당 과세기간 소득금액 합계 100만 원 이하에서 300만 원 이하로, 근로소득만 있는 경우 총급여 500만 원 이하에서 750만 원 이하로 완화됩니다(제50조①2호·3호, 2027.1.1. 시행). 시행 전 과세기간(2026년 귀속)의 기본공제는 종전 규정을 따릅니다(부칙 제20조). 2026-12-25 현행·공포 법령 기준.'
OGDESC = '소득세법 제50조①2호·3호(2027.1.1. 시행), 법률 제22151호 부칙 제20조'
TAGS = ['기본공제', '부양가족공제', '2027세법개정', '연말정산', '소득요건300만원', '부산세무사']
ALTS = ['기본공제 소득요건 300만 원 (표지)', '기본공제 소득요건 300만 원 (상담 질문)', '기본공제 소득요건 300만 원 (달라지는 점)', '기본공제 소득요건 300만 원 (O·X 퀴즈)', '기본공제 소득요건 300만 원 (부모님 연금 예시)', '기본공제 소득요건 300만 원 (확인할 것)', '기본공제 소득요건 300만 원 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연금을 조금 받으시는 부모님, 아르바이트를 하는 대학생 자녀, 소득이 조금 있는 배우자 — 그동안은 <b>연 소득금액 100만 원</b>(근로소득만 있으면 <b>총급여 500만 원</b>)만 넘어도 기본공제를 받을 수 없었습니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2027년 소득분부터</b> 이 기준이 <b>300만 원</b>(총급여 <b>750만 원</b>)으로 넓어집니다. 다만 <b>내년 2월에 하는 2026년 연말정산은 종전 기준</b>이니 헷갈리지 않으셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>배우자·부양가족 기본공제(1명당 <b>연 150만 원</b>)의 소득 요건: 소득금액 합계 <b>100만 원 이하 → 300만 원 이하</b>, 근로소득만 있으면 총급여 <b>500만 원 이하 → 750만 원 이하</b>.</li><li><b>2027년 1월 1일 이후 과세기간</b>(2027년 소득 → 2028년 2월 연말정산·5월 종합소득세 신고)부터 적용합니다.</li><li><b>2026년 귀속</b>(2027년 2월 연말정산)은 <b>종전 100만 원·500만 원 기준</b> 그대로입니다. 나이 요건 등 다른 요건은 바뀌지 않았습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제50조①2호·3호, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제20조 / 2026-12-25 현행·공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니가 국민연금을 받으셔서 몇 년째 부양가족 공제를 못 받았습니다. 이번에 바뀐다는데 저도 받을 수 있을까요?"</div>

<h2>1. 무엇이 달라지나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 귀속까지</th><th>2027년 귀속부터</th></tr>
<tr><td>배우자 — 소득금액 합계</td><td>100만 원 이하</td><td><b>300만 원 이하</b></td></tr>
<tr><td>배우자 — 근로소득만 있는 경우</td><td>총급여 500만 원 이하</td><td><b>총급여 750만 원 이하</b></td></tr>
<tr><td>부양가족(부모·자녀·형제자매 등) — 소득금액 합계</td><td>100만 원 이하</td><td><b>300만 원 이하</b></td></tr>
<tr><td>부양가족 — 근로소득만 있는 경우</td><td>총급여 500만 원 이하</td><td><b>총급여 750만 원 이하</b></td></tr>
<tr><td>공제 금액·나이 요건</td><td colspan="2">1명당 연 150만 원, 직계존속 60세 이상·직계비속 20세 이하 등 — 변동 없음(장애인은 나이 제한 없음)</td></tr>
</table></div>
<p class="small">※ "소득금액"은 수입이 아니라 <b>필요경비·소득공제를 뺀 금액</b>입니다(예: 연금은 연금소득공제 후, 사업은 경비 후). 비과세·분리과세 소득은 넣지 않습니다. 맞벌이 부부의 부양가족 공제 배분은 <a href="/column/153-dual-income-dependent-deduction.html">칼럼 153</a>, 부모님 연금 과세는 <a href="/column/261-public-pension-income-tax.html">칼럼 261</a>을 참고하세요.</p>

<h2>2. 이런 분이 새로 공제받을 수 있습니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>가족</th><th>소득</th><th>소득금액</th><th>2026년</th><th>2027년</th></tr>
<tr><td>어머니(68세)</td><td>과세되는 총연금액 800만 원</td><td>800만 − 연금소득공제 510만 = <b>290만 원</b></td><td>✕</td><td><b>○</b></td></tr>
<tr><td>대학생 자녀(20세)</td><td>아르바이트 총급여 700만 원(근로소득만)</td><td>총급여 기준 적용</td><td>✕</td><td><b>○</b></td></tr>
<tr><td>아버지(72세)</td><td>과세되는 총연금액 900만 원</td><td>900만 − 530만 = 370만 원</td><td>✕</td><td>✕</td></tr>
</table></div>
<p class="small">※ 연금소득공제(소득세법 제47조의2): 700만 원 초과 1,400만 원 이하 구간은 490만 원 + 초과액의 20%. python으로 계산·검산했습니다. 기본공제 150만 원을 받으면 한계세율 15% 구간에서 소득세 22만 5천 원(지방소득세 포함 24만 7,500원), 24% 구간에서 지방소득세 포함 39만 6천 원이 줄어듭니다. 70세 이상이면 경로우대 추가공제 100만 원도 함께 확인하세요.</p>

<h2>3. 확인하실 것</h2>
<ul class="check">
<li>☐ <b>2027년 2월 연말정산(2026년 귀속)</b>은 종전 기준(100만 원·500만 원)입니다. 미리 넣으면 나중에 가산세가 붙을 수 있습니다.</li>
<li>☐ 2027년 중 가족의 연금·사업·아르바이트 소득이 <b>300만 원(총급여 750만 원)</b> 안인지 연말에 점검하세요.</li>
<li>☐ 한 가족을 형제자매가 <b>중복으로 공제</b>받으면 안 됩니다. 누가 받을지 미리 정하세요.</li>
<li>☐ 소득 기준을 넘는 가족은 기본공제는 안 되지만, 의료비 등 일부 공제는 소득 요건이 없으니 따로 확인하세요(<a href="/column/155-medical-expense-tax-credit.html">칼럼 155</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서·주민등록등본</td><td>부양가족 범위·생계 같이 하는지</td></tr>
<tr><td>가족의 연금 지급명세·원천징수영수증</td><td>소득금액·총급여</td></tr>
<tr><td>지난해 연말정산 공제 내역</td><td>중복 공제 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-lilac">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 소득분부터</div><div class="t">부양가족 공제<br>300만 원까지</div><div class="series">종합소득세 절세 series 39편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">유○○ 고객님</div><div class="say">어머니가 <span class="mk">국민연금</span>을<br>받으셔서 공제를<br>못 받았어요</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">받으실 수도</span> 있어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">달라지는 점 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">배우자·부양가족 소득 요건</div><div class="h1" style="margin-top:8px">이렇게 넓어져요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">소득금액 합계<br><span style="color:#1f8a57">100만 → 300만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">근로소득만 있으면<br><span style="color:#1b5fa8">총급여 500 → 750만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">적용 시기<br><span style="color:#c0392b">2027년 소득분부터</span></div></div>
</div>
{FT(3, True, '소득세법 제50조①2호·3호')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">내년 2월 연말정산부터<br>300만 원 기준이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 2월(2026년 귀속)은 <b style="font-weight:900">종전 100만 원</b>.<br>300만 원은 2028년 2월 연말정산부터예요.</div>
{FT(4, True, '법률 제22151호 부칙 제20조')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">어머니 총연금액 800만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득금액은</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>총연금액</small><b style="color:#ff5c8a;font-size:58px">800만</b></div><div class="op">−</div><div class="bx"><small>연금소득공제</small><b style="color:#2fa36b;font-size:58px">510만</b></div></div>
<div class="total" style="top:610px"><small>소득금액 290만 원</small><b>2027년 공제 ○</b><span>2026년(100만 원 기준)은 ✕</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">수입이 아니라</b><br>소득금액 기준이에요</div>
{FT(5, True, '소득세법 제47조의2·제50조')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">헷갈리지 마세요</div><div class="h1" style="margin-top:8px">확인할 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2027년 2월 연말정산<br><span style="color:#1f8a57">종전 100만 원 기준</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2027년 가족 소득<br><span style="color:#1b5fa8">300만 원 안인지 점검</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">형제자매끼리<br><span style="color:#c0392b">중복 공제 금지</span></div></div>
</div>
{FT(6, True, '소득세법 제50조')}</div>''',
CTA('부모님 공제가 궁금하다면', '<span class="hl">가족 소득</span>부터 확인!', '2026.12.25'),
]
