import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']


NUM = 412
SLUG = 'inheritance-deduction-limit-prior-gift-renunciation'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '상속공제는 "한도"까지만 받습니다 — 10년 안에 미리 증여한 재산이 많거나, 자녀가 상속을 포기해 손주가 받거나, 상속인 아닌 분께 유언으로 남기면 일괄공제·배우자공제가 줄어들 수 있습니다'
DESC = '상속세 및 증여세법 제24조에 따라 기초공제·일괄공제·배우자상속공제·금융재산상속공제·동거주택상속공제 등 상속공제는 상속세 과세가액에서 ① 선순위 상속인이 아닌 사람에게 유증 등을 한 재산, ② 선순위 상속인의 상속 포기로 다음 순위 상속인이 받은 재산, ③ 과세가액에 더한 사전증여재산(증여재산공제 차감 후, 과세가액 5억 원 초과 시에만)을 뺀 금액까지만 받을 수 있습니다. 2026-12-25 현행 법령(2027.1.1. 시행본도 같은 내용) 기준.'
OGDESC = '상속세 및 증여세법 제24조·제13조·제27조·제28조'
TAGS = ['상속공제한도', '사전증여', '상속포기', '유증', '상속세', '부산세무사']
ALTS = ['상속공제 한도 (표지)', '상속공제 한도 (상담 질문)', '상속공제 한도에서 빼는 세 가지', '상속공제 한도 (O·X 퀴즈)', '상속공제 한도 (사전증여 계산 예시)', '상속공제 한도 (상속포기 계산 예시)', '상속공제 한도 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상속세를 계산할 때 많은 분들이 "일괄공제 5억 원, 배우자가 계시면 최소 5억 원 더"까지는 알고 계십니다. 그런데 이 공제들은 <b>무조건 다 받는 금액이 아니라 '한도' 안에서만</b> 받습니다. 돌아가시기 전 10년 안에 자녀에게 <b>미리 증여한 재산이 많거나</b>, 자녀들이 <b>상속을 포기해 손주가</b> 재산을 받거나, 상속인이 아닌 분께 <b>유언으로 재산을 남기시면</b> 공제가 생각보다 적게 나올 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속공제(기초·일괄·배우자·금융재산·동거주택·가업·영농·재해손실 공제)는 <b>상속세 과세가액에서 아래 세 가지를 뺀 금액</b>까지만 받습니다.</li><li>① 선순위 상속인이 아닌 사람에게 <b>유증 등</b>을 한 재산 ② 선순위 상속인의 <b>상속 포기</b>로 다음 순위 상속인이 받은 재산 ③ 과세가액에 더한 <b>사전증여재산</b>(증여재산공제를 뺀 금액, 과세가액 <b>5억 원 초과</b>일 때만)</li><li>미리 증여를 많이 하실수록, 자녀를 건너뛰어 손주에게 넘길수록 <b>상속공제가 줄어들 수 있으니</b> 증여 계획 단계에서 함께 계산해 보셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제24조 / 2026-12-25 현행 법령 기준 — 2026.12.22. 공포된 2027.1.1. 시행본도 같은 내용입니다)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니 생전에 아들에게 8억 원을 미리 증여했고, 남은 재산은 아파트 4억 원뿐입니다. 상속세는 일괄공제 5억 원을 받으면 거의 안 나오는 것 아닌가요?"</div>

<h2>1. 상속공제 한도란?</h2>
<p>상속세는 <b>상속세 과세가액</b>(상속재산 − 채무·장례비 등 + 10년 안 상속인에게 준 증여재산 + 5년 안 상속인이 아닌 사람에게 준 증여재산, 상증법 제13조)에서 상속공제를 빼고 계산합니다. 그런데 상속공제는 아래 금액을 <b>넘을 수 없습니다</b>(상증법 제24조).</p>
<div class="tbl"><table>
<tr><th>상속공제 한도</th><td>상속세 과세가액 − (①+②+③)</td></tr>
<tr><th>① 유증 등</th><td><b>선순위 상속인이 아닌 사람</b>(예: 자녀가 있는데 손주·며느리·사위·지인 등)에게 유증·사인증여 등으로 준 재산</td></tr>
<tr><th>② 상속 포기</th><td>선순위 상속인이 <b>상속을 포기</b>해서 <b>다음 순위 상속인</b>이 받은 재산</td></tr>
<tr><th>③ 사전증여</th><td>과세가액에 더한 증여재산가액 − 그때 받은 <b>증여재산공제</b>(혼인·출산 증여재산공제, 재해손실공제 포함)<br><span class="small">※ 상속세 과세가액이 <b>5억 원을 넘는 경우에만</b> 뺍니다.</span></td></tr>
</table></div>
<p>이 한도는 일괄공제(5억 원)뿐 아니라 <b>배우자상속공제, 금융재산상속공제, 동거주택상속공제, 가업·영농상속공제</b>에도 모두 적용됩니다. 상속공제의 기본은 <a href="/column/05-inheritance-basic-deductions.html">칼럼 5</a>, 사전증여 합산은 <a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>를 함께 보세요.</p>

<h2>2. 사례 ① — 미리 증여한 재산이 많은 경우 (가상 사례)</h2>
<p>배우자 없이 돌아가신 어머니의 남은 재산은 <b>아파트 4억 원</b>(채무·금융재산 없음), 돌아가시기 7년 전 아들에게 현금 <b>8억 원</b>을 증여했고(그때 증여재산공제 5,000만 원) 상속인은 자녀 2명이라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>상속세 과세가액</td><td>4억 + 8억 = <b>12억 원</b></td></tr>
<tr><td>한도에서 빼는 금액(③)</td><td>8억 − 5,000만 = 7억 5,000만 원</td></tr>
<tr><td>상속공제 한도</td><td>12억 − 7억 5,000만 = <b>4억 5,000만 원</b></td></tr>
<tr><td>받을 수 있는 공제</td><td>일괄공제 5억 원 → <b>4억 5,000만 원만</b> 공제</td></tr>
<tr><td>과세표준 / 산출세액</td><td>7억 5,000만 원 / <b>1억 6,500만 원</b></td></tr>
<tr><td>(한도가 없다고 가정하면)</td><td>과세표준 7억 원 / 1억 5,000만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 한도 때문에 산출세액이 <b>1,500만 원</b> 늘어났습니다. 아들이 8억 원을 증여받을 때 낸 증여세(산출세액)는 상속세에서 일정 한도 안에서 빼 드립니다(증여세액공제, 상증법 제28조). 신고세액공제 등은 반영하지 않았습니다.</p>

<h2>3. 사례 ② — 자녀가 상속을 포기해 손주가 받는 경우 (가상 사례)</h2>
<p>"자녀들이 상속을 포기하면 손주에게 한 번에 넘어가니 세금이 한 번만 나오지 않을까?" 하고 생각하시는 분들이 계십니다. 배우자 없이 돌아가신 아버지의 재산이 <b>6억 원</b>이고, 자녀 2명이 모두 상속을 포기해 <b>손주 2명이 다음 순위 상속인</b>으로 재산을 받았다고 가정해 보겠습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>자녀 2명이 상속</th><th>자녀 포기 → 손주 2명이 상속</th></tr>
<tr><td>상속세 과세가액</td><td>6억 원</td><td>6억 원</td></tr>
<tr><td>상속공제 한도</td><td>6억 원</td><td>6억 − 6억(②) = <b>0원</b></td></tr>
<tr><td>상속공제</td><td>일괄공제 5억 원</td><td><b>0원</b></td></tr>
<tr><td>과세표준</td><td>1억 원</td><td>6억 원</td></tr>
<tr><td>산출세액</td><td>1,000만 원</td><td>1억 2,000만 원</td></tr>
<tr><td>세대생략 할증(30%)</td><td>—</td><td>3,600만 원</td></tr>
<tr><td><b>합계</b></td><td><b>1,000만 원</b></td><td><b>1억 5,600만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(금융재산공제·신고세액공제 등 미반영). 피상속인의 자녀가 아닌 직계비속(손주)이 상속받으면 대습상속이 아닌 한 산출세액의 <b>30%</b>(미성년자가 20억 원 초과를 받으면 40%)가 더해집니다(상증법 제27조). 상속 포기는 대습상속 사유가 아니므로 할증 대상입니다. 누가 다음 순위 상속인이 되는지는 배우자 유무 등 가족관계에 따라 달라지니 꼭 미리 확인해 보세요.</p>

<h2>4. 사례 ③ — 상속인이 아닌 분께 유언으로 남기는 경우</h2>
<p>자녀가 있는데 <b>손주·며느리·사위</b>나 다른 분께 유언(유증)이나 사인증여로 재산을 남기시면, 그 재산은 ①로 상속공제 한도에서 빠집니다. 예를 들어 과세가액 10억 원 중 4억 원을 손주에게 유증하셨다면 상속공제는 <b>6억 원까지만</b> 받을 수 있습니다. 손주가 받는 부분에는 세대생략 할증도 붙을 수 있습니다(상증법 제27조).</p>

<h2>5. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 상속세 과세가액이 <b>5억 원 이하</b>라면 사전증여(③)로 한도가 줄지는 않습니다.</li>
<li>☐ 미리 증여하신 재산(10년 안 상속인, 5년 안 상속인 아닌 분)이 <b>남은 재산보다 많은지</b> 확인해 보세요. 많을수록 공제가 줄어듭니다.</li>
<li>☐ 자녀를 건너뛰어 손주에게 넘기려는 <b>상속 포기·유증</b>은 공제 감소와 할증을 함께 계산해 보세요.</li>
<li>☐ 배우자상속공제도 이 한도 안에서만 받습니다. 배우자상속공제는 <a href="/column/378-spouse-share-first-second-inheritance.html">칼럼 378</a>을 참고하세요.</li>
<li>☐ 사전증여는 상속세 전체를 함께 계산한 뒤 결정하시는 것이 안전합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>10년간 증여세 신고서·증여 내역</td><td>합산 증여재산·증여재산공제</td></tr>
<tr><td>가족관계증명서</td><td>선순위·다음 순위 상속인</td></tr>
<tr><td>유언장·상속포기 신고 서류</td><td>유증·포기 여부</td></tr>
<tr><td>부동산·예금 등 재산 목록</td><td>상속재산 가액</td></tr>
</table></div>
""" + _CTA
BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">일괄공제 5억, 다 받으실까요?</div><div class="t">상속공제에도<br>한도가 있어요</div><div class="series">상속세 절세 series 21편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 님</div><div class="say">미리 8억을 증여했고<br>남은 건 아파트 4억뿐이에요.<br><span class="mk">일괄공제 5억이면 끝 아닌가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공제가 <span class="hl">4.5억</span>으로<br>줄어들어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">한도 계산 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">과세가액에서 이것을 빼요</div><div class="h1" style="margin-top:8px">공제 한도 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">선순위 상속인 아닌 분께<br><span style="color:#1b5fa8">유증한 재산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">상속 포기로<br><span style="color:#c0392b">다음 순위가 받은 재산</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">더한 사전증여재산<br><span style="color:#1f8a57">(과세가액 5억 초과 시)</span></div></div>
</div>
{FT(3, True, '상증법 제24조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">자녀가 포기하고<br>손주가 받아도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제는 그대로?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 포기로 받은 재산만큼<br><b style="font-weight:900">공제 한도가 줄어요</b>.</div>
{FT(4, True, '상증법 제24조제2호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">아파트 4억 + 7년 전 증여 8억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">받는 상속공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>생각한 공제</small><b style="font-size:54px">5억</b></div><div class="op">→</div><div class="bx"><small>한도 적용</small><b style="color:#e0463c;font-size:54px">4.5억</b></div></div>
<div class="total" style="top:610px"><small>12억 − (8억 − 0.5억)</small><b>한도 4억 5천만</b><span>산출세액 1,500만 원↑</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">낸 증여세는<br><b style="color:#2fa36b">한도 안에서 공제</b></div>
{FT(5, True, '상증법 제13조·제24조·제28조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">재산 6억, 자녀 포기 → 손주 (가상)</div><div class="h1" style="margin-top:8px">세금 비교</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">자녀 2명이 상속<br><span style="color:#1f8a57">공제 5억 → 1,000만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">손주 2명이 상속<br><span style="color:#c0392b">공제 0원 → 1.2억</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">세대생략 할증 30%<br><span style="color:#1b5fa8">합계 1억 5,600만 원</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">포기·유증 전에 꼭 계산해 보세요!</div>
{FT(6, True, '상증법 제24조·제27조')}</div>""",
CTA('미리 증여하셨거나 상속 포기를 고민 중이라면,', '<span class="hl">공제 한도</span> 확인!', '2026.12.25'),
]
