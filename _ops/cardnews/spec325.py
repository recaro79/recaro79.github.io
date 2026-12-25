import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 325
SLUG = 'disabled-trust-gift-limit-10-billion-2027'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '2027년 1월 1일부터 장애인 신탁 증여세 한도가 5억 원에서 10억 원으로 늘어납니다 — 2026년 12월 22일 공포된 상속세 및 증여세법 개정, 이미 5억 원을 쓰셨다면 5억 원을 더 맡길 수 있습니다'
DESC = '2026년 12월 22일 공포된 상속세 및 증여세법 개정(법률 제22150호)으로 장애인이 증여받아 신탁한 재산(자익신탁)과 장애인을 수익자로 한 타익신탁 원본을 합쳐 증여세 과세가액에 넣지 않는 한도가 5억 원에서 10억 원으로 늘어납니다(제52조의2③). 2027년 1월 1일 이후 증여받거나 타익신탁을 설정하는 경우부터 적용하고, 그 전에 증여받은 재산가액과 설정된 타익신탁 원본가액을 합산해 한도를 계산합니다(부칙 제1조·제7조). 2026-12-25 현행·공포 법령 기준.'
OGDESC = '상속세 및 증여세법 제52조의2③(2027.1.1. 시행), 법률 제22150호 부칙 제7조'
TAGS = ['장애인신탁', '증여세', '2027세법개정', '장애인자녀', '과세가액불산입', '부산세무사']
ALTS = ['장애인 신탁 한도 10억 원 (표지)', '장애인 신탁 한도 10억 원 (상담 질문)', '장애인 신탁 한도 10억 원 (달라지는 점)', '장애인 신탁 한도 10억 원 (O·X 퀴즈)', '장애인 신탁 한도 10억 원 (세액 비교)', '장애인 신탁 한도 10억 원 (가입 전 확인)', '장애인 신탁 한도 10억 원 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
장애가 있는 자녀를 둔 부모님께 반가운 세법 개정 소식입니다. <b>2026년 12월 22일 공포된 상속세 및 증여세법</b>에 따라 <b>2027년 1월 1일</b>부터 <b>장애인 신탁</b>으로 증여세 없이 맡길 수 있는 한도가 <b>5억 원에서 10억 원</b>으로 늘어납니다. 이미 5억 원을 신탁해 두신 분도 <b>5억 원을 더</b> 맡길 수 있습니다. 제도의 기본 요건은 <a href="/column/88-disabled-person-trust-gift.html">칼럼 88</a>에 자세히 정리해 두었고, 이 글에서는 달라지는 점을 중심으로 말씀드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>장애인이 증여받아 맡긴 <b>자익신탁</b> 재산과 장애인을 수익자로 한 <b>타익신탁</b> 원본을 합친 평생 한도가 <b>5억 원 → 10억 원</b>으로 늘어납니다.</li><li><b>2027년 1월 1일 이후</b> 증여받거나 타익신탁을 설정하는 분부터 적용합니다. 올해(2026년) 12월 31일까지의 증여는 종전 한도 5억 원입니다.</li><li>한도는 <b>2027년 전에 받은 금액과 합산</b>해 계산합니다. 이미 5억 원을 쓰셨다면 남은 한도는 <b>5억 원</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제52조의2③, 법률 제22150호(2026. 12. 22. 공포) 부칙 제1조·제7조 / 2026-12-25 현행·공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"장애가 있는 아들 앞으로 몇 년 전에 신탁 5억 원을 해 두었습니다. 한도가 늘어난다는데, 저희도 더 넣을 수 있나요?"</div>

<h2>1. 무엇이 달라지나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 12월 31일까지</th><th>2027년 1월 1일부터</th></tr>
<tr><td>평생 한도(자익신탁 재산 + 타익신탁 원본)</td><td>5억 원</td><td><b>10억 원</b></td></tr>
<tr><td>적용 대상</td><td>—</td><td>2027.1.1. 이후 <b>증여받거나 타익신탁을 설정</b>하는 경우</td></tr>
<tr><td>한도 계산</td><td>장애인이 살아 있는 동안 합계</td><td>2027년 전에 받은 금액·설정한 원본도 <b>합산</b></td></tr>
<tr><td>신탁 요건·사후관리</td><td colspan="2">변동 없음 — 신탁업자에 신탁, 장애인이 이익 전부를 받는 수익자, 장애인 사망 때까지 신탁 유지, 해지·원본 인출 시 증여세(중증장애인 의료비 등 예외)</td></tr>
</table></div>
<p class="small">※ 근거: 상속세 및 증여세법 제52조의2③(개정), 법률 제22150호 부칙 제1조(2027. 1. 1. 시행), 제7조(적용례: "이 법 시행 이후 증여받거나 타익신탁을 설정하는 경우부터 적용한다. 이 경우 이 법 시행 전에 증여받은 재산가액과 설정된 타익신탁 원본의 가액을 합산하여 그 한도를 계산한다"). 신탁 요건·사후관리 조문(제52조의2①②④)은 이번 개정에서 바뀌지 않았습니다.</p>

<h2>2. 세금이 얼마나 달라질까요 (가상 사례)</h2>
<p>부모님이 성년인 장애인 자녀에게 현금 10억 원을 증여해 자익신탁하고, 10년 안에 다른 증여는 없었다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 증여(한도 5억)</th><th>2027년 증여(한도 10억)</th></tr>
<tr><td>증여재산가액</td><td>1,000,000,000원</td><td>1,000,000,000원</td></tr>
<tr><td>과세가액 불산입</td><td>−500,000,000원</td><td>−1,000,000,000원</td></tr>
<tr><td>증여재산공제(직계존속, 성년)</td><td>−50,000,000원</td><td>—</td></tr>
<tr><td>과세표준</td><td>450,000,000원</td><td>0원</td></tr>
<tr><td>산출세액</td><td>80,000,000원</td><td>0원</td></tr>
<tr><td>신고세액공제(3%)</td><td>−2,400,000원</td><td>—</td></tr>
<tr><td><b>납부할 증여세</b></td><td><b>77,600,000원</b></td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(제26조·제56조 세율, 제53조, 제69조②). 2027년 사례에서는 증여재산공제 5천만 원이 남으므로, 같은 10년 안에 다른 증여를 할 때 쓸 수 있습니다. 신탁 수수료·운용 수익률은 금융기관마다 다릅니다.</p>

<h2>3. 이런 분은 꼭 확인하세요</h2>
<ul class="check">
<li>☐ <b>올해 안에</b> 장애인 신탁 증여를 계획하셨다면: 12월 31일까지 증여하면 종전 한도 5억 원이 적용됩니다. 5억 원을 넘게 맡기실 예정이면 <b>증여일을 2027년 1월 1일 이후</b>로 잡는 것이 유리한지 따져 보세요.</li>
<li>☐ 이미 5억 원 한도를 다 쓰셨다면: 2027년부터 <b>추가 5억 원</b>을 맡길 수 있습니다. 기존 신탁계약서로 그동안의 합계액을 확인하세요.</li>
<li>☐ 증여세 신고기한(증여일이 속하는 달의 말일부터 <b>3개월</b>) 안에 신고서와 신탁계약서·장애인 증명서를 내야 불산입을 받을 수 있습니다.</li>
<li>☐ 신탁 해지·수익자 변경·원본 인출 시 증여세가 부과되는 사후관리는 그대로입니다(<a href="/column/88-disabled-person-trust-gift.html">칼럼 88</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>장애인 증명서 또는 장애인등록증 사본</td><td>대상 여부·중증 여부</td></tr>
<tr><td>기존 장애인 신탁 계약서</td><td>지금까지 사용한 한도</td></tr>
<tr><td>최근 10년간 증여 내역</td><td>증여재산공제·합산 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 1월 1일부터</div><div class="t">장애인 신탁<br>한도 10억 원</div><div class="series">세법 개정 series 1편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">부모님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">아들 앞으로 신탁<br><span class="mk">5억 원</span>을 이미 했는데<br>더 넣을 수 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">5억 원 더</span> 가능해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">달라지는 점 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026.12.22. 공포</div><div class="h1" style="margin-top:8px">달라지는 점</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">평생 한도<br><span style="color:#1f8a57">5억 → 10억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">적용<br><span style="color:#1b5fa8">2027.1.1. 이후 증여·설정</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">이전 신탁액<br><span style="color:#c0392b">합산해서 한도 계산</span></div></div>
</div>
{FT(3, True, '상증법 제52조의2③, 부칙 제7조')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">올해 12월에 증여해도<br>10억 원 한도가<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">2027년 1월 1일 이후</b> 증여·설정분부터<br>10억 원이에요. 올해는 5억 원.</div>
{FT(4, True, '법률 제22150호 부칙 제1조·제7조')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">성년 장애인 자녀에게 10억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 증여</small><b style="color:#ff5c8a;font-size:54px">7,760만</b></div><div class="op">→</div><div class="bx"><small>2027년 증여</small><b style="color:#2fa36b;font-size:60px">0원</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>7,760만 원</b><span>신탁 요건·사후관리는 그대로</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">증여일</b>이<br>세금을 바꿔요</div>
{FT(5, True, '상증법 제26조·제52조의2·제53조·제69조')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">가입 전에</div><div class="h1" style="margin-top:8px">꼭 확인하세요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">5억 넘게 맡길 계획<br><span style="color:#1f8a57">증여일 2027년 이후로</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">이미 5억 사용<br><span style="color:#1b5fa8">추가 5억 원 가능</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">신고·신청<br><span style="color:#c0392b">3개월 안에 꼭</span></div></div>
</div>
{FT(6, True, '상증법 제52조의2⑤, 제68조')}</div>''',
CTA('장애인 신탁 증여는', '<span class="hl">증여일</span>부터 상의하세요!', '2026.12.25'),
]
