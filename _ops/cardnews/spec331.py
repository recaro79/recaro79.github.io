import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 331
SLUG = 'vat-card-credit-deemed-input-extended'
CAT = '부가가치세'
DATE = '2026-12-25'
TITLE = '가게 사장님 부가세 혜택 두 가지, 연장 확정 — 카드·현금영수증 매출 1.3% 세액공제(연 1천만 원)는 2027년 말까지, 음식점 의제매입 9/109(과세표준 2억 원 이하)는 2028년 말까지'
DESC = '2026년 12월 22일 공포된 부가가치세법 개정(법률 제22149호)으로 신용카드매출전표 등 발행세액공제의 우대 공제율 1.3%·연간 한도 1천만 원 적용 기한이 2026년 12월 31일에서 2027년 12월 31일로 1년 연장되고(제46조①3호), 음식점을 경영하는 개인사업자 중 과세표준 2억 원 이하인 경우의 의제매입세액 공제율 109분의 9 적용 기한이 2028년 12월 31일까지로 정해졌습니다(제42조①). 2026-12-25 현행·공포 법령 기준.'
OGDESC = '부가가치세법 제42조①·제46조①3호(2027.1.1. 시행), 법률 제22149호'
TAGS = ['부가가치세', '신용카드매출세액공제', '의제매입세액공제', '음식점', '2027세법개정', '부산세무사']
ALTS = ['부가세 혜택 연장 (표지)', '부가세 혜택 연장 (상담 질문)', '부가세 혜택 연장 (무엇이 연장됐나)', '부가세 혜택 연장 (O·X 퀴즈)', '부가세 혜택 연장 (계산 예시)', '부가세 혜택 연장 (챙길 것)', '부가세 혜택 연장 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이면 "내년부터 부가세 공제가 줄어든다던데요?" 하는 걱정을 많이 들었습니다. 카드·현금영수증 매출에 대한 <b>1.3% 세액공제</b>와 음식점 <b>의제매입 9/109</b> 우대율이 모두 2026년 말이 기한이었기 때문입니다. <b>2026년 12월 22일 개정 부가가치세법이 공포</b>되어 두 혜택 모두 <b>연장이 확정</b>됐습니다. 지난 칼럼(<a href="/column/247-card-sales-vat-credit-1-3-percent.html">칼럼 247</a>·<a href="/column/237-restaurant-deemed-input-tax-credit.html">칼럼 237</a>)에서 "국회 통과·공포 전"으로 안내드린 내용이 확정된 것입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>신용카드 등 발행세액공제</b>: 공제율 <b>1.3%</b>·연간 한도 <b>1천만 원</b>이 <b>2027년 12월 31일</b>까지 1년 연장(그 뒤는 1%·500만 원).</li><li><b>음식점 개인사업자 의제매입세액공제</b>: 과세표준 2억 원 이하이면 <b>109분의 9</b>를 <b>2028년 12월 31일</b>까지 적용(그 밖의 개인 음식점 108분의 8).</li><li>공제 대상·한도 등 나머지 요건은 그대로입니다. 직전 연도 공급가액 10억 원을 넘는 개인사업자와 법인은 카드 발행세액공제 대상이 아닙니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제42조①·제46조①, 법률 제22149호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 현행·공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"카드 매출 세액공제가 내년부터 1%로 줄어든다고 들었는데, 맞나요?"</div>

<h2>1. 무엇이 연장됐나요</h2>
<div class="tbl"><table>
<tr><th>혜택</th><th>개정 전 기한</th><th>개정 후</th><th>기한 후</th></tr>
<tr><td>카드·현금영수증 등 발행세액공제 1.3%, 연 1천만 원 한도</td><td>2026.12.31.</td><td><b>2027.12.31.</b>까지</td><td>1%, 연 500만 원</td></tr>
<tr><td>음식점 개인사업자 의제매입 109분의 9(과세표준 2억 원 이하)</td><td>2026.12.31.</td><td><b>2028.12.31.</b>까지</td><td>108분의 8</td></tr>
</table></div>
<p class="small">※ 의제매입세액공제율 표(제42조①): 과세유흥장소 102분의 2, 그 밖의 음식점 개인사업자 108분의 8(과세표준 2억 원 이하 2028년 말까지 109분의 9), 법인 음식점 106분의 6, 과자점·도정·제분·떡방앗간 개인 106분의 6, 그 밖의 제조업 중소기업·개인 104분의 4. 의제매입세액 공제 한도(과세표준의 일정 비율)는 시행령에서 정하며 이번 법률 개정 대상이 아닙니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>공제액</th></tr>
<tr><td>2027년 카드·현금영수증 매출(부가세 포함) 3억 원</td><td>3억 × 1.3%</td><td><b>390만 원</b></td></tr>
<tr><td>(연장이 안 됐다면)</td><td>3억 × 1%</td><td>300만 원</td></tr>
<tr><td>음식점 한 과세기간 면세 식재료 매입 5천만 원(과세표준 2억 원 이하)</td><td>5천만 × 9/109</td><td><b>약 412만 8천 원</b></td></tr>
<tr><td>(108분의 8이었다면)</td><td>5천만 × 8/108</td><td>약 370만 4천 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 의제매입세액은 공제 한도 안에서만 인정되고, 카드 발행세액공제는 납부할 세액을 한도로 합니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 카드 발행세액공제 대상인지 확인: 직전 연도 공급가액 <b>10억 원 이하 개인사업자</b>(<a href="/column/247-card-sales-vat-credit-1-3-percent.html">칼럼 247</a>).</li>
<li>☐ 의제매입: 면세 농·축·수산물 매입은 <b>계산서·신용카드 영수증</b> 등 증빙을 받아 두고, 부가세 신고 때 매입처별 계산서합계표 등을 함께 내세요.</li>
<li>☐ 2026년 2기 확정신고(2027년 1월 25일까지)에서도 지금 공제율을 그대로 적용합니다(<a href="/column/272-vat-second-half-final-return-2027.html">칼럼 272</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>카드·현금영수증 매출 집계</td><td>발행금액</td></tr>
<tr><td>면세 식재료 매입 계산서·카드 영수증</td><td>의제매입 대상 금액</td></tr>
<tr><td>직전 연도 부가세 신고서</td><td>공급가액·과세표준</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가게 사장님 부가세 혜택</div><div class="t">두 가지<br>연장 확정</div><div class="series">부가세·기타 series 29편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 사장님</div><div class="say">카드 매출 공제가<br>내년부터 <span class="mk">1%</span>로<br>준다던데요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 말까지<br><span class="hl">1.3% 그대로</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">무엇이 연장? →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026.12.22. 공포</div><div class="h1" style="margin-top:8px">연장된 혜택</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">카드 매출 세액공제<br><span style="color:#1f8a57">1.3%·1천만 원, 2027년 말</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">음식점 의제매입<br><span style="color:#1b5fa8">9/109, 2028년 말</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">나머지 요건<br><span style="color:#c0392b">변동 없음</span></div></div>
</div>
{FT(3, True, '부가세법 제42조①·제46조①')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">매출 15억 원 법인도<br>카드 매출 1.3%<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제를 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 법인과 직전 연도 공급가액<br><b style="font-weight:900">10억 원 초과</b> 개인은 대상이 아니에요.</div>
{FT(4, True, '부가세법 제46조①')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2027년 카드 매출 3억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1.3% 연장</small><b style="color:#2fa36b;font-size:58px">390만</b></div><div class="op">vs</div><div class="bx"><small>1%였다면</small><b style="color:#ff5c8a;font-size:58px">300만</b></div></div>
<div class="total" style="top:610px"><small>연장 효과</small><b>90만 원</b><span>납부세액 한도 안에서 공제</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">의제매입 9/109</b>도<br>2028년까지예요</div>
{FT(5, True, '부가세법 제46조①3호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">신고 때</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">대상 확인<br><span style="color:#1f8a57">공급가액 10억 원 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">식재료 증빙<br><span style="color:#1b5fa8">계산서·카드 영수증</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2기 확정신고<br><span style="color:#c0392b">2027.1.25.까지</span></div></div>
</div>
{FT(6, True, '부가세법 제42조②·제46조')}</div>''',
CTA('부가세 신고 준비는', '<span class="hl">증빙</span>부터 챙기세요!', '2026.12.25'),
]
