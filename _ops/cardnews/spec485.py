import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 485
SERIES = '36'
SLUG = 'son-in-law-gift-from-father-and-mother-in-law-not-aggregated'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '사위·며느리가 장인·장모(시부모)에게 따로 받으면, 10년 합산은 어떻게 될까요? — 직계존속이 아니어서 두 분을 한 사람으로 보지 않습니다'
DESC = '증여세는 10년 안에 같은 사람에게 받은 증여를 합산하는데, 증여자가 직계존속일 때만 그 배우자를 같은 사람으로 봅니다(상증법 제47조②). 사위·며느리에게 장인·장모(시부모)는 직계존속이 아닌 인척이므로 두 분에게 받은 증여는 따로 계산하며(국세청 서면-2016-상속증여-3372), 증여재산공제는 기타친족 몫 10년간 1천만 원입니다(제53조 4호). 다만 딸·아들에게 줄 재산을 돌려 준 것이면 실질에 따라 과세될 수 있습니다(국세기본법 제14조③). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제47조②·제53조·제56조, 국세기본법 제14조③, 국세청 서면-2016-상속증여-3372'
TAGS = ['증여세', '사위', '며느리', '10년합산', '증여재산공제', '부산세무사']
ALTS = ['사위 증여 합산 (표지)', '장인·장모 증여 문의 (상담 질문)', '장인·장모는 한 사람 O·X 퀴즈', '누구와 합산하나 (목록)', '공제 금액 (숫자 타일)', '세액 비교 (계산 예시)', '증여세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
자녀가 아버지·어머니에게 따로 증여받으면 증여세는 <b>두 분을 한 사람</b>으로 보고 10년간 합산합니다. 그런데 <b>사위·며느리</b>가 장인·장모나 시부모님께 받는 경우는 다릅니다. 법 조문의 한 줄 차이로 계산이 달라지니, 정확히 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>10년 합산에서 "같은 사람"에 배우자를 포함하는 것은 <b>증여자가 직계존속</b>일 때뿐입니다(상증법 제47조②).</li><li>사위·며느리에게 장인·장모(시부모)는 <b>인척</b>이라 두 분 증여를 <b>따로 계산</b>합니다(서면-2016-상속증여-3372).</li><li>공제는 기타친족 몫 <b>10년간 1천만 원</b>뿐이고, 자녀에게 줄 돈을 돌려 준 것이면 <b>실질대로 과세</b>될 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제47조·제53조·제56조, 국세기본법 제14조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"장인어른이 3억, 장모님이 3억을 주시겠다고 합니다. 두 분 것을 합쳐서 6억으로 계산하나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제47조②</td><td>증여일 전 10년 이내에 <b>동일인</b>(증여자가 <b>직계존속인 경우에는 그 직계존속의 배우자를 포함</b>)에게 받은 증여재산가액 합계가 1천만 원 이상이면 합산</td></tr>
<tr><td>상증법 제53조</td><td>배우자 6억 원, 직계존속 5천만 원(미성년자 2천만 원), 직계비속 5천만 원, <b>그 밖의 4촌 이내 혈족·3촌 이내 인척 1천만 원</b>(각 10년 합계 한도)</td></tr>
<tr><td>국세기본법 제14조③</td><td>제3자를 통한 간접적인 방법 등으로 세법 혜택을 부당하게 받으려는 것이면 <b>경제적 실질</b>에 따라 직접 거래로 보아 과세</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2016-상속증여-3372<br>(2016.4.26.)</td><td>10년 이내 동일인(증여자가 직계존속이면 그 배우자 포함)에게 받은 증여는 합산하며, <b>장인과 장모는 동일인에 해당하지 않음</b></td></tr>
</table></div>

<h2>3. 누구와 합산하나요?</h2>
<div class="tbl"><table>
<tr><th>받는 사람</th><th>주는 사람</th><th>한 사람으로 보아 합산?</th></tr>
<tr><td>딸·아들</td><td>아버지와 어머니</td><td><b>예</b>(직계존속과 그 배우자)</td></tr>
<tr><td>사위</td><td>장인과 장모</td><td><b>아니요</b>(각각 따로)</td></tr>
<tr><td>며느리</td><td>시아버지와 시어머니</td><td><b>아니요</b>(각각 따로)</td></tr>
</table></div>

<h2>4. 세액은 이렇게 달라집니다 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>산출세액</th></tr>
<tr><td>사위가 장인 3억 → 장모 3억(순서대로)</td><td>장인분: (3억 − 1천만) → 4,800만 원<br>장모분: 3억(공제 소진) → 5,000만 원</td><td><b>9,800만 원</b></td></tr>
<tr><td>딸이 아버지 3억 + 어머니 3억</td><td>합산 6억 − 5천만 = 5.5억 → 9천만 + 5천만×30%</td><td>1억 500만 원</td></tr>
</table></div>
<p class="small">※ 세율 10~50%(1억 이하 10%, 5억 이하 20%, 10억 이하 30%) 적용, 신고세액공제(3%) 전 금액입니다. 사위 쪽이 늘 유리한 것은 아니며, 실제로는 딸 부부의 자금 흐름 등을 보아 판단합니다.</p>

<h2>5. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>증여재산공제 1천만 원은 장인·장모·삼촌 등 <b>기타친족 전체</b>를 합쳐 10년간 1천만 원입니다.</li>
<li>사위 명의로 받았지만 실제로 딸이 쓰는 돈이면, 딸에게 준 것으로 보아 <b>아버지·어머니 증여와 합산</b>될 수 있습니다.</li>
<li>사위·며느리는 상속인이 아니어서 사전증여의 상속재산 합산 기간이 자녀와 다릅니다. 분산 증여 비교는 <a href="/column/190-split-gift-children-in-laws-grandchildren.html">칼럼 190</a>을 참고하세요.</li>
</ul>

<h2>6. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 증여자별 이체 내역(누가 누구에게)</li>
<li>☐ 최근 10년 증여 신고 내역</li>
<li>☐ 받은 돈의 사용처 증빙</li>
<li>☐ 가족관계증명서·혼인관계증명서</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>10년 증여 내역</td><td>합산 대상·공제 잔여액</td></tr>
<tr><td>이체 내역</td><td>증여자·수증자 구분</td></tr>
<tr><td>자금 사용처</td><td>실질 귀속</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사위·며느리 증여 10년 합산</div><div class="t">장인·장모는<br>따로 계산해요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님(사위)</div><div class="say">장인 3억, 장모 3억.<br>합쳐서 6억으로<br><span class="mk">계산하나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">두 분은<br><span class="hl">따로 계산해요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">사위에게 장인·장모는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">한 사람</span>으로 보아<br>합산한다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 직계존속일 때만<br><b style="font-weight:900">배우자를 포함해요</b></div>
{FT(3, True, '상증법 제47조②, 서면-2016-상속증여-3372')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">한 사람으로 볼까?</div><div class="h1" style="margin-top:8px">10년 합산 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">자녀 ← 아버지·어머니<br><span style="color:#1f8a57">합산 O</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">사위 ← 장인·장모<br><span style="color:#c0392b">합산 X(따로)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">며느리 ← 시부모<br><span style="color:#c0392b">합산 X(따로)</span></div></div>
</div>
{FT(4, True, '상증법 제47조②')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">10년 증여재산공제</div><div class="h1" style="margin-top:8px">누구에게서?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">배우자</div><div class="amt">6억</div></div>
 <div class="tile t-green"><div class="who">부모(성년)</div><div class="amt">5천만</div></div>
 <div class="tile t-orange"><div class="who">장인·장모 등</div><div class="amt">1천만</div></div>
 <div class="tile t-violet"><div class="who">합산 기간</div><div class="amt">10년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">기타친족 1천만 원은 모두 합쳐서예요</div>
{FT(5, True, '상증법 제53조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">3억 + 3억 예시(산출세액)</div><div class="h1" style="font-size:62px;margin-top:6px">누가 받느냐 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>사위(따로)</small><b style="font-size:50px">9,800만</b></div><div class="op">vs</div><div class="bx"><small>딸(합산)</small><b style="font-size:50px">1억 500만</b></div></div>
<div class="total" style="top:610px"><small>단, 실제로 딸이 쓰면</small><b style="font-size:60px">딸 증여로 볼 수 있어요</b><span>우회 증여는 실질대로(국기법 제14조③)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">신고세액공제 전 금액<br><b style="color:#e0463c">자금 흐름이 핵심!</b></div>
{FT(6, True, '상증법 제56조, 국세기본법 제14조')}</div>""",
CTA('사위·며느리 증여를 계획하신다면,', '<span class="hl">10년 증여 내역</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
