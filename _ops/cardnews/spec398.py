import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 398
SLUG = 'debt-repayment-funds-gift-presumption'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '자녀가 대출을 한꺼번에 갚았다면 — 소득·재산으로 설명이 안 되면 "부모님께 받은 돈"으로 추정합니다(채무상환자금 증여추정), 입증 못 한 금액이 상환액의 20%와 2억 원 중 적은 금액 이상이면 대상'
DESC = '상속세 및 증여세법 제45조제2항과 시행령 제34조에 따라 채무자의 직업·연령·소득·재산 상태로 볼 때 스스로 채무를 갚았다고 보기 어렵고, 신고·과세된 소득, 신고된 상속·수증재산, 재산 처분대금 등으로 입증한 금액이 상환금액에 못 미치면 그 상환자금을 증여받은 것으로 추정합니다. 다만 입증하지 못한 금액이 상환금액의 20%와 2억 원 중 적은 금액에 미달하거나, 10년 합계액이 국세청장이 정한 금액 이하이거나, 출처를 충분히 소명하면 제외합니다. 하루 1천만 원 이상 현금 입출금은 금융회사가 금융정보분석원에 보고합니다(특정금융정보법 제4조의2). 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제45조제2항·제3항, 시행령 제34조, 특정 금융거래정보의 보고 및 이용 등에 관한 법률 제4조의2, 시행령 제8조의2'
TAGS = ['자금출처', '채무상환', '증여추정', '대출상환', '고액현금거래', '부산세무사']
ALTS = ['채무상환자금 증여추정 (표지)', '채무상환자금 증여추정 (상담 질문)', '채무상환자금 증여추정 (입증 자료)', '채무상환자금 증여추정 (O·X 퀴즈)', '채무상환자금 증여추정 (판단 예시)', '채무상환자금 증여추정 (현금 거래 보고)', '채무상환자금 증여추정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
자녀가 집을 살 때 받은 <b>주택담보대출을 몇 년 만에 한꺼번에 갚는</b> 경우가 있습니다. 자녀 소득으로 충분히 설명되면 문제가 없지만, 그렇지 않으면 세무서는 "부모님께 돈을 받아 갚은 것"으로 <b>추정</b>할 수 있습니다. 이것이 <b>채무상환자금 증여추정</b>입니다. 집을 살 때의 자금출처(<a href="/column/30-source-of-funds-family-loan.html">칼럼 30</a>)와 같은 원리로, <b>빚을 갚을 때</b>도 적용됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>직업·연령·소득·재산으로 볼 때 <b>스스로 갚았다고 보기 어려우면</b>, 갚은 때에 그 상환자금을 <b>증여받은 것으로 추정</b>합니다.</li><li>신고된 소득, 신고된 상속·증여재산, 재산 처분대금 등으로 <b>입증하지 못한 금액</b>이 <b>상환액의 20%와 2억 원 중 적은 금액 이상</b>이면 추정 대상입니다.</li><li>10년 합계가 국세청장이 정한 금액 이하이거나 <b>출처를 충분히 소명</b>하면 추정하지 않습니다. 하루 <b>1천만 원 이상 현금</b> 입출금은 금융정보분석원에 보고됩니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제45조제2항·제3항, 시행령 제34조, 특정금융정보법 제4조의2, 시행령 제8조의2 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"서른 살 아들이 연봉 4천만 원인데, 아파트 살 때 받은 대출 2억 원을 올해 한 번에 갚았습니다. 아들 저축은 5천만 원 정도였고 나머지는 제가 보태 줬는데, 문제가 될까요?"</div>

<h2>1. 출처로 인정되는 자금</h2>
<div class="tbl"><table>
<tr><th>입증 자료</th><th>근거</th></tr>
<tr><td>신고했거나 과세(비과세·감면 포함)받은 <b>소득금액</b></td><td>시행령 제34조①1호</td></tr>
<tr><td>신고했거나 과세받은 <b>상속·수증재산</b>의 가액</td><td>시행령 제34조①2호</td></tr>
<tr><td>재산을 <b>처분한 대가</b>나 <b>새로 빌린 돈</b>으로 그 채무 상환에 직접 쓴 금액</td><td>시행령 제34조①3호</td></tr>
</table></div>

<h2>2. 추정 여부 판단 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>상환한 대출</td><td>2억 원</td></tr>
<tr><td>입증된 금액(신고 소득으로 모은 저축)</td><td>5,000만 원</td></tr>
<tr><td>입증하지 못한 금액</td><td><b>1억 5,000만 원</b></td></tr>
<tr><td>추정 제외 기준: 상환액 20%(4,000만 원)와 2억 원 중 적은 금액</td><td>4,000만 원</td></tr>
<tr><td>판단</td><td>1억 5,000만 원 ≥ 4,000만 원 → <b>증여추정 대상</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 추정 대상이 되더라도 <b>출처를 충분히 소명</b>하면 증여로 보지 않습니다(상증법 제45조③). 실제로 부모님이 보태 주신 돈이라면 <b>증여세 신고</b>를 하는 것이 정답이며, 성인 자녀는 10년간 5,000만 원까지 증여재산공제를 받습니다(<a href="/column/03-gift-deduction-10year-rule.html">칼럼 03</a>).</p>

<h2>3. 추정하지 않는 경우</h2>
<ul>
<li>입증하지 못한 금액이 <b>상환액의 20%와 2억 원 중 적은 금액에 미달</b>하는 경우(시행령 제34조① 단서)</li>
<li>상환일 전 10년 이내 상환자금 합계가 연령·직업·재산 상태 등을 고려해 <b>국세청장이 정하는 금액 이하</b>인 경우(시행령 제34조②, 합계 5천만 원 이상 범위에서 국세청장이 정함)</li>
<li>상환자금의 출처를 <b>충분히 소명</b>한 경우(상증법 제45조③)</li>
</ul>

<h2>4. 현금으로 주면 모를까요?</h2>
<p>금융회사는 <b>같은 사람 명의로 하루에 1천만 원 이상</b> 현금을 입금하거나 출금하면 그 사실을 <b>30일 안에 금융정보분석원에 보고</b>합니다(특정금융정보법 제4조의2①, 시행령 제8조의2). 보고를 피하려고 금액을 나눠 거래하는 것으로 의심되면 그것도 보고 대상입니다(같은 조 ②). 현금으로 주고받는다고 기록이 남지 않는 것이 아니니, <b>정식으로 증여 신고</b>하시거나 <b>차용증</b>을 쓰고 이자를 받는 방식(<a href="/column/30-source-of-funds-family-loan.html">칼럼 30</a>)을 검토하세요.</p>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 자녀의 <b>근로소득 원천징수영수증·종합소득세 신고서</b>(최근 10년)를 모아 두세요.</li>
<li>☐ 대출 상환에 쓴 돈의 <b>출금 계좌 흐름</b>을 정리하세요.</li>
<li>☐ 부모님이 보태 주셨다면 <b>증여일이 속하는 달 말일부터 3개월 안</b>에 신고하세요.</li>
<li>☐ 빌려준 돈이라면 <b>차용증·이자 지급 내역</b>을 남겨 두세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>대출 상환 내역서</td><td>상환일·상환액</td></tr>
<tr><td>자녀의 소득 자료·통장 내역</td><td>입증 가능 금액</td></tr>
<tr><td>부모님 이체 내역·차용증</td><td>증여·차입 구분</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">자녀가 대출을 한꺼번에 갚았다면</div><div class="t">출처 설명이 안 되면<br>증여 추정</div><div class="series">증여세 절세 series 22편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">하○○ 고객님</div><div class="say">아들이 대출 2억을<br>한 번에 갚았어요.<br><span class="mk">문제가 될까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">입증 못 한 금액이<br><span class="hl">기준 넘으면 추정</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">입증 자료 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">자금 출처로 인정되는 것</div><div class="h1" style="margin-top:8px">입증 자료</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">신고·과세된<br><span style="color:#1b5fa8">소득금액</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">신고된<br><span style="color:#1f8a57">상속·증여재산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">재산 처분대금·<br><span style="color:#c0392b">새 대출금</span></div></div>
</div>
{FT(3, True, '상증법 시행령 제34조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">자금출처 조사는<br>집을 살 때만<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">빚을 갚을 때</b>도<br>같은 증여추정이 적용돼요.</div>
{FT(4, True, '상증법 제45조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">대출 2억 상환, 입증 5천만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">추정 판단</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>미입증 금액</small><b style="color:#e0463c;font-size:54px">1.5억</b></div><div class="op">≥</div><div class="bx"><small>기준(20%와 2억 중 적은)</small><b style="font-size:54px">4천만</b></div></div>
<div class="total" style="top:610px"><small>판단</small><b>증여추정 대상</b><span>충분히 소명하면 제외</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">보태 준 돈이면<br><b style="color:#e0463c">증여 신고가 정답</b></div>
{FT(5, True, '상증법 시행령 제34조① 단서')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">현금으로 주면 모를까?</div><div class="h1" style="margin-top:8px">고액현금거래 보고</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">하루 1천만 원 이상<br><span style="color:#1b5fa8">현금 입출금</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">30일 안<br><span style="color:#1f8a57">금융정보분석원 보고</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">나눠서 거래해도<br><span style="color:#c0392b">의심되면 보고</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">정식 증여 신고·차용증이 안전해요!</div>
{FT(6, True, '특정금융정보법 제4조의2, 시행령 제8조의2')}</div>""",
CTA('자녀 대출을 도와주셨다면,', '<span class="hl">증여 신고</span> 확인!', '2026.12.25'),
]
