import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 286
SLUG = 'year-end-corporate-closing-checklist'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '12월 결산 법인 대표님, 12월 31일 전에 이것만 점검하세요 — 가지급금 인정이자 4.6%, 업무용승용차 운행기록·800만 원 한도, 기업업무추진비 3만 원 증빙·한도, 임원 상여·퇴직금 규정'
DESC = '12월 결산 법인은 사업연도가 끝나기 전에 정리해야 법인세가 줄어드는 항목이 많습니다. 대표이사 가지급금은 당좌대출이자율 연 4.6%로 인정이자를 계산하고, 업무용승용차는 업무전용자동차보험·운행기록이 없으면 비용이 제한되며 감가상각비는 연 800만 원 한도, 기업업무추진비는 3만 원(경조금 20만 원) 초과 시 법인카드 등 적격증빙과 중소기업 기본한도 3,600만 원+수입금액 한도, 임원 상여·퇴직금은 정관·급여지급기준 범위에서만 비용입니다. 법인세법 제25조·제27조의2, 시행령 제41조·제43조·제44조·제50조의2·제89조, 시행규칙 제43조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제25조·제27조의2, 시행령 제41·43·44·50의2·89조'
TAGS = ['법인결산', '가지급금', '업무용승용차', '기업업무추진비', '임원퇴직금', '부산세무사']
ALTS = ['12월 결산 법인 점검 (표지)', '12월 결산 법인 점검 (상담 질문)', '12월 결산 법인 점검 (4가지)', '12월 결산 법인 점검 (O·X 퀴즈)', '12월 결산 법인 점검 (가지급금 계산)', '12월 결산 법인 점검 (기업업무추진비)', '12월 결산 법인 점검 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
12월 결산 법인은 <b>12월 31일</b>이 지나면 그해 숫자를 바꿀 수 있는 방법이 크게 줄어듭니다. 내년 3월 법인세 신고 때 "그때 정리할 걸" 하지 않도록, 연말 전에 꼭 보셔야 할 네 가지를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>대표님 <b>가지급금</b>은 연 <b>4.6%</b>(당좌대출이자율)로 이자를 계산해 회사 이익에 더하고, 받지 않은 이자는 대표님 상여 등으로 처리될 수 있습니다.</li><li><b>업무용승용차</b>는 업무전용자동차보험·운행기록이 있어야 비용이 인정되고, 감가상각비는 1대당 연 <b>800만 원</b>까지입니다.</li><li><b>기업업무추진비</b>는 3만 원(경조금 20만 원) 초과 시 법인카드 등 증빙이 필요하고 한도가 있으며, <b>임원 상여·퇴직금</b>은 정관·급여지급기준 범위에서만 비용입니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제25조·제27조의2, 시행령 제41조·제43조·제44조·제50조의2·제89조, 시행규칙 제43조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 법인 결산, 12월 안에 뭘 챙겨야 하나요?"</div>

<h2>1. 대표이사 가지급금 — 인정이자 4.6%</h2>
<p>대표님이 회사 돈을 가져가고 아직 갚지 않은 <b>가지급금</b>이 있으면, 회사는 이자를 받은 것으로 보고 이익에 더합니다. 이자율은 원칙적으로 가중평균차입이자율, 일정한 경우 <b>당좌대출이자율 연 4.6%</b>입니다(시행령 제89조③, 시행규칙 제43조②).</p>
<div class="tbl"><table>
<tr><th>사례(가상)</th><th>금액</th></tr>
<tr><td>가지급금 1년 내내 1억 원, 이자 약정 없음, 4.6% 적용</td><td>인정이자 <b>460만 원</b> 익금산입</td></tr>
</table></div>
<p>가지급금은 이자 문제뿐 아니라 업무무관 가지급금에 대한 지급이자 손금불산입(법 제28조①4호) 등으로도 이어집니다. 연말 전에 상환 계획이나 이자 약정을 점검해 보세요. 자세한 내용은 <a href="/column/10-provisional-payment-interest.html">칼럼 10</a>을 참고해 주세요.</p>

<h2>2. 업무용승용차 — 보험·운행기록·800만 원</h2>
<ul class="check">
<li>☐ <b>업무전용자동차보험</b>(임직원 등만 운전)에 가입하지 않으면 관련비용 전액이 비용으로 인정되지 않습니다(업무사용금액 0원).</li>
<li>☐ <b>운행기록</b>이 없으면 관련비용 1,500만 원까지만 업무사용으로 봅니다(1,500만 원 초과 시 1,500만 원 ÷ 관련비용 비율).</li>
<li>☐ 감가상각은 <b>정액법·5년</b>으로 의무 계산하고, 감가상각비(업무사용분)는 1대당 연 <b>800만 원</b>까지, 초과분은 다음 해로 넘어갑니다.</li>
<li>☐ 법인 전용 자동차등록번호판 부착 대상 차량인데 부착하지 않으면 업무사용금액은 0원입니다.</li>
</ul>
<p class="small">※ 부동산임대업이 주된 사업인 소규모 법인 등은 1,500만 원 → 500만 원, 800만 원 → 400만 원입니다(시행령 제50조의2⑮). 자세한 내용은 <a href="/column/82-corporate-business-car.html">칼럼 82</a>.</p>

<h2>3. 기업업무추진비(접대비) — 증빙과 한도</h2>
<p>한 번에 <b>3만 원</b>(경조금은 <b>20만 원</b>)을 넘는 기업업무추진비는 <b>법인 명의 신용카드</b>·현금영수증·세금계산서 등을 받아야 비용으로 인정됩니다(법 제25조②, 시행령 제41조). 그리고 1년 동안 쓸 수 있는 한도가 있습니다.</p>
<div class="tbl"><table>
<tr><th>한도</th><th>계산</th></tr>
<tr><td>기본한도</td><td>1,200만 원(<b>중소기업 3,600만 원</b>) × 사업연도 월수 ÷ 12</td></tr>
<tr><td>수입금액 한도</td><td>100억 원 이하 0.3% / 100억~500억 원 3천만 원 + 초과분 0.2% / 500억 원 초과 1억 1천만 원 + 초과분 0.03%</td></tr>
<tr><td>예시(중소기업, 매출 20억 원)</td><td>3,600만 원 + 600만 원 = <b>4,200만 원</b></td></tr>
</table></div>
<p class="small">※ 특수관계인과의 거래에서 생긴 수입금액분은 10%만 반영하고, 부동산임대업이 주된 사업인 법인 등은 한도의 50%입니다(법 제25조④⑤). python으로 계산·검산했습니다. 자세한 내용은 <a href="/column/34-entertainment-expense-limit.html">칼럼 34</a>.</p>

<h2>4. 임원 상여·퇴직금 — 규정이 먼저입니다</h2>
<ul class="check">
<li>☐ 임원 상여는 정관·주주총회·이사회에서 정한 <b>급여지급기준</b>을 넘으면 초과분이 비용으로 인정되지 않습니다(시행령 제43조②).</li>
<li>☐ 지배주주인 임원에게 같은 직위의 다른 임원보다 정당한 사유 없이 더 많이 준 보수도 초과분은 비용이 아닙니다(제43조③).</li>
<li>☐ 임원 퇴직금은 <b>정관(또는 정관이 위임한 퇴직급여지급규정)</b>에 정한 금액, 없으면 <b>퇴직 전 1년 총급여 × 1/10 × 근속연수</b>까지만 비용입니다(제44조④).</li>
</ul>
<p>규정은 지급하기 <b>전에</b> 갖춰 두어야 합니다. 임원 상여 기준은 <a href="/column/52-executive-bonus-pay-standard.html">칼럼 52</a>, 임원 퇴직금은 <a href="/column/27-executive-retirement-pay.html">칼럼 27</a>을 참고해 주세요.</p>

<h2>함께 확인하시면 좋은 것</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>참고</th></tr>
<tr><td>통합고용세액공제(상시근로자 증가)</td><td><a href="/column/112-integrated-employment-credit-2026.html">칼럼 112</a></td></tr>
<tr><td>통합투자세액공제(사업용 자산 투자)</td><td><a href="/column/194-integrated-investment-tax-credit-2026.html">칼럼 194</a></td></tr>
<tr><td>법인세 신고기한·분납</td><td><a href="/column/266-corporate-tax-return-deadline-installment.html">칼럼 266</a></td></tr>
<tr><td>적격증빙 수취</td><td><a href="/column/140-expense-evidence-penalty.html">칼럼 140</a></td></tr>
</table></div>
<p>결산 전에 가지급금 잔액, 차량 운행기록, 법인카드 사용 내역, 임원 보수 규정을 보내 주시면 법인세 신고 전에 미리 점검해 드리겠습니다.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">12월 결산 법인 대표님</div><div class="t">12월 31일 전<br>4가지 점검</div><div class="series">법인세 절세 series 15편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 대표님</div><div class="say">법인 결산,<br><span class="mk">12월 안에</span> 뭘<br>챙겨야 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">이 네 가지만<br><span class="hl">먼저 보세요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">점검 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">연말 전에 꼭</div><div class="h1" style="margin-top:8px">4가지 점검</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-red"><div class="who">가지급금 인정이자</div><div class="amt">4.6<small>%</small></div></div>
 <div class="tile t-blue"><div class="who">승용차 감가상각</div><div class="amt">800만<small>원</small></div></div>
 <div class="tile t-green"><div class="who">접대비 증빙 기준</div><div class="amt">3만<small>원</small></div></div>
 <div class="tile t-red"><div class="who">임원 상여·퇴직금</div><div class="amt" style="font-size:52px">규정 먼저</div></div>
</div>
{FT(3, True, '법인세법 제25조·제27조의2, 시행령 제43·44·89조')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">운행기록이 없어도<br>업무전용보험만 있으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">전액 비용?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 운행기록이 없으면<br>관련비용 <b style="font-weight:900">1,500만 원까지만</b> 인정돼요.</div>
{FT(4, True, '법인세법 시행령 제50조의2⑦')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">대표이사 가지급금 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">인정이자</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>가지급금(1년)</small><b style="color:#2fa36b">1억</b></div><div class="op">×</div><div class="bx"><small>당좌대출이자율</small><b style="color:#ff5c8a">4.6%</b></div></div>
<div class="total" style="top:610px"><small>회사 이익에 더하는 인정이자</small><b>460만 원</b><span>받지 않은 이자는 대표 상여 등 처분 가능</span></div>
<img class="ch" src="ch/smile-calc-sweat.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">연말 전 점검</b><br>· 상환 계획<br>· 이자 약정·지급</div>
{FT(5, True, '법인세법 시행령 제89조③, 시행규칙 제43조②')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">중소기업 기준</div><div class="h1" style="margin-top:8px">기업업무추진비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">3만 원 초과<br><span style="color:#1f8a57">법인카드 등 증빙 필수</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">기본한도 3,600만 원<br><span style="color:#1b5fa8">+ 매출 100억 이하 0.3%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">매출 20억 원이면<br><span style="color:#c0392b">한도 4,200만 원</span></div></div>
</div>
{FT(6, True, '법인세법 제25조②④, 시행령 제41조①')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '12월 31일 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">결산</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
