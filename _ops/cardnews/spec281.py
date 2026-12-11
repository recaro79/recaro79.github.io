import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 281
SLUG = 'gift-tax-calculation-steps'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '증여세는 이렇게 계산합니다, 한눈에 — 10년 안 부모님께 받은 돈은 합산, 성인 자녀 공제 5천만 원은 10년에 한 번, 세율 10~50%, 손주는 30% 할증, 신고하면 3% 공제'
DESC = '증여세는 ① 증여재산가액 ② 비과세·과세가액 불산입·인수 채무 차감 ③ 10년 안 같은 사람(직계존속은 그 배우자 포함)에게 받은 증여 합산 ④ 증여재산공제(배우자 6억 원, 성인 자녀 5천만 원, 미성년 2천만 원, 기타친족 1천만 원, 10년 합계) ⑤ 세율 10~50% ⑥ 손자녀 등 세대생략 할증 30%(미성년·20억 원 초과 40%) ⑦ 기납부세액·신고세액공제 3% 순서로 계산합니다. 상속세 및 증여세법 제47조·제53조·제55조·제56조·제57조·제58조·제69조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제47·53·56·57·69조'
TAGS = ['증여세계산', '증여재산공제', '10년합산', '세대생략할증', '신고세액공제', '부산세무사']
ALTS = ['증여세 계산 한눈에 (표지)', '증여세 계산 한눈에 (상담 질문)', '증여세 계산 한눈에 (순서)', '증여세 계산 한눈에 (O·X 퀴즈)', '증여세 계산 한눈에 (계산)', '증여세 계산 한눈에 (공제·세율)', '증여세 계산 한눈에 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
자녀에게 집값을 보태 주시거나 목돈을 주실 때 <b>"증여세가 얼마나 나오는지 미리 알고 싶다"</b>는 분들이 많습니다. 증여세는 몇 가지 순서만 알면 대략 계산해 볼 수 있습니다. 특히 <b>10년 합산</b>과 <b>공제 한도</b>를 놓치면 예상보다 세금이 커질 수 있습니다. 오늘은 증여세 계산 순서를 한눈에 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>증여세는 <b>증여재산 − 채무 + 10년 합산 − 증여재산공제 → 세율 → 할증 → 세액공제</b> 순서로 계산합니다.</li><li>성인 자녀가 부모님께 받는 공제는 <b>10년 동안 합쳐 5천만 원</b>(미성년 2천만 원)이고, 아버지·어머니께 받은 것은 <b>한 사람에게 받은 것처럼 합산</b>합니다.</li><li>손주에게 주면 <b>30% 할증</b>이 붙고, 증여한 달 말일부터 3개월 안에 신고하면 <b>3%를 공제</b>받습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제47조·제53조·제55조·제56조·제57조·제58조·제69조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아들에게 3억 원을 주려는데, 5년 전 어머니가 3천만 원을 준 적이 있어요. 증여세가 얼마인가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>정○○ 님(가칭)은 성인 아드님에게 현금 <b>3억 원</b>을 증여하려고 합니다. 5년 전 어머니(정○○ 님 배우자)가 아드님에게 <b>3천만 원</b>을 증여했고, 그때 증여재산공제를 받아 세금은 없었습니다. 비교를 위해 할아버지가 성인 손자에게 3억 원을 주는 경우도 함께 계산해 보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 증여세 계산 순서</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>근거</th></tr>
<tr><td>① 증여재산가액</td><td>시가(매매·감정·유사매매사례가액 등)로 평가(<a href="/column/41-gift-property-valuation.html">칼럼 41</a>)</td><td>제60조</td></tr>
<tr><td>② 과세가액</td><td>비과세(<a href="/column/35-tax-free-living-expenses-gift.html">칼럼 35</a>)·과세가액 불산입 제외, 수증자가 인수한 채무 차감</td><td>제47조①</td></tr>
<tr><td>③ 10년 합산</td><td>같은 사람(직계존속이면 그 배우자 포함)에게 10년 안 받은 증여 합계 1천만 원 이상이면 합산</td><td>제47조②</td></tr>
<tr><td>④ 증여재산공제</td><td>배우자 6억, 직계존속 5천만(미성년 2천만), 직계비속 5천만, 기타친족 1천만 — <b>10년 합계</b> 한도. 혼인·출산 공제 1억 별도(<a href="/column/02-marriage-birth-gift-deduction.html">칼럼 02</a>)</td><td>제53조·제53조의2</td></tr>
<tr><td>⑤ 세율</td><td>1억 이하 10% ~ 30억 초과 50%(상속세와 같은 세율)</td><td>제56조</td></tr>
<tr><td>⑥ 세대생략 할증</td><td>자녀가 아닌 직계비속(손자녀 등)에게 30%(미성년·20억 초과 40%)</td><td>제57조</td></tr>
<tr><td>⑦ 세액공제</td><td>합산한 과거 증여세(기납부세액) 공제 후 신고세액공제 3%</td><td>제58조·제69조</td></tr>
</table></div>

<h2>2. 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>아버지 → 아들(합산)</th><th>할아버지 → 손자(참고)</th></tr>
<tr><td>이번 증여</td><td>300,000,000</td><td>300,000,000</td></tr>
<tr><td>10년 합산(어머니 증여)</td><td>+30,000,000</td><td>-</td></tr>
<tr><td>증여재산공제(10년 합계 5천만)</td><td>△50,000,000</td><td>△50,000,000</td></tr>
<tr><td>과세표준</td><td>280,000,000</td><td>250,000,000</td></tr>
<tr><td>산출세액</td><td>46,000,000</td><td>40,000,000</td></tr>
<tr><td>세대생략 할증 30%</td><td>-</td><td>+12,000,000</td></tr>
<tr><td>신고세액공제 3%</td><td>△1,380,000</td><td>△1,560,000</td></tr>
<tr><td><b>납부할 세액</b></td><td><b>44,620,000</b></td><td><b>50,440,000</b></td></tr>
</table></div>
<p>어머니께 받은 3천만 원은 당시 세금이 없었지만 이번 증여와 합산되어 과세표준이 커졌습니다. 과거 증여 때 낸 증여세가 있다면 그만큼은 빼 줍니다(제58조). 증여세 신고기한은 증여일이 속하는 달의 말일부터 <b>3개월</b>이며, 늦으면 가산세가 붙습니다(<a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>).</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 최근 <b>10년 동안</b> 같은 사람(부모님은 두 분 합산)에게 받은 증여를 모두 확인했다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</li>
<li>☐ 증여재산공제를 이미 썼는지, <b>혼인·출산 공제</b>를 받을 수 있는지 확인했다.</li>
<li>☐ 증여 후 10년 안에 증여자가 돌아가시면 <b>상속세에 다시 합산</b>된다는 점을 알고 있다(<a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>).</li>
<li>☐ 받는 사람을 나누면 세금이 달라질 수 있어 <b>분산 증여</b>를 비교했다(<a href="/column/190-split-gift-children-in-laws-grandchildren.html">칼럼 190</a>).</li>
</ul>
<p>증여는 언제·누구에게·얼마를 주느냐에 따라 세금이 크게 달라집니다. 증여 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증여할 재산 내역(현금·부동산·주식)</td><td>증여재산가액</td></tr>
<tr><td>최근 10년 증여 내역·신고서</td><td>합산·공제 사용액</td></tr>
<tr><td>가족관계증명서</td><td>공제 구분·할증 여부</td></tr>
<tr><td>혼인·출생 증빙(해당 시)</td><td>혼인·출산 공제</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">증여세 계산 한눈에</div><div class="t">10년 합산이<br>핵심이에요</div><div class="series">증여세 절세 series 14편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">아버님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 님</div><div class="say">아들에게 <span class="mk">3억 원</span>,<br>증여세가<br>얼마인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">어머니 증여까지 합쳐<br><span class="hl">약 4,462만 원</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 순서로 계산해요</div><div class="h1" style="margin-top:8px">증여세 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">재산 − 채무 + 10년 합산<br><span style="color:#c0392b">과세가액</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">− 증여재산공제<br><span style="color:#1b5fa8">과세표준</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">× 세율 (+할증) − 3%<br><span style="color:#1f8a57">납부세액</span></div></div>
</div>
{FT(3, True, '상증법 제47조·제53조·제56조·제69조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">아버지 5천만, 어머니 5천만<br>따로 받으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제가 1억?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 부모님은 한 사람으로 보아<br><b style="font-weight:900">10년 합계 5천만 원</b>만 공제돼요.</div>
{FT(4, True, '상증법 제47조②·제53조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3억 + 5년 전 어머니 3천만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>합산 − 공제</small><b style="color:#2fa36b">2.8억</b></div><div class="op">→</div><div class="bx"><small>산출세액</small><b style="color:#ff5c8a">4,600만</b></div></div>
<div class="total" style="top:610px"><small>신고세액공제 3% 차감</small><b>4,462만 원</b><span>손자에게 3억이면 5,044만 원(할증 30%)</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">세율</b><br>· 1억 이하 10%<br>· 1~5억: 1천만 + 초과분 20%</div>
{FT(5, True, '상증법 제56조·제57조·제69조②')}</div>''',
# 6 공제
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">10년 합계 한도</div><div class="h1" style="margin-top:8px">증여재산공제</div></div>
<div class="tiles" style="top:400px">
 <div class="tile wide t-red"><div class="who" style="font-size:36px">배우자에게 받으면</div><div class="amt">6억<small>원</small></div></div>
 <div class="tile t-blue"><div class="who">부모(성인)</div><div class="amt">5천만</div></div>
 <div class="tile t-green"><div class="who">미성년</div><div class="amt">2천만</div></div>
</div>
<div class="abs small" style="left:60px;right:60px;top:930px;font-size:30px;font-weight:600;color:#fff">· 기타친족(며느리·사위 등) 1천만 원<br>· 혼인·출산 공제 1억 원은 별도</div>
{FT(6, True, '상증법 제53조·제53조의2')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '증여하시기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">10년 합산</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
