import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 494
SERIES = '38'
SLUG = 'single-heir-registration-then-sale-proceeds-shared-gift-tax'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '상속 부동산을 형 한 사람 이름으로 등기한 뒤 팔아서 동생들에게 나눠 주면 — 나눠 받은 돈에 증여세가 나올 수 있습니다'
DESC = '상속재산을 협의분할해 특정 상속인 명의로 등기해 상속분이 확정된 뒤, 그 상속인이 재산을 팔아 매각대금을 다른 상속인에게 나눠 주면 나눠 받은 상속인에게 증여세가 과세된다는 것이 국세청 해석입니다(사전-2021-법규재산-1073, 상증법 제4조③). 명의신탁인지 협의분할인지는 사실판단입니다. 처음부터 실제로 나눌 몫대로 신고기한 안에 분할·등기하는 것이 안전합니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제4조③·제53조, 시행령 제3조의2, 국세청 사전-2021-법규재산-1073'
TAGS = ['상속세', '증여세', '상속재산분할', '협의분할', '형제', '부산세무사']
ALTS = ['단독 등기 후 분배 (표지)', '장남 명의 등기 문의 (상담 질문)', '원래 내 몫이니 세금 없다 O·X 퀴즈', '안전한 순서 (목록)', '핵심 숫자 (숫자 타일)', '증여세 예시 (계산 예시)', '상속 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
형제가 여럿인데 "관리하기 편하게" 시골 땅을 <b>장남 한 사람 이름으로 상속등기</b>하고, 나중에 팔면 <b>판 돈을 나눠 갖기로</b> 약속하는 집이 적지 않습니다. 가족끼리는 원래 각자 몫이라고 생각하지만, 세법은 다르게 볼 수 있습니다. 국세청은 이 분배금에 <b>증여세</b>가 과세된다고 회신했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>협의분할로 한 상속인 명의로 등기해 <b>상속분이 확정된 뒤</b> 그 재산을 팔아 다른 상속인에게 나눠 주면, 나눠 받은 사람에게 <b>증여세</b>가 과세됩니다(사전-2021-법규재산-1073).</li><li>형제자매끼리의 증여재산공제는 <b>10년간 1천만 원</b>뿐이라 세금이 생각보다 큽니다.</li><li>실제로 나눌 생각이라면 처음부터 <b>그 몫대로 분할·등기</b>하세요. 신고기한 안의 분할은 증여로 보지 않습니다(제4조③ 단서).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제4조③·제53조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 땅을 큰형 이름으로 상속등기하고, 팔면 동생들에게 2억 원씩 나눠 주기로 했습니다. 원래 우리 몫인데 세금이 또 나오나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제4조③</td><td>등기 등으로 각 상속인의 상속분이 확정된 후 공동상속인이 협의해 분할한 결과 특정 상속인이 당초 상속분을 초과해 취득하는 재산은 상속분이 감소한 상속인으로부터 <b>증여받은 것으로 보아 증여세</b> 부과. 다만 <b>상속세 신고기한까지</b> 분할한 경우와 무효·취소 등 정당한 사유가 있는 경우는 제외</td></tr>
<tr><td>시행령 제3조의2</td><td>정당한 사유: 상속회복청구 소송 확정판결, 채권자대위권 행사로 법정상속분 등기된 재산의 재분할, 물납 불허가 등에 따른 재분할</td></tr>
<tr><td>상증법 제53조 4호</td><td>4촌 이내 혈족(형제자매 포함)·3촌 이내 인척에게 받은 증여: <b>10년간 1천만 원</b> 공제</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2021-법규재산-1073<br>(2022.1.25.)</td><td>2016년 부친 사망 → 장남이 100% 상속받기로 협의분할(다른 형제는 매도 시 대금을 나눠 받기로 약정) → 2021년 매각. 공동상속인 간에 <b>명의신탁이 아닌 협의분할</b>로 상속지분이 확정·등기된 뒤 특정 상속인이 재산을 매각해 <b>매각대금을 다른 상속인에게 분배</b>하면 제4조③에 따라 <b>분배받은 상속인에게 증여세</b> 과세. 협의분할인지 명의신탁인지는 종합적으로 <b>사실판단</b></td></tr>
</table></div>

<h2>3. 증여세는 이만큼 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>동생 1인 기준</th></tr>
<tr><td>형에게 나눠 받은 금액</td><td>2억 원</td></tr>
<tr><td>증여재산공제(형제, 10년간)</td><td>1천만 원</td></tr>
<tr><td>과세표준</td><td>1억 9천만 원</td></tr>
<tr><td><b>산출세액</b></td><td><b>2,800만 원</b> (1억 이하 10% + 초과분 20%)</td></tr>
</table></div>
<p class="small">※ 신고세액공제(3%) 전, 다른 증여가 없는 경우의 단순 예시입니다. 형은 팔 때 전체 양도차익에 대한 양도소득세도 부담합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>실제로 나눌 몫이 정해져 있다면 <b>상속세 신고기한 안에 그 지분대로</b> 분할·등기하는 것이 가장 깔끔합니다. 팔 때도 각자 자기 지분만큼 양도세를 냅니다.</li>
<li>"명의만 빌려 둔 것"이라고 주장하려면 그에 맞는 증거가 필요하고, 사실판단 대상이라 인정이 쉽지 않습니다.</li>
<li>신고기한이 지난 뒤 다시 나누는 재분할 문제는 <a href="/column/28-inheritance-division-gift-tax.html">칼럼 28</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 상속재산 분할협의서</li>
<li>☐ 상속 등기부등본(등기일)</li>
<li>☐ 상속세 신고서·신고기한</li>
<li>☐ 분배 약정서·이체 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분할협의서</td><td>지분 확정 시점</td></tr>
<tr><td>매매계약서</td><td>양도세·분배액</td></tr>
<tr><td>10년 증여 내역</td><td>형제 간 공제 잔액</td></tr>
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
<div class="cv-txt"><div class="kick">형 이름 등기 후 판 돈 분배</div><div class="t">나눠 받은 돈에<br>증여세가 나와요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 님(막내)</div><div class="say">큰형 이름으로 등기,<br>팔면 2억씩 나눠요.<br><span class="mk">세금 또 나오나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">나눠 받은 돈은<br><span class="hl">증여세 대상이에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">원래 내 상속 몫이니<br>나중에 받아도 <span style="background:linear-gradient(transparent 60%,#fff 60%)">세금 없다</span>?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 등기로 확정된 뒤면<br><b style="font-weight:900">증여로 봐요</b></div>
{FT(3, True, '사전-2021-법규재산-1073')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">안전한 순서</div><div class="h1" style="margin-top:8px">나눌 거면 처음부터</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">실제 나눌 몫을<br>먼저 합의</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">②</div><div class="tx">신고기한 안에<br>그 지분대로 등기</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">팔 때 각자 지분만큼<br>양도세 신고</div></div>
</div>
{FT(4, True, '상증법 제4조③ 단서')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">형제 간 증여</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">형제 공제</div><div class="amt">1천만</div></div>
 <div class="tile t-green"><div class="who">합산 기간</div><div class="amt">10년</div></div>
 <div class="tile t-orange"><div class="who">1억 이하</div><div class="amt">10%</div></div>
 <div class="tile t-violet"><div class="who">5억 이하</div><div class="amt">20%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">공제가 작아 세금이 금방 커져요</div>
{FT(5, True, '상증법 제53조·제56조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">동생 1인 2억 원 예시</div><div class="h1" style="font-size:62px;margin-top:6px">증여세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>분배금</small><b style="font-size:50px">2억</b></div><div class="op">−</div><div class="bx"><small>형제 공제</small><b style="font-size:50px">1천만</b></div></div>
<div class="total" style="top:610px"><small>과세표준 1억 9천만 원</small><b>2,800만 원</b><span>산출세액 · 신고세액공제 전</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">등기 전에<br><b style="color:#e0463c">꼭 상담하세요!</b></div>
{FT(6, True, '상증법 제4조③')}</div>""",
CTA('상속 부동산을 나누신다면,', '<span class="hl">등기 전</span>에 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
