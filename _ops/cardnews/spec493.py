import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 493
SERIES = '37'
SLUG = 'spouse-died-before-inheritance-division-spouse-deduction-legal-share'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '아버지 재산을 나누기 전에 어머니도 돌아가셨다면 — 협의분할 전이라도 어머니의 법정상속분만큼 배우자상속공제를 받을 수 있습니다'
DESC = '아버지가 돌아가신 뒤 상속재산을 협의분할하거나 상속포기하기 전, 배우자상속재산분할기한 이전에 어머니도 돌아가시면 아버지 상속재산 중 어머니의 법정상속지분을 어머니가 실제 상속받은 금액으로 보아 배우자상속공제를 적용한다는 것이 국세청 해석입니다(기준-2017-법령해석재산-0098, 기준-2019-법령해석재산-0494). 어머니 몫은 다시 어머니의 상속재산이 되고, 10년 안의 재상속이면 단기 재상속 세액공제(상증법 제30조)도 확인하세요. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제19조·제30조, 국세청 기준-2017-법령해석재산-0098·기준-2019-법령해석재산-0494'
TAGS = ['상속세', '배우자상속공제', '법정상속분', '재상속', '단기재상속세액공제', '부산세무사']
ALTS = ['분할 전 어머니 사망 (표지)', '부모님 연달아 돌아가신 경우 문의 (상담 질문)', '나누기 전이면 5억만 O·X 퀴즈', '처리 순서 (목록)', '핵심 숫자 (숫자 타일)', '배우자공제 세액 예시 (계산 예시)', '상속세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버지께서 돌아가시고 경황없이 지내다 보면, 재산을 어떻게 나눌지 정하기도 전에 <b>어머니까지 돌아가시는</b> 안타까운 일이 생기기도 합니다. 이때 “어머니가 실제로 받은 재산이 없으니 <b>배우자상속공제는 최소 5억 원만</b> 되는 것 아닌가요?”라는 질문을 많이 받습니다. 국세청 해석을 바탕으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>협의분할·상속포기가 없는 상태에서 <b>배우자상속재산분할기한 전에 어머니가 돌아가시면</b>, 아버지 재산 중 어머니의 <b>법정상속분</b>을 어머니가 실제 상속받은 것으로 봅니다.</li><li>그래서 아버지 상속세에서 <b>법정상속분만큼 배우자상속공제</b>(한도 30억 원)를 받을 수 있습니다(기준-2017-법령해석재산-0098, 기준-2019-법령해석재산-0494).</li><li>어머니 몫은 다시 <b>어머니의 상속재산</b>이 되고, 10년 안의 재상속이면 <b>단기 재상속 세액공제</b>(1년 이내 100%)를 확인하세요.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제19조·제30조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 돌아가시고 석 달 만에 어머니도 돌아가셨습니다. 재산은 아직 아버지 명의 그대로인데, 어머니 몫 배우자공제는 받을 수 없는 건가요?"</div>

<h2>1. 배우자상속공제, 원래는 이렇게 받습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제19조①</td><td>배우자가 <b>실제 상속받은 금액</b>을 공제. 한도는 (상속재산 − 상속인 아닌 수유자 유증분 + 상속인 사전증여재산) × <b>배우자 법정상속분</b> − 배우자 사전증여 과세표준, 최대 <b>30억 원</b></td></tr>
<tr><td>같은 조 ②</td><td>상속세 신고기한 다음 날부터 <b>9개월</b>(배우자상속재산분할기한)까지 배우자 몫을 <b>분할(등기·등록·명의개서)</b>하고 신고해야 적용</td></tr>
<tr><td>같은 조 ④</td><td>배우자가 실제 상속받은 금액이 없거나 5억 원 미만이면 <b>5억 원</b> 공제</td></tr>
</table></div>
<p>원칙대로라면 어머니 명의로 나눈 재산이 없으니 5억 원만 공제될 것처럼 보입니다. 그런데 분할하기도 전에 배우자가 돌아가신 경우에는 국세청이 따로 정리해 두었습니다.</p>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>기준-2017-법령해석재산-0098<br>(2017.7.25.)</td><td>피상속인 사망 후 공동상속인들이 <b>협의분할 또는 상속포기 사실이 없는 상태</b>에서 <b>배우자상속재산분할기한 이전에 배우자가 사망</b>한 경우, 피상속인 상속재산 중 배우자의 <b>법정상속지분</b>은 배우자가 실제 상속받은 금액으로 보아 배우자상속공제 적용</td></tr>
<tr><td>기준-2019-법령해석재산-0494<br>(2019.9.5.)</td><td>아버지 사망 후 약 석 달 만에 어머니가 사망하고, 그 뒤 자녀들이 토지를 나눠 등기한 사안에서도 위 해석을 참고하라고 회신</td></tr>
</table></div>

<h2>3. 세금 차이는 (가상 사례)</h2>
<p>아버지 상속재산 <b>20억 원</b>(채무 없음), 상속인은 어머니와 자녀 2명. 어머니 법정상속분은 1.5/3.5 = <b>3/7</b>입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>법정상속분 인정</th><th>5억 원만 공제한다면</th></tr>
<tr><td>상속재산</td><td>20억 원</td><td>20억 원</td></tr>
<tr><td>배우자상속공제</td><td><b>8억 5,714만 원</b> (20억 × 3/7)</td><td>5억 원</td></tr>
<tr><td>일괄공제</td><td>5억 원</td><td>5억 원</td></tr>
<tr><td>과세표준</td><td>6억 4,286만 원</td><td>10억 원</td></tr>
<tr><td>산출세액</td><td><b>약 1억 3,286만 원</b></td><td>2억 4,000만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(만 원 미만 반올림, 감정평가수수료·신고세액공제·금융재산공제 등 제외). 차이는 약 <b>1억 714만 원</b>입니다.</p>

<h2>4. 어머니 몫은 다시 상속됩니다</h2>
<ul>
<li>법정상속분으로 본 어머니 몫(예시 8억 5,714만 원)은 <b>어머니의 상속재산</b>이 되어 자녀들이 다시 상속세를 신고합니다(어머니 사망일이 속하는 달의 말일부터 6개월).</li>
<li>앞선 상속 후 <b>10년 이내</b>에 다시 상속이 개시되면, 재상속되는 재산에 대한 앞선 상속세 상당액을 <b>단기 재상속 세액공제</b>로 빼 줍니다. 공제율은 <b>1년 이내 100%</b>, 그 뒤 1년마다 10%씩 줄어 10년 이내 10%입니다(상증법 제30조). 자세한 내용은 <a href="/column/76-short-term-reinheritance-credit.html">단기 재상속 세액공제 칼럼</a>을 참고하세요.</li>
<li>아버지 상속과 어머니 상속을 <b>함께 계산</b>해 보고 신고하시는 것이 좋습니다.</li>
</ul>

<h2>5. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>해석은 <b>협의분할·상속포기가 없는 상태</b>에서 배우자가 <b>분할기한 전에</b> 사망한 경우입니다. 이미 어머니 몫을 다르게 나눠 두었거나 기한이 지난 뒤라면 달라질 수 있습니다.</li>
<li>공제 한도는 법정상속분 기준 금액과 <b>30억 원</b> 중 작은 금액입니다.</li>
<li>배우자상속공제의 기본은 <a href="/column/378-spouse-share-first-second-inheritance.html">배우자 몫 나누기 칼럼</a>을 참고하세요.</li>
</ul>

<h2>6. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 두 분의 사망 일자(기본증명서)</li>
<li>☐ 가족관계증명서(상속인 확인)</li>
<li>☐ 아버지 명의 재산 목록(등기부·잔액증명)</li>
<li>☐ 상속포기·협의분할 여부 확인</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사망 일자</td><td>분할기한 전 사망 여부, 재상속 기간</td></tr>
<tr><td>재산·채무 목록</td><td>법정상속분 계산</td></tr>
<tr><td>어머니 고유재산</td><td>2차 상속세 계산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#f2c4d9;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">나누기 전에 어머니도 돌아가셨다면</div><div class="t">어머니 법정상속분<br>배우자공제 돼요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 님</div><div class="say">재산을 나누기도 전에<br>어머니도 돌아가셨어요.<br><span class="mk">배우자공제 못 받나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">어머니 법정상속분만큼<br><span class="hl">공제받을 수 있어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">어머니 몫을 나누기 전<br>돌아가시면 배우자공제는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">5억 원만</span> 된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 법정상속분을<br><b style="font-weight:900">실제 받은 것으로</b> 봐요</div>
{FT(3, True, '기준-2017-법령해석재산-0098')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게 정리해요</div><div class="h1" style="margin-top:8px">부모님 연달아 상속</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">아버지 상속세<br>어머니 법정상속분 공제</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">어머니 몫<br>어머니 상속재산으로</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">10년 안 재상속<br><span style="color:#2456b3">단기재상속 세액공제</span></div></div>
</div>
{FT(4, True, '상증법 제19조·제30조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">배우자상속공제</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">최소</div><div class="amt">5억</div></div>
 <div class="tile t-green"><div class="who">최대</div><div class="amt">30억</div></div>
 <div class="tile t-orange"><div class="who">분할기한</div><div class="amt" style="font-size:50px">+9개월</div></div>
 <div class="tile t-violet"><div class="who">1년 내 재상속</div><div class="amt">100%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">분할기한은 신고기한 다음 날부터 9개월</div>
{FT(5, True, '상증법 제19조②·제30조②')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">상속재산 20억 원 예시</div><div class="h1" style="font-size:62px;margin-top:6px">법정상속분 인정하면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>5억만 공제</small><b style="font-size:50px">2.4억</b></div><div class="op">→</div><div class="bx"><small>3/7 공제</small><b style="font-size:50px">1.33억</b></div></div>
<div class="total" style="top:610px"><small>배우자공제 20억 × 3/7</small><b>약 1.07억 원 절세</b><span>산출세액 기준 가상 사례</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">어머니 상속세도<br><b style="color:#e0463c">함께 계산하세요!</b></div>
{FT(6, True, '상증법 제19조①')}</div>""",
CTA('부모님을 연달아 여의셨다면,', '<span class="hl">두 번의 상속</span>을 함께 계산해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
