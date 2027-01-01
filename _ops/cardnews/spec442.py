import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 442
SLUG = 'parent-name-loan-used-by-child-inheritance-debt-deduction'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '부모님 명의 대출, 실제로는 자녀가 쓰고 이자도 냈다면 — 상속세에서 "돌아가신 분의 빚"으로 빼 주지 않습니다'
DESC = '상속세에서 빼는 채무는 상속개시 당시 피상속인의 채무로서 상속인이 실제로 부담하는 사실이 증명된 것이어야 합니다(상증법 제14조④, 시행령 제10조①). 국세청 심사청구에서는 피상속인 명의로 아파트 담보대출을 받았지만 대출금이 전액 상속인 계좌로 들어가 상속인이 쓰고 이자도 상속인이 낸 경우, 명의만 피상속인이고 실제로는 상속인의 채무라며 채무공제를 부인한 처분을 정당하다고 보았습니다(심사상속2011-0024). 반대로 피상속인이 실제 부담할 채무를 상속인 채무로 본 처분은 부당하다는 심판례도 있습니다(국심1999광0219). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제14조①④, 시행령 제10조①, 국세청 심사상속2011-0024, 국심1999광0219'
TAGS = ['상속세', '채무공제', '부모명의대출', '상속재산', '세무조사', '부산세무사']
ALTS = ['부모 명의 대출 채무공제 (표지)', '부모 명의 대출 채무공제 (상담 질문)', '채무공제 판단 기준 (목록)', '부모 명의 대출 O·X 퀴즈', '채무공제 부인 시 세금 (계산 예시)', '채무 입증 자료 (숫자 타일)', '부모 명의 대출 채무공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"아버지 집을 담보로 아버지 이름으로 대출을 받아 제가 썼고, 이자도 제가 냈어요. 아버지가 돌아가셨으니 이 대출은 상속세에서 빼 주겠지요?" 상담에서 자주 듣는 말씀입니다. 그런데 상속세에서 빼는 빚은 <b>명의</b>가 아니라 <b>실제로 누구의 빚이었는지</b>로 판단합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속세에서 빼는 채무는 <b>상속개시 당시 피상속인의 채무</b>로서 상속인이 실제로 부담하는 사실이 <b>증명된 것</b>이어야 합니다(상증법 제14조④, 시행령 제10조①).</li><li>대출 명의는 부모님이지만 <b>대출금이 자녀 계좌로 가서 자녀가 쓰고 이자도 자녀가 냈다면</b>, 실제로는 자녀의 빚으로 보아 <b>채무공제를 받지 못할 수 있습니다</b>(심사상속2011-0024).</li><li>반대로 부모님이 실제로 쓰고 갚아 오던 빚이라면 공제됩니다. 돈의 흐름(대출금 사용처·이자 납부자)을 자료로 남겨 두세요.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제14조①3호·④, 시행령 제10조① / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 아파트를 담보로 아버지 명의로 2억 4천만 원을 빌려 제 사업자금으로 쓰고, 매달 이자는 제가 아버지 통장으로 넣어 드렸습니다. 상속세 신고 때 이 대출을 빚으로 빼도 되나요?"</div>

<h2>1. 심사·심판례는 이렇게 판단했습니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>국세청 심사상속2011-0024<br>(2012.1.26.)</td><td>피상속인 아파트를 담보로 피상속인 명의 대출 2억 4천만 원을 받았는데, 대출금이 <b>전액 상속인 계좌로 입금</b>되어 상속인이 개인 용도로 쓰고 <b>이자도 매달 상속인이 지급</b>. 비록 <b>명의상으로는 피상속인의 채무이나 실제 상속인의 채무</b>로 확인되므로 채무공제를 부인한 처분은 정당</td></tr>
<tr><td>국심1999광0219<br>(1999.6.3.)</td><td>상속개시일 현재 피상속인 명의의 대출금은 피상속인이 부담해야 할 채무인데도 상속인이 부담해야 할 채무로 보아 채무공제를 부인한 처분은 <b>부당</b>(경정)</td></tr>
</table></div>
<p class="small">※ 두 결정은 각 사안의 금융거래 사실에 따라 결론이 달랐습니다. 결국 <b>대출금을 누가 썼고 이자를 누가 냈는지</b>가 판단 기준입니다. 심사·심판례는 개별 사실관계에 따른 판단입니다.</p>

<h2>2. 이렇게 판단합니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>상속세 채무공제</th></tr>
<tr><td>부모님 명의 대출, 부모님이 쓰고 부모님 돈으로 이자 납부</td><td><b>공제</b>(금융기관 채무확인서로 증명)</td></tr>
<tr><td>부모님 명의 대출, 자녀가 쓰고 자녀가 이자 납부</td><td><b>공제 안 될 수 있음</b> — 실제 자녀의 채무</td></tr>
<tr><td>자녀 명의 대출을 부모님이 쓰심</td><td>자녀 명의라 피상속인 채무로 인정받기 어려움(심사상속2011-0024에서도 주장 배척)</td></tr>
<tr><td>사망 후 새로 생긴 빚, 상속인 본인 대출</td><td>공제 안 됨(<a href="/column/48-funeral-debt-deduction.html">칼럼 48</a>)</td></tr>
</table></div>

<h2>3. 채무공제가 부인되면 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>신고 때 뺀 부모님 명의 대출</td><td>2억 4,000만 원</td></tr>
<tr><td>채무공제 부인 → 과세가액 증가</td><td>2억 4,000만 원</td></tr>
<tr><td>상속세율 30% 구간이라면 늘어나는 세금</td><td>약 <b>7,200만 원</b>(+ 과소신고·납부지연 가산세)</td></tr>
</table></div>
<p class="small">※ python으로 계산한 가상 사례입니다. 상속세율 과세표준 5억 원 초과 10억 원 이하 구간 30%(상증법 제26조). 실제 세액은 공제·세율 구간에 따라 달라집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>가족끼리 명의를 빌려 대출을 받는 일은 나중에 상속세뿐 아니라 <b>증여·차명 문제</b>로도 번질 수 있습니다.</li>
<li>부모님이 실제로 쓰신 빚이라면 <b>대출금 사용처</b>(병원비·생활비·사업자금)와 <b>이자 출금 계좌</b>를 정리해 두세요.</li>
<li>돌아가시기 전 1~2년 안에 부모님이 큰 빚을 졌는데 용도가 불분명하면 상속받은 것으로 추정될 수 있습니다(상증법 제15조, <a href="/column/189-pre-death-withdrawal-presumed-inheritance.html">칼럼 189</a>).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 금융기관 <b>부채증명서</b>(상속개시일 현재 잔액)</li>
<li>☐ 대출 실행일의 <b>입금 계좌</b>와 사용처 자료</li>
<li>☐ 매달 <b>이자·원금 납부 계좌</b> 내역</li>
<li>☐ 사인 간 채무라면 차용증·이자 지급 증빙(시행령 제10조①2호)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>대출 약정서·부채증명서</td><td>명의·잔액</td></tr>
<tr><td>대출금·이자 금융거래 내역</td><td>실제 채무자 판단</td></tr>
<tr><td>피상속인 통장 10년 내역</td><td>사용처·추정 상속재산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">명의는 부모님, 쓴 건 자녀</div><div class="t">그 대출은<br>빼 주지 않아요</div><div class="series">상속세 절세 series 26편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">장○○ 고객님</div><div class="say">아버지 명의 대출을<br>제가 쓰고 이자도 냈어요.<br><span class="mk">상속세에서 빼죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">실제로는<br><span class="hl">본인 빚</span>으로 봐요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상속세 채무공제</div><div class="h1" style="margin-top:8px">이렇게 봐요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">부모님이 쓰고 갚던 빚<br><span style="color:#1f8a57">공제</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">명의만 부모님, 자녀가 사용<br><span style="color:#c0392b">공제 안 될 수 있음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">사망 후 생긴 빚<br><span style="color:#c0392b">공제 안 됨</span></div></div>
</div>
{FT(3, True, '상증법 제14조④, 시행령 제10조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">대출 명의가<br>부모님이면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 공제?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 누가 쓰고 누가<br><b style="font-weight:900">이자를 냈는지로 판단해요</b></div>
{FT(4, True, '국세청 심사상속2011-0024')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부모 명의 대출 2.4억 공제 부인 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세가액 증가</small><b style="font-size:54px">2.4억</b></div><div class="op">×</div><div class="bx"><small>세율(가정)</small><b style="font-size:54px">30%</b></div></div>
<div class="total" style="top:610px"><small>늘어나는 상속세</small><b>약 7,200만 원</b><span>+ 과소신고·납부지연 가산세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">돈의 흐름을<br><b style="color:#e0463c">자료로 남기세요</b></div>
{FT(5, True, '상증법 제26조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">채무 입증</div><div class="h1" style="margin-top:8px">준비 자료</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">금융기관 빚</div><div class="amt" style="font-size:50px">부채증명서</div></div>
 <div class="tile t-green"><div class="who">대출금 사용처</div><div class="amt" style="font-size:50px">입금 계좌</div></div>
 <div class="tile t-green"><div class="who">이자 납부</div><div class="amt" style="font-size:50px">출금 계좌</div></div>
 <div class="tile t-red"><div class="who">개인 간 빚</div><div class="amt" style="font-size:50px">차용증·이자</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">명의 빌려 쓰는 대출은 피하세요</div>
{FT(6, True, '상증법 시행령 제10조①')}</div>""",
CTA('부모님 명의 빚이 있으시다면,', '<span class="hl">실제 채무자</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
