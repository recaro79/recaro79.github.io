import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 266
SLUG = 'corporate-tax-return-deadline-installment'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '12월 결산 법인 법인세 신고, 2027년 3월 31일까지 — 성실신고확인 법인은 4월 30일, 1천만 원 넘으면 분납(중소기업 2개월), 2026년 사업연도부터 성실신고 법인의 법인지방소득세는 5월 31일'
DESC = '내국법인은 사업연도 종료일이 속하는 달의 말일부터 3개월(성실신고확인서 제출 법인 4개월) 안에 법인세를 신고·납부합니다. 납부할 세액이 1천만 원을 넘으면 2천만 원 이하는 1천만 원 초과분, 2천만 원 초과는 50% 이하를 납부기한 후 1개월(중소기업 2개월) 안에 나눠 낼 수 있습니다. 법인지방소득세는 4개월이고, 2026년 1월 1일 이후 시작하는 사업연도부터 성실신고확인 법인은 5개월로 늘었습니다. 법인세법 제60조·제60조의2·제64조·제75조, 시행령 제101조, 지방세법 제103조의23 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제60조·제64조, 시행령 제101조, 지방세법 제103조의23'
TAGS = ['법인세신고', '법인세분납', '성실신고확인', '법인지방소득세', '3월31일', '부산세무사']
ALTS = ['법인세 신고·분납 (표지)', '법인세 신고·분납 (상담 질문)', '법인세 신고·분납 (신고기한)', '법인세 신고·분납 (O·X 퀴즈)', '법인세 신고·분납 (분납 계산)', '법인세 신고·분납 (준비 사항)', '법인세 신고·분납 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
12월 결산 법인 대표님들께 연말은 결산 준비, 3월은 법인세 신고의 달입니다. <b>"법인세는 언제까지 내야 하나요? 한 번에 내기 부담스러운데 나눠 낼 수 있나요?"</b>라는 질문을 많이 받습니다. 2026년 사업연도분부터 법인지방소득세 기한도 일부 바뀌었으니, 신고·납부 일정을 한눈에 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>12월 결산 법인의 2026년 사업연도 법인세는 <b>2027년 3월 31일</b>까지 신고·납부합니다. 성실신고확인서를 내는 법인은 <b>4월 30일</b>까지입니다.</li><li>납부할 세액이 <b>1천만 원을 넘으면</b> 일부를 납부기한 후 <b>1개월(중소기업 2개월)</b> 안에 나눠 낼 수 있습니다.</li><li>법인지방소득세는 <b>4월 30일</b>, 성실신고확인 법인은 2026년 사업연도부터 <b>5월 31일</b>까지입니다(100만 원 초과 시 분할납부 가능).</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제60조·제60조의2·제64조·제75조, 시행령 제101조, 지방세법 제103조의23 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 이익이 많이 나서 법인세가 3천만 원쯤 나올 것 같은데, 3월에 한 번에 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>조○○ 대표님(가칭)의 중소기업 법인(12월 결산, 성실신고확인 대상 아님)은 2026년 사업연도 <b>법인세 납부할 세액이 3,000만 원</b>(중간예납·원천징수세액을 뺀 금액)으로 예상됩니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 12월 결산 법인 신고·납부 일정(2026년 사업연도)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>일반 법인</th><th>성실신고확인 법인</th><th>근거</th></tr>
<tr><td>법인세 신고·납부</td><td><b>2027.3.31.(수)</b></td><td><b>2027.4.30.(금)</b></td><td>법인세법 제60조①</td></tr>
<tr><td>법인세 분납(중소기업)</td><td>2027.5.31.(월)</td><td>2027.6.30.(수)</td><td>제64조②</td></tr>
<tr><td>법인세 분납(중소기업 외)</td><td>2027.4.30.(금)</td><td>2027.5.31.(월)</td><td>제64조②</td></tr>
<tr><td>법인지방소득세 신고·납부</td><td>2027.4.30.(금)</td><td><b>2027.5.31.(월)</b> ← 이번에 늘어남</td><td>지방세법 제103조의23①</td></tr>
</table></div>
<p>성실신고확인 법인은 부동산임대업이 주업인 소규모 법인, 성실신고확인대상 개인사업자가 법인으로 전환한 지 3년 이내인 법인 등입니다(법인세법 제60조의2, <a href="/column/97-small-rental-corporation.html">칼럼 97</a>). 외부감사를 받는 법인은 제출하지 않을 수 있습니다. 성실신고확인서를 기한까지 내지 않으면 <b>산출세액의 5%와 수입금액의 0.02% 중 큰 금액</b>을 가산세로 냅니다(제75조).</p>
<p>법인지방소득세 성실신고 법인 5개월 기한은 <b>2026년 1월 1일 이후 시작하는 사업연도</b>분부터 적용됩니다(지방세법 부칙 2025.12.31. 제12조). 법인지방소득세는 납부할 세액이 <b>100만 원</b>을 넘으면 1개월(중소기업 2개월) 안에 분할납부할 수 있습니다(같은 조 제4항).</p>

<h2>2. 분납할 수 있는 금액</h2>
<div class="tbl"><table>
<tr><th>납부할 세액</th><th>분납할 수 있는 금액</th><th>조○○ 대표님(3,000만 원)</th></tr>
<tr><td>1천만 원 초과 2천만 원 이하</td><td>1천만 원을 넘는 금액</td><td>-</td></tr>
<tr><td>2천만 원 초과</td><td>세액의 50% 이하</td><td><b>3월 31일 1,500만 원 + 5월 31일 1,500만 원</b></td></tr>
</table></div>
<p>예를 들어 납부할 세액이 1,500만 원이면 1천만 원은 3월 31일까지, 500만 원은 분납기한까지 내면 됩니다. 분납은 신고서에 분납할 금액을 적어 신청하며, 기한 안에 내면 납부지연가산세가 붙지 않습니다.</p>
<p class="small">※ 금액은 python으로 계산·검산했고, 요일도 python으로 확인했습니다.</p>

<h2>3. 결산 전에 이렇게 준비하세요</h2>
<ul class="check">
<li>☐ <b>가지급금·가수금</b> 잔액과 인정이자를 정리했다(<a href="/column/10-provisional-payment-interest.html">칼럼 10</a>).</li>
<li>☐ 연구·인력개발비, 통합고용, 통합투자 <b>세액공제</b> 대상을 확인했다(<a href="/column/132-rnd-tax-credit-sme.html">칼럼 132</a>).</li>
<li>☐ 2026년 사업연도부터 오른 <b>법인세율(10~25%)</b>을 반영해 세액을 미리 추정했다(<a href="/column/144-corporate-tax-rate-2026.html">칼럼 144</a>).</li>
<li>☐ 세액이 크면 <b>분납 금액과 자금 계획</b>을 세워 두었다.</li>
</ul>
<p>결산은 12월 31일 전에 미리 점검해야 절세 방법이 많아집니다. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가결산 재무제표·계정별 원장</td><td>예상 세액</td></tr>
<tr><td>중간예납·원천징수 납부 내역</td><td>기납부세액</td></tr>
<tr><td>고용·투자·연구개발 자료</td><td>세액공제</td></tr>
<tr><td>대표자 가지급금·차입금 내역</td><td>세무조정</td></tr>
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
<div class="cv-txt"><div class="kick">12월 결산 법인</div><div class="t">법인세 3월 31일,<br>나눠 내도 돼요</div><div class="series">법인세 절세 series 13편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">조○○ 대표님</div><div class="say">법인세 <span class="mk">3천만 원</span>,<br>3월에 한 번에<br>내야 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">절반은<br><span class="hl">5월 31일까지</span>요</div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">일정 보기 →</div>
{FT(2, False)}</div>''',
# 3 일정
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026년 사업연도분</div><div class="h1" style="margin-top:8px">신고 기한</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">법인세<br><span style="color:#c0392b">2027.3.31.(수)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">성실신고확인 법인<br><span style="color:#1b5fa8">2027.4.30.(금)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">법인지방소득세<br><span style="color:#1f8a57">4.30. (성실 5.31.)</span></div></div>
</div>
{FT(3, True, '법인세법 제60조①, 지방세법 제103조의23①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">법인세 1,500만 원도<br>절반씩<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">나눠 낼 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 2천만 원 이하는<br><b style="font-weight:900">1천만 원 넘는 500만 원만</b> 분납돼요.</div>
{FT(4, True, '법인세법 시행령 제101조②')}</div>''',
# 5 분납 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">중소기업 · 납부할 세액 3,000만 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">분납 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>3.31. 납부</small><b style="color:#2fa36b">1,500만</b></div><div class="op">+</div><div class="bx"><small>5.31. 분납</small><b style="color:#ff5c8a">1,500만</b></div></div>
<div class="total" style="top:610px"><small>2천만 원 초과 → 50%까지</small><b>절반 분납</b><span>중소기업은 2개월, 그 외 1개월</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 1천만 원 이하는 분납 불가<br>· 지방소득세는 100만 원 초과 시</div>
{FT(5, True, '법인세법 제64조②, 시행령 제101조②')}</div>''',
# 6 준비
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">12월 31일 전에</div><div class="h1" style="margin-top:8px">결산 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">가지급금 정리<br><span style="color:#c0392b">인정이자 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세액공제 점검<br><span style="color:#1b5fa8">고용·투자·연구</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">성실신고 대상이면<br><span style="color:#1f8a57">미제출 가산세 5%</span></div></div>
</div>
{FT(6, True, '법인세법 제60조의2·제75조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '법인 결산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세액</span> 미리 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
