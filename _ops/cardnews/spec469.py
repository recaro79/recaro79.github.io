import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 469
SERIES = '31'
SLUG = 'gift-tax-credit-allocation-mother-father-aggregated-gift'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '어머니·아버지에게 받은 증여를 합산해 신고했는데 아버지가 돌아가셨다면 — 상속세에서 빼 주는 증여세는 아버지 몫만, 합산 세액을 증여액 비율로 나눠 계산합니다(서울고법 2026누3401)'
DESC = '직계존속과 그 배우자에게 받은 증여는 10년 합산해 증여세를 계산합니다(상증법 제47조②). 이후 한 분이 돌아가셔서 그분의 증여만 상속세 과세가액에 가산되면, 상속세에서 공제하는 증여세액(제28조①)은 합산 증여세 산출세액 전체가 아니라 전체 합산 증여재산가액 중 돌아가신 분의 증여재산가액이 차지하는 비율로 안분한 금액이라는 판결이 나왔습니다(서울고등법원 2026.10.8. 선고 2026누3401, 항소기각). 상속세 과세가액 5억 원 이하이면 공제하지 않습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제13조①·제28조·제47조②, 서울고등법원 2026누3401(1심 서울행정법원 2025구합52980)'
TAGS = ['상속세', '사전증여', '증여세액공제', '10년합산', '부모증여', '부산세무사']
ALTS = ['증여세액공제 안분 (표지)', '부모 증여 합산 문의 (상담 질문)', '합산 증여세 전부 공제 O·X 퀴즈', '계산 순서 (목록)', '증여세액공제 핵심 (숫자 타일)', '안분 계산 예시 (계산식)', '상속세 사전증여 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
어머니와 아버지에게 따로 증여를 받으면, 증여세는 <b>두 분을 한 사람으로 보아 10년 합산</b>해 계산합니다. 그런데 그 뒤 아버지가 돌아가시면 <b>아버지가 주신 재산만</b> 상속세에 다시 더해집니다. 이때 상속세에서 빼 주는 증여세를 얼마로 볼지에 대해 2026년 10월 서울고등법원 판결이 나왔습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속개시일 전 10년 안에 돌아가신 분이 상속인에게 준 증여재산은 상속세 과세가액에 더하고, 그 재산에 대한 <b>증여세 산출세액</b>을 상속세에서 빼 줍니다(상증법 제13조①1호, 제28조①).</li><li>어머니 증여와 합산해 낸 아버지 증여분의 세금에는 <b>어머니 증여분에 누진세율이 붙어 늘어난 부분</b>도 섞여 있습니다. 법원은 합산 산출세액을 <b>증여재산가액 비율로 나눠</b> 아버지 몫만 공제하는 것이 맞다고 보았습니다(서울고법 2026누3401).</li><li>상속세 과세가액이 <b>5억 원 이하</b>이면 증여세액공제를 하지 않습니다(제28조① 단서).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제13조·제28조·제47조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니께 1억, 아버지께 3억을 받아 두 번째 때 합산해서 증여세를 냈습니다. 아버지가 돌아가셔서 상속세를 신고하는데, 두 번째 낸 증여세 전부를 빼 주는 것 아닌가요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상속세 및 증여세법 제47조②</td><td>증여일 전 10년 안에 <b>동일인</b>에게 받은 증여재산을 합산. 증여자가 직계존속이면 <b>그 배우자도 동일인</b>으로 봄(어머니·아버지 증여 합산)</td></tr>
<tr><td>상속세 및 증여세법 제13조①1호</td><td>상속개시일 전 10년 안에 <b>피상속인이</b> 상속인에게 증여한 재산가액을 상속세 과세가액에 가산 — 살아 계신 어머니의 증여분은 가산하지 않음</td></tr>
<tr><td>상속세 및 증여세법 제28조①</td><td>가산한 증여재산에 대한 증여세액(<b>증여 당시의 그 증여재산에 대한 증여세 산출세액</b>)을 상속세 산출세액에서 공제. 부과제척기간 만료로 증여세가 부과되지 않은 경우, <b>상속세 과세가액 5억 원 이하</b>인 경우는 공제 안 함</td></tr>
<tr><td>상속세 및 증여세법 제28조②</td><td>공제액은 상속세 산출세액 × (가산한 증여재산 과세표준 ÷ 상속재산 과세표준) 한도</td></tr>
</table></div>

<h2>2. 법원은 이렇게 봤습니다</h2>
<div class="tbl"><table>
<tr><th>판결</th><th>내용</th></tr>
<tr><td>서울고등법원 2026누3401<br>(2026.10.8., 항소기각)<br>1심 서울행정법원 2025구합52980</td><td>어머니에게 받은 토지(1차)와 아버지(피상속인)에게 받은 아파트(2차)를 합산해 증여세를 낸 뒤 아버지가 사망한 사안.<br>원고는 "2차 합산 산출세액 − 1차 산출세액" 전부를 공제해야 한다고 주장했으나, 그러면 <b>1차 증여재산에 누진세율이 적용되어 늘어난 세액</b>까지 공제하게 되어 상속재산에 가산되지 않은 증여재산의 세액을 빼 주는 결과가 됨.<br>→ 합산 산출세액을 <b>전체 합산 증여재산가액 중 2차 증여재산가액이 차지하는 비율로 안분</b>하는 세무서 계산이 합리적</td></tr>
</table></div>
<p class="small">※ 고등법원 판결입니다. 상고 여부와 대법원 판단에 따라 달라질 수 있으니 신고 때 최신 판례를 함께 확인하시는 것이 좋습니다.</p>

<h2>3. 가상 사례로 보면</h2>
<p>성인 자녀가 2019년 어머니에게 1억 원, 2022년 아버지에게 3억 원을 증여받고(증여재산공제 5천만 원), 2026년 아버지가 돌아가신 경우입니다(상속세 과세가액 5억 원 초과 가정).</p>
<div class="tbl"><table>
<tr><th>단계</th><th>계산</th></tr>
<tr><td>1차(어머니) 증여세 산출세액</td><td>(1억 − 5천만) × 10% = <b>500만 원</b></td></tr>
<tr><td>2차(아버지) 합산 산출세액</td><td>(1억 + 3억 − 5천만) = 3억 5천만 → <b>6,000만 원</b></td></tr>
<tr><td>2차 때 실제 낸 산출세액</td><td>6,000만 − 500만(기납부) = 5,500만 원</td></tr>
<tr><td><b>상속세에서 공제(법원 방식)</b></td><td>6,000만 × 3억 ÷ 4억 = <b>4,500만 원</b></td></tr>
<tr><td>원고 주장 방식</td><td>5,500만 원</td></tr>
</table></div>
<p>차이 <b>1,000만 원</b>은 어머니 증여분에 누진세율이 붙어 늘어난 세금이라 아버지 상속세에서는 빼 주지 않는다는 것입니다. 어머니 증여분은 나중에 어머니 상속 때 그 기간 안이면 따로 가산·공제됩니다.</p>
<p class="small">※ 가상 사례입니다. 공제액은 제28조②의 한도 안에서 적용되고, 실제 계산은 상속인별 상속재산과 증여 시기에 따라 달라집니다(세율: 상증법 제26조·제56조).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>부모님 두 분 증여는 <b>증여세 계산에선 합산</b>되지만, <b>상속세 가산은 돌아가신 분 증여만</b> 합니다.</li>
<li>상속세 신고서의 증여세액공제는 <b>합산 산출세액 전체가 아니라 돌아가신 분 몫</b>으로 계산해야 나중에 가산세가 붙지 않습니다.</li>
<li>상속세 과세가액이 5억 원 이하이면 증여세액공제가 없습니다.</li>
<li>사전증여재산 가산 기본은 <a href="/column/15-prior-gift-inheritance-addition.html">칼럼 15</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 지난 10년 증여세 신고서 전부(증여자별 금액·산출세액)</li>
<li>☐ 증여자가 누구인지(아버지·어머니) 확인되는 계약서·이체 내역</li>
<li>☐ 상속재산 목록과 평가 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증여세 신고서·결정통지서</td><td>증여자별 증여재산가액, 합산 산출세액</td></tr>
<tr><td>상속재산 평가 자료</td><td>상속세 과세가액(5억 원 초과 여부)</td></tr>
<tr><td>가족관계증명서</td><td>상속인·수증자 관계</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#f2c4d9;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">엄마·아빠 증여 합산했다면</div><div class="t">상속세 공제는<br>아빠 몫만</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 고객님</div><div class="say">엄마 1억·아빠 3억,<br>합산해서 낸 증여세<br><span class="mk">전부 빼 주죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">아빠 몫만<br><span class="hl">비율로 나눠</span> 빼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">합산해서 낸 증여세는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">전부</span> 상속세에서<br>빼 준다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 엄마 몫 누진분은<br><b style="font-weight:900">빼 주지 않아요</b></div>
{FT(3, True, '서울고법 2026누3401')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">아빠가 돌아가시면</div><div class="h1" style="margin-top:8px">이 순서로 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">상속세에 더하는 것<br><span style="color:#1b5fa8">아빠 증여 3억만</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">빼 주는 증여세<br><span style="color:#1f8a57">합산세액 × 3/4</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">과세가액 5억 이하<br><span style="color:#b36b12">공제 없음</span></div></div>
</div>
{FT(4, True, '상증법 제13조①·제28조①')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">증여세액공제 핵심</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">증여 합산</div><div class="amt" style="font-size:50px">엄마+아빠</div></div>
 <div class="tile t-green"><div class="who">상속 가산</div><div class="amt" style="font-size:50px">아빠만</div></div>
 <div class="tile t-orange"><div class="who">가산 기간</div><div class="amt" style="font-size:50px">10년</div></div>
 <div class="tile t-violet"><div class="who">공제 안 됨</div><div class="amt" style="font-size:50px">5억 이하</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">증여재산가액 비율로 안분</div>
{FT(5, True, '상증법 제47조②·제28조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">엄마 1억 + 아빠 3억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마 빼 주나?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>합산 산출세액</small><b style="font-size:50px">6,000만</b></div><div class="op">×</div><div class="bx"><small>아빠 비율</small><b style="font-size:54px">3/4</b></div></div>
<div class="total" style="top:610px"><small>상속세에서 공제</small><b>4,500만 원</b><span>5,500만 원 아님 · 차이 1,000만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">증여세 신고서는<br><b style="color:#e0463c">증여자별로 보관!</b></div>
{FT(6, True, '상증법 제26조·제56조')}</div>""",
CTA('부모님께 증여받은 적 있다면,', '<span class="hl">증여자별 신고서</span>부터 챙겨요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
