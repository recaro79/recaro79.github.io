import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 298
SLUG = 'stepfamily-gift-inheritance-tax'
CAT = '증여세·상속세'
DATE = '2026-12-11'
TITLE = '재혼 가정에서 계부·계모가 재산을 주신다면 — 증여재산공제는 친부모와 같은 5천만 원(친부모와 합쳐 10년 한도), 입양하지 않은 계자녀는 상속인이 아니어서 유증 시 상속공제 한도가 줄고 사전증여는 5년 합산'
DESC = '상속세 및 증여세법 제53조는 직계존속에 "수증자의 직계존속과 혼인(사실혼 제외) 중인 배우자"를 포함하므로, 계부·계모에게 받는 증여도 성년 자녀 5천만 원(미성년 2천만 원) 공제를 받습니다. 다만 친부모에게 받은 공제와 합쳐 10년 한도입니다. 입양하지 않은 계자녀는 민법상 인척이라 상속인이 아니므로, 유증하면 상속공제 한도가 줄고 사망 전 5년 안 증여는 상속재산에 더해집니다. 2026-12-11 현행 법령 기준.'
OGDESC = '상증법 제13조·제24조·제47조·제53조, 민법 제769조·제772조·제1000조'
TAGS = ['재혼가정', '계부계모증여', '증여재산공제', '계자녀상속', '입양', '부산세무사']
ALTS = ['재혼 가정 증여·상속 (표지)', '재혼 가정 증여·상속 (상담 질문)', '재혼 가정 증여·상속 (공제)', '재혼 가정 증여·상속 (O·X 퀴즈)', '재혼 가정 증여·상속 (계산)', '재혼 가정 증여·상속 (상속)', '재혼 가정 증여·상속 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
재혼 가정이 늘면서 <b>"새아버지가 결혼 자금을 보태 주신다는데, 증여세 공제는 남이라서 1천만 원뿐인가요?"</b>라는 질문을 받습니다. 결론부터 말씀드리면, 어머니와 <b>혼인 중인 계부</b>에게 받는 증여는 친부모와 같은 <b>5천만 원</b> 공제가 적용됩니다. 다만 상속에서는 이야기가 달라집니다. 오늘은 재혼 가정의 증여·상속 세금을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>증여재산공제의 직계존속에는 <b>직계존속과 혼인 중인 배우자(계부·계모, 사실혼 제외)</b>가 포함되어 성년 자녀 <b>5천만 원</b>(미성년 2천만 원)을 공제합니다.</li><li>이 5천만 원은 <b>친부모에게 받은 공제와 합쳐 10년 한도</b>입니다.</li><li>입양하지 않은 계자녀는 민법상 <b>인척이라 상속인이 아닙니다.</b> 유증하면 상속공제 한도가 줄고, 사망 전 <b>5년 안</b> 증여는 상속재산에 더해집니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제13조·제24조·제47조·제53조, 민법 제769조·제772조·제1000조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니께 3년 전 3천만 원을 받았고, 이번에 새아버지께서 4천만 원을 주신다고 합니다. 증여세가 나오나요?"</div>

<h2>1. 증여재산공제 — 계부·계모도 직계존속으로 봅니다</h2>
<div class="tbl"><table>
<tr><th>누가 누구에게</th><th>공제 구분</th><th>공제액(10년)</th></tr>
<tr><td>계부·계모 → 계자녀(친부모와 <b>혼인 중</b>)</td><td>직계존속(제53조 2호 괄호)</td><td><b>5천만 원</b>(미성년 2천만 원)</td></tr>
<tr><td>계자녀 → 계부·계모(배우자의 자녀)</td><td>직계비속(제53조 3호 괄호)</td><td><b>5천만 원</b></td></tr>
<tr><td>사실혼 관계의 계부·계모 → 계자녀</td><td>직계존속에서 제외</td><td>그 밖의 친족 여부에 따라 판단</td></tr>
</table></div>
<p>증여재산공제는 <b>같은 호</b>(직계존속 그룹) 안에서 10년간 공제받은 금액을 합쳐 한도를 봅니다. 그래서 어머니에게 이미 공제를 받았다면, 계부에게 받을 때 남은 공제만 쓸 수 있습니다.</p>

<h2>2. 사례 계산</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>2023년 어머니에게 받은 증여</td><td>공제 3천만 원 사용 → 증여세 0원</td><td>30,000,000</td></tr>
<tr><td>2026년 계부에게 받는 증여</td><td></td><td>40,000,000</td></tr>
<tr><td>남은 증여재산공제</td><td>5천만 원 − 이미 쓴 3천만 원</td><td>△20,000,000</td></tr>
<tr><td>과세표준</td><td></td><td>20,000,000</td></tr>
<tr><td>산출세액</td><td>10%</td><td>2,000,000</td></tr>
<tr><td>신고세액공제</td><td>3%</td><td>△60,000</td></tr>
<tr><td><b>납부할 증여세</b></td><td></td><td><b>1,940,000</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 10년 합산 규정(제47조②)은 "동일인(증여자가 직계존속인 경우 그 직계존속의 배우자 포함)"으로부터 받은 증여를 합산합니다. 이 사례는 앞선 증여에 낸 세금이 없어 합산 여부와 관계없이 과세표준이 2천만 원으로 같습니다. 앞선 증여에 세금이 있었다면 합산 여부를 따로 검토해야 합니다.</p>

<h2>3. 상속은 다릅니다 — 계자녀는 상속인이 아닙니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>법률상 관계</td><td>계부·계모와 계자녀는 "배우자의 혈족"인 <b>인척</b>입니다. 상속 1순위는 피상속인의 직계비속이라 입양하지 않은 계자녀는 상속인이 아닙니다</td><td>민법 제769조·제1000조</td></tr>
<tr><td>입양한 경우</td><td>입양한 때부터 혼인 중의 출생자와 같은 친계·촌수 → 상속인</td><td>민법 제772조</td></tr>
<tr><td>유증한 경우</td><td>선순위 상속인이 아닌 사람에게 유증한 재산만큼 <b>상속공제 한도가 줄어듭니다</b></td><td>상증법 제24조 1호</td></tr>
<tr><td>사전증여</td><td>상속인이 아닌 사람에게 증여한 재산은 사망 전 <b>5년 안</b>의 것만 상속세 과세가액에 더함(상속인은 10년)</td><td>상증법 제13조①</td></tr>
</table></div>
<p>재혼 가정에서는 누가 상속인인지에 따라 공제 한도와 합산 기간이 달라집니다. 계자녀에게 재산을 남기고 싶으시다면 <b>입양, 생전 증여, 유언</b> 중 어떤 방법이 좋을지 미리 비교해 보시는 것이 좋습니다.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 계부·계모가 친부모와 <b>법률혼(혼인신고)</b> 상태인지 확인했다.</li>
<li>☐ 최근 10년 동안 <b>친부모·계부모</b>에게 받은 증여와 공제 사용액을 정리했다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</li>
<li>☐ 혼인·출산 증여재산공제 1억 원도 계부·계모 증여에 쓸 수 있는지 확인했다(<a href="/column/187-marriage-birth-gift-deduction-cases.html">칼럼 187</a>).</li>
<li>☐ 상속 계획이 있다면 <b>입양 여부</b>와 유증·사전증여의 세금 차이를 비교했다.</li>
</ul>
<p>가족 관계가 다양해진 만큼 세법 적용도 꼼꼼히 따져야 합니다. 재혼 가정의 증여·상속 계획은 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서·혼인관계증명서(상세)</td><td>법률혼·입양 여부</td></tr>
<tr><td>최근 10년 증여 내역·증여세 신고서</td><td>공제 사용액·합산 대상</td></tr>
<tr><td>증여·유증 대상 재산 자료</td><td>재산 평가</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">재혼 가정 증여·상속</div><div class="t">새아버지가 주신 돈,<br>공제는 얼마?</div><div class="series">증여세 절세 series 16편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 님</div><div class="say">새아버지께 받으면<br>남이라서 공제가<br><span class="mk">1천만 원</span>뿐인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">어머니와 혼인 중이면<br><span class="hl">5천만 원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 보기 →</div>
{FT(2, False)}</div>''',
# 3 공제
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">증여재산공제(10년)</div><div class="h1" style="margin-top:8px">계부·계모도 OK</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">계부·계모 → 계자녀<br><span style="color:#1f8a57">5천만 원(미성년 2천만)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">계자녀 → 계부·계모<br><span style="color:#1b5fa8">5천만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사실혼은 제외<br><span style="color:#c0392b">혼인신고가 기준</span></div></div>
</div>
{FT(3, True, '상증법 제53조 2호·3호')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">엄마 5천만,<br>새아빠 5천만<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">따로 공제된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 같은 직계존속 그룹이라<br><b style="font-weight:900">합쳐서 10년 5천만 원</b>이에요.</div>
{FT(4, True, '상증법 제53조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">엄마 3천만(2023) · 새아빠 4천만(2026) (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">이번 증여세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>남은 공제</small><b style="color:#2fa36b">2천만</b></div><div class="op">→</div><div class="bx"><small>과세표준</small><b style="color:#ff5c8a">2천만</b></div></div>
<div class="total" style="top:610px"><small>10% − 신고세액공제 3%</small><b>194만 원</b><span>기한 안 신고 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">5천만 원 한도</b>에서<br>어머니께 받을 때 쓴<br>3천만 원을 빼요</div>
{FT(5, True, '상증법 제53조·제55조·제56조·제69조')}</div>''',
# 6 상속
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">상속은 달라요</div><div class="h1" style="margin-top:8px">계자녀는?</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">입양 안 하면<br><span style="color:#c0392b">상속인 아님(인척)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">유증하면<br><span style="color:#1b5fa8">상속공제 한도 줄어듦</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">사전증여 합산<br><span style="color:#1f8a57">사망 전 5년</span></div></div>
</div>
{FT(6, True, '민법 제769조·제1000조, 상증법 제13조·제24조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '증여 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">가족관계</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
