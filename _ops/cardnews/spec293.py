import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 293
SLUG = 'gift-tax-minimum-threshold-500k'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '증여세 과세표준이 50만 원 미만이면 증여세가 없습니다 — 과세최저한, 다만 10년 합산·증여재산공제를 뺀 뒤의 금액 기준, 성년 자녀는 부모님께 10년간 5,049만 원까지 세금 0원'
DESC = '상속세 및 증여세법 제55조제2항에 따라 증여세 과세표준이 50만 원 미만이면 증여세를 부과하지 않습니다. 이때 과세표준은 받은 금액 그대로가 아니라 10년 안 같은 사람(부모는 부부 합산)에게 받은 증여를 더하고 증여재산공제(배우자 6억·성년 자녀 5천만·미성년 2천만·기타 친족 1천만 원)를 뺀 금액입니다. 50만 원을 넘으면 그 전체에 세율 10%부터 적용됩니다. 2026-12-11 현행 법령 기준.'
OGDESC = '상증법 제47조·제53조·제55조·제56조·제69조'
TAGS = ['증여세과세최저한', '50만원', '증여재산공제', '10년합산', '소액증여', '부산세무사']
ALTS = ['증여세 과세최저한 50만 원 (표지)', '증여세 과세최저한 50만 원 (상담 질문)', '증여세 과세최저한 50만 원 (계산 순서)', '증여세 과세최저한 50만 원 (O·X 퀴즈)', '증여세 과세최저한 50만 원 (관계별 금액)', '증여세 과세최저한 50만 원 (넘으면)', '증여세 과세최저한 50만 원 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>"아주 적은 돈도 증여세 신고를 해야 하나요?"</b>라는 질문을 자주 받습니다. 증여세에는 <b>과세최저한</b>이라는 제도가 있어서, 과세표준이 <b>50만 원 미만</b>이면 증여세를 매기지 않습니다. 다만 여기서 말하는 50만 원은 "받은 돈 50만 원"이 아니라 계산을 거친 뒤의 금액입니다. 오늘은 이 부분을 정확히 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>증여세 <b>과세표준이 50만 원 미만</b>이면 증여세를 부과하지 않습니다(상증법 제55조②).</li><li>과세표준은 <b>10년 안 같은 사람에게 받은 증여를 합산</b>하고 <b>증여재산공제</b>를 뺀 금액입니다. 그래서 성년 자녀가 부모님께 받는 경우 10년간 합계 <b>5,049만 원까지</b>는 계산상 세금이 0원입니다.</li><li>과세표준이 50만 원 이상이 되면 <b>그 전체 금액</b>에 세율(1억 원 이하 10%)이 적용됩니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제47조·제53조·제55조·제56조·제69조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 동안 아버지께 5천만 원을 받았는데, 이번에 30만 원을 더 받으면 증여세가 나오나요?"</div>

<h2>1. 과세표준은 이렇게 계산합니다</h2>
<div class="tbl"><table>
<tr><th>순서</th><th>내용</th><th>근거</th></tr>
<tr><td>① 이번 증여재산가액</td><td>받은 재산(담보 채무를 인수했다면 그만큼 차감)</td><td>제47조①</td></tr>
<tr><td>② 10년 합산</td><td>증여일 전 10년 안에 <b>같은 사람</b>에게 받은 증여의 합계가 <b>1천만 원 이상</b>이면 더함(증여자가 부모 등 직계존속이면 그 배우자도 같은 사람으로 봄)</td><td>제47조②</td></tr>
<tr><td>③ 증여재산공제</td><td>배우자 6억 원 / 직계존속 5천만 원(미성년자 2천만 원) / 직계비속 5천만 원 / 그 밖의 4촌 이내 혈족·3촌 이내 인척 1천만 원, <b>10년 합계 한도</b></td><td>제53조</td></tr>
<tr><td>④ 감정평가 수수료</td><td>감정평가로 신고한 경우 일정 한도에서 차감</td><td>제55조①</td></tr>
<tr><td>⑤ 과세표준</td><td><b>50만 원 미만이면 증여세 없음</b></td><td>제55조②</td></tr>
</table></div>
<p class="small">※ 명의신탁 증여의제, 특수관계법인 거래 증여의제 등 일부 증여(합산배제증여재산)는 계산 방법이 따로 정해져 있습니다.</p>

<h2>2. 관계별로 보면 — 10년 합계 이만큼까지는 계산상 0원</h2>
<div class="tbl"><table>
<tr><th>누구에게 받았나요</th><th>증여재산공제(10년)</th><th>증여세가 계산상 0원인 10년 합계</th></tr>
<tr><td>배우자</td><td>6억 원</td><td>6억 49만 원까지</td></tr>
<tr><td>부모·조부모(성년 자녀)</td><td>5천만 원</td><td>5,049만 원까지</td></tr>
<tr><td>부모·조부모(미성년 자녀)</td><td>2천만 원</td><td>2,049만 원까지</td></tr>
<tr><td>자녀·손주</td><td>5천만 원</td><td>5,049만 원까지</td></tr>
<tr><td>형제·삼촌 등 4촌 이내 혈족·3촌 이내 인척</td><td>1천만 원</td><td>1,049만 원까지</td></tr>
<tr><td>친구·지인 등 그 밖의 사람</td><td>없음</td><td>49만 원까지</td></tr>
</table></div>
<p class="small">※ 만 원 단위로 정리했습니다(과세표준 49만 원). 증여재산공제는 수증자 기준으로 같은 그룹(예: 직계존속 전체)끼리 10년간 한도를 함께 씁니다. 조부모에게 받으면 세대생략 할증이 붙을 수 있으나, 과세표준 50만 원 미만이면 세금 자체가 없습니다.</p>

<h2>3. 사례로 계산해 보겠습니다</h2>
<div class="tbl"><table>
<tr><th>사례(가상)</th><th>과세표준</th><th>증여세</th></tr>
<tr><td>친구에게 40만 원</td><td>400,000원</td><td><b>0원</b>(50만 원 미만)</td></tr>
<tr><td>친구에게 80만 원</td><td>800,000원</td><td>산출세액 80,000원 − 신고세액공제 2,400원 = <b>77,600원</b></td></tr>
<tr><td>성년 자녀, 10년 안 아버지께 5천만 원 받은 뒤 30만 원 더</td><td>5,030만 원 − 5천만 원 = 300,000원</td><td><b>0원</b></td></tr>
<tr><td>성년 자녀, 10년 안 아버지께 5천만 원 받은 뒤 100만 원 더</td><td>5,100만 원 − 5천만 원 = 1,000,000원</td><td>산출세액 100,000원 − 신고세액공제 3,000원 = <b>97,000원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 신고세액공제 3%는 신고기한(증여일이 속하는 달의 말일부터 3개월) 안에 신고한 경우입니다(제69조②). 앞서 낸 증여세가 있으면 기납부세액으로 뺍니다.</p>
<p>보시는 것처럼 50만 원은 <b>"빼 주는 금액"이 아니라 "이 금액 미만이면 아예 부과하지 않는 기준선"</b>입니다. 과세표준이 100만 원이면 50만 원을 넘는 부분만이 아니라 100만 원 전체에 세율이 적용됩니다.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ <b>10년 안</b>에 같은 분(부모님은 두 분 합산)께 받은 증여가 있는지 먼저 확인했다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</li>
<li>☐ 생활비·교육비·축하금처럼 <b>처음부터 비과세</b>인 증여인지 구분했다(<a href="/column/35-tax-free-living-expenses-gift.html">칼럼 35</a>).</li>
<li>☐ 증여재산공제를 이미 다 썼다면 <b>작은 금액도 과세표준에 바로 잡힌다</b>는 점을 알았다.</li>
<li>☐ 나중에 자금출처를 설명할 수 있도록 <b>이체 내역과 메모</b>를 남겨 두었다.</li>
</ul>
<p>"얼마 안 되니 괜찮겠지" 하고 넘긴 돈이 10년 합산으로 묶이면 이야기가 달라집니다. 증여를 계획하신다면 지금까지 받은 금액부터 함께 정리해 보시길 권합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>최근 10년 증여 내역(이체 내역·증여세 신고서)</td><td>합산 대상·공제 사용액</td></tr>
<tr><td>가족관계증명서</td><td>증여자와의 관계·공제 금액</td></tr>
<tr><td>이번 증여 재산 자료</td><td>증여재산가액·평가</td></tr>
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
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">증여세 과세최저한</div><div class="t">과세표준 50만 원 미만,<br>증여세 0원</div><div class="series">증여세 절세 series 15편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">이○○ 님</div><div class="say">아버지께 5천만 원 받고<br><span class="mk">30만 원</span> 더 받으면<br>세금 나오나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">과세표준 30만 원,<br><span class="hl">증여세 0원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">계산 보기 →</div>
{FT(2, False)}</div>''',
# 3 계산 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">받은 돈 그대로가 아니에요</div><div class="h1" style="margin-top:8px">과세표준 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">이번 증여 +<br><span style="color:#c0392b">10년 안 같은 분 증여</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">− 증여재산공제<br><span style="color:#1b5fa8">성년 자녀 5천만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">50만 원 미만이면<br><span style="color:#1f8a57">증여세 없음</span></div></div>
</div>
{FT(3, True, '상증법 제47조②·제53조·제55조②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">과세표준 100만 원이면<br>50만 원만 빼고<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">과세한다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 50만 원은 기준선이라<br><b style="font-weight:900">100만 원 전체</b>에 10% 적용돼요.</div>
{FT(4, True, '상증법 제55조②·제56조')}</div>''',
# 5 관계별
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">10년 합계, 계산상 0원</div><div class="h1" style="margin-top:8px">관계별 금액</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">배우자<br><span style="color:#1f8a57">6억 49만 원까지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">부모님 → 성년 자녀<br><span style="color:#1b5fa8">5,049만 원까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">친구·지인<br><span style="color:#c0392b">49만 원까지</span></div></div>
</div>
{FT(5, True, '상증법 제53조·제55조②')}</div>''',
# 6 넘으면
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5천만 원 받은 뒤 100만 원 더 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">50만 원을 넘으면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세표준</small><b style="color:#2fa36b">100만</b></div><div class="op">×10%</div><div class="bx"><small>산출세액</small><b style="color:#ff5c8a">10만</b></div></div>
<div class="total" style="top:610px"><small>신고세액공제 3% 차감</small><b>97,000원</b><span>기한 안 신고 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">30만 원 더</b>였다면<br>과세표준 30만 원<br>→ 증여세 0원</div>
{FT(6, True, '상증법 제55조②·제56조·제69조②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '증여 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">10년 합산</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
