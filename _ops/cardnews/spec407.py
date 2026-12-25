import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 407
SLUG = 'vat-preliminary-notice-vs-preliminary-return'
CAT = '부가가치세'
DATE = '2026-12-25'
TITLE = '4월·10월에 오는 부가세 고지서, 꼭 그대로 내야 할까요 — 개인사업자는 직전 6개월 납부세액의 50%가 고지(50만 원 미만은 없음), 매출이 3분의 1 아래로 줄었다면 예정신고로 바꿔 실제만큼만 낼 수 있습니다'
DESC = '부가가치세법 제48조제3항과 시행령 제90조에 따라 개인사업자와 직전 과세기간 공급가액 1억 5천만 원 미만 법인은 예정신고 대신 직전 과세기간 납부세액의 50%를 고지받아 4월 25일·10월 25일까지 냅니다. 징수할 금액이 50만 원 미만이거나 간이과세자에서 일반과세자로 바뀐 경우 등은 고지하지 않습니다. 휴업·사업 부진으로 예정신고기간 공급가액이나 납부세액이 직전 과세기간의 3분의 1에 미달하거나 조기환급을 받으려는 사업자는 예정신고를 해 실제 납부세액을 낼 수 있습니다(같은 조 제4항, 시행령 제90조제6항). 2026-12-25 현행 법령 기준.'
OGDESC = '부가가치세법 제48조제1항~제4항, 시행령 제90조제4항·제6항'
TAGS = ['부가세예정고지', '부가세예정신고', '개인사업자', '부가가치세', '사업부진', '부산세무사']
ALTS = ['부가세 예정고지 (표지)', '부가세 예정고지 (상담 질문)', '부가세 예정고지 (고지 대상)', '부가세 예정고지 (O·X 퀴즈)', '부가세 예정고지 (계산 예시)', '부가세 예정고지 (예정신고 선택)', '부가세 예정고지 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
개인사업자 사장님께는 4월과 10월에 <b>부가가치세 고지서</b>가 옵니다. 직접 신고하지 않아도 세무서가 <b>지난 6개월 세금의 절반</b>을 미리 걷는 것인데, 올해 장사가 갑자기 안 됐다면 실제보다 많이 내는 셈이 됩니다. 이런 경우 <b>예정신고</b>를 해서 실제 실적만큼만 낼 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>개인사업자</b>와 직전 과세기간 공급가액 <b>1억 5천만 원 미만 법인</b>은 직전 과세기간 납부세액의 <b>50%</b>를 고지받아 <b>4월 25일·10월 25일</b>까지 냅니다.</li><li>고지할 금액이 <b>50만 원 미만</b>이거나 간이과세자에서 일반과세자로 바뀐 경우 등은 고지하지 않습니다.</li><li>휴업·사업 부진으로 예정신고기간 공급가액(또는 납부세액)이 직전 과세기간의 <b>3분의 1 미만</b>이거나 <b>조기환급</b>을 받으려면, <b>예정신고</b>로 실제 세액을 낼 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제48조제1항~제4항, 시행령 제90조제4항·제6항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년 하반기에 부가세를 800만 원 냈는데, 올해 1~3월엔 공사 때문에 가게를 거의 못 열었습니다. 4월 고지서가 400만 원 나올 것 같은데 그대로 내야 하나요?"</div>

<h2>1. 예정고지란?</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상</td><td><b>개인사업자</b>(일반과세자) + 직전 과세기간 공급가액 <b>1억 5천만 원 미만 법인</b></td><td>부가세법 제48조③, 시행령 제90조④</td></tr>
<tr><td>고지 금액</td><td>직전 과세기간 납부세액(공제·경감세액 등 반영)의 <b>50%</b>(1천 원 미만 버림)</td><td>제48조③ 본문</td></tr>
<tr><td>납부 기한</td><td>예정신고기간이 끝난 후 <b>25일까지</b>(1기 4월 25일, 2기 10월 25일)</td><td>제48조①③</td></tr>
<tr><td>고지하지 않는 경우</td><td>① 징수할 금액 <b>50만 원 미만</b> ② 과세기간 개시일 현재 간이과세자에서 일반과세자로 변경 ③ 재난 등으로 납부할 수 없다고 인정되는 경우</td><td>제48조③ 단서</td></tr>
</table></div>

<h2>2. 예정신고로 바꿀 수 있는 경우</h2>
<ul>
<li>휴업 또는 사업 부진 등으로 각 예정신고기간의 <b>공급가액 또는 납부세액</b>이 직전 과세기간의 <b>3분의 1에 미달</b>하는 사업자(시행령 제90조⑥1호)</li>
<li>예정신고기간분에 대해 <b>조기환급</b>을 받으려는 사업자(같은 항 2호) — 시설투자 등으로 환급이 생기는 경우</li>
</ul>
<p>이 경우 <b>예정신고</b>를 하고 실제 예정신고기간 납부세액을 내면, 세무서의 고지 결정은 <b>없었던 것</b>으로 봅니다(부가세법 제48조④).</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>직전 과세기간(작년 7~12월) 납부세액이 <b>800만 원</b>, 직전 과세기간 공급가액이 <b>1억 2,000만 원</b>이었는데, 올해 1~3월 공급가액이 <b>3,000만 원</b>(실제 납부세액 150만 원)으로 줄었다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>예정고지 금액(800만 × 50%)</td><td>400만 원</td></tr>
<tr><td>3분의 1 기준(1억 2,000만 ÷ 3)</td><td>4,000만 원 → 3,000만 원은 <b>미달</b></td></tr>
<tr><td>예정신고 선택 시 납부</td><td><b>150만 원</b></td></tr>
<tr><td>4월에 덜 내는 금액</td><td><b>250만 원</b>(7월 확정신고 때 정산)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 예정고지로 냈더라도 7월(또는 1월) 확정신고 때 6개월 실적으로 정산되므로 세금 총액이 달라지는 것은 아니고, <b>먼저 내는 부담</b>이 줄어드는 것입니다. 확정신고는 <a href="/column/272-vat-second-half-final-return-2027.html">칼럼 272</a>를 보세요.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 3월·9월 말에 <b>분기 매출(공급가액)</b>을 정리해 직전 6개월의 3분의 1과 비교하세요.</li>
<li>☐ 3분의 1 미만이면 <b>4월 25일·10월 25일까지 예정신고</b>를 하세요.</li>
<li>☐ 큰 시설투자로 환급이 예상되면 <b>조기환급 예정신고</b>를 검토하세요.</li>
<li>☐ 카드 매출 세액공제(1.3%) 등은 <a href="/column/247-card-sales-vat-credit-1-3-percent.html">칼럼 247</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>예정고지 납부고지서</td><td>고지 금액</td></tr>
<tr><td>분기 매출·매입 자료(카드·세금계산서)</td><td>공급가액·납부세액</td></tr>
<tr><td>직전 확정신고서</td><td>직전 과세기간 공급가액·납부세액</td></tr>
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
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">4월·10월 부가세 고지서</div><div class="t">매출이 줄었다면<br>예정신고로 덜 내요</div><div class="series">부가세·기타 series 33편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 사장님</div><div class="say">1~3월 장사를 거의 못 했는데<br>고지서가 400만 원이에요.<br><span class="mk">그대로 내야 하나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">3분의 1 미만이면<br><span class="hl">예정신고</span> 가능해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">고지 대상 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">부가세 예정고지</div><div class="h1" style="margin-top:8px">이렇게 나와요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">개인사업자·<br><span style="color:#1b5fa8">소규모 법인(1.5억 미만)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">직전 6개월 납부세액<br><span style="color:#c0392b">50% 고지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">50만 원 미만이면<br><span style="color:#1f8a57">고지 없음</span></div></div>
</div>
{FT(3, True, '부가세법 제48조③, 시행령 제90조④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">예정고지 세금은<br>매출이 줄어도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 내야 한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 3분의 1 미만이면<br><b style="font-weight:900">예정신고로 실제만큼</b> 내요.</div>
{FT(4, True, '부가세법 제48조④, 시행령 제90조⑥')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">직전 납부 800만, 이번 분기 실제 150만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">4월 납부액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>예정고지</small><b style="font-size:54px">400만</b></div><div class="op">vs</div><div class="bx"><small>예정신고</small><b style="color:#2fa36b;font-size:54px">150만</b></div></div>
<div class="total" style="top:610px"><small>4월에 덜 내는 금액</small><b>250만 원</b><span>확정신고 때 6개월분 정산</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">총 세금이 아니라<br><b style="color:#e0463c">먼저 내는 부담</b>이 줄어요</div>
{FT(5, True, '부가세법 제48조③④')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이럴 때</div><div class="h1" style="margin-top:8px">예정신고 선택</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">공급가액·납부세액<br><span style="color:#1b5fa8">직전의 1/3 미만</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">시설투자 등<br><span style="color:#1f8a57">조기환급 받을 때</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기한<br><span style="color:#c0392b">4월·10월 25일</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">3월·9월 말에 매출을 꼭 점검하세요!</div>
{FT(6, True, '부가세법 시행령 제90조⑥')}</div>""",
CTA('부가세 고지서가 부담되신다면,', '<span class="hl">예정신고</span> 검토!', '2026.12.25'),
]
