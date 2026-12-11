import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 287
SLUG = 'vat-bad-debt-tax-credit'
CAT = '부가가치세'
DATE = '2026-12-11'
TITLE = '거래처가 부도나 외상값을 못 받으셨다면, 부가세는 돌려받으세요 — 대손세액공제(대손금액 × 10/110), 파산·강제집행·부도 6개월·소멸시효 등 대손 사유, 확정신고 때 증빙 첨부, 공급일부터 10년 이내'
DESC = '부가세를 받아 신고·납부했는데 거래처의 파산·강제집행·부도 등으로 외상매출금을 받지 못하게 되면, 대손이 확정된 과세기간의 확정신고 때 대손금액(부가세 포함)의 10/110을 매출세액에서 빼는 대손세액공제를 받을 수 있습니다. 대손 사유는 소득세법·법인세법상 대손금 인정 사유를 따르며, 공급일부터 10년이 지난 날이 속하는 과세기간의 확정신고 기한까지 확정된 것만 해당합니다. 나중에 회수하면 다시 매출세액에 더합니다. 부가가치세법 제45조, 시행령 제87조, 법인세법 시행령 제19조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '부가가치세법 제45조, 시행령 제87조, 법인세법 시행령 제19조의2'
TAGS = ['대손세액공제', '부가세', '외상매출금', '거래처부도', '부가세환급', '부산세무사']
ALTS = ['대손세액공제 (표지)', '대손세액공제 (상담 질문)', '대손세액공제 (계산 방법)', '대손세액공제 (O·X 퀴즈)', '대손세액공제 (계산 사례)', '대손세액공제 (대손 사유)', '대손세액공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
물건을 납품하고 세금계산서를 발급하면 사장님은 그 부가세를 <b>먼저 신고·납부</b>합니다. 그런데 거래처가 부도가 나서 대금을 영영 못 받게 되면, 받지도 못한 돈의 부가세까지 낸 셈이 됩니다. 이럴 때 낸 부가세를 돌려받는 제도가 <b>대손세액공제</b>입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>거래처의 파산·강제집행·부도 등으로 외상값을 못 받게 되면 <b>대손금액(부가세 포함) × 10/110</b>을 매출세액에서 뺍니다.</li><li>대손이 <b>확정된 날이 속하는 과세기간의 확정신고</b> 때 대손세액공제 신고서와 <b>대손 사실 증명서류</b>를 함께 냅니다.</li><li>공급일부터 <b>10년</b>이 지난 날이 속하는 과세기간의 확정신고 기한까지 확정된 대손만 되고, 나중에 회수하면 그때 다시 납부합니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제45조, 시행령 제87조, 법인세법 시행령 제19조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"납품 대금 2,200만 원을 못 받았는데, 부가세 200만 원은 이미 냈어요. 방법이 없나요?"</div>

<h2>1. 계산 방법</h2>
<p>대손세액은 <b>대손금액 × 10/110</b>입니다(부가가치세법 제45조①). 대손금액은 부가세가 포함된 외상매출금 등이므로, 거기서 부가세 몫만큼 돌려받는 구조입니다.</p>
<div class="tbl"><table>
<tr><th>사례(가상)</th><th>금액</th></tr>
<tr><td>공급가액 2,000만 원 + 부가세 200만 원 = 외상매출금</td><td>2,200만 원</td></tr>
<tr><td>대손 확정 후 대손세액공제</td><td>2,200만 원 × 10/110 = <b>200만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>2. 어떤 경우에 대손으로 인정되나요?</h2>
<p>소득세법 시행령 제55조②, 법인세법 시행령 제19조의2①에 따라 <b>대손금으로 인정되는 경우</b>와, 회생계획인가에 따라 채권을 출자전환하는 경우입니다(부가세법 시행령 제87조①). 대표적인 사유(법인세법 시행령 기준)는 다음과 같습니다.</p>
<ul class="check">
<li>☐ 상법·어음법·수표법·민법에 따른 <b>소멸시효가 완성</b>된 외상매출금·어음·수표 등</li>
<li>☐ 회생계획인가 결정 또는 법원의 <b>면책결정</b>으로 회수불능이 확정된 채권</li>
<li>☐ 채무자의 <b>파산, 강제집행, 형의 집행, 사업의 폐지, 사망, 실종, 행방불명</b>으로 회수할 수 없는 채권</li>
<li>☐ <b>부도발생일부터 6개월 이상</b> 지난 수표·어음상 채권과 중소기업의 외상매출금(부도발생일 이전의 것, 채무자 재산에 저당권을 설정한 경우 제외)</li>
<li>☐ 중소기업의 외상매출금·미수금으로 <b>회수기일이 2년 이상</b> 지난 것(특수관계인 거래 제외)</li>
<li>☐ 회수기일이 6개월 이상 지난 채무자별 <b>30만 원 이하</b> 채권</li>
</ul>
<p class="small">※ "거래처가 연락이 안 된다"는 사정만으로는 부족하고, 위 사유를 <b>서류로 증명</b>해야 합니다. 사유별로 대손이 확정되는 시점이 다르니 신고 전에 꼭 확인해 주세요.</p>

<h2>3. 신고 방법과 기한</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>언제</td><td>대손이 확정된 날이 속하는 과세기간의 <b>확정신고</b> 때(예정신고 때는 안 됨)</td></tr>
<tr><td>무엇을</td><td>대손세액 공제(변제)신고서 + 대손 사실 증명서류(파산·면책 결정문, 부도 확인서 등)</td></tr>
<tr><td>기한 한도</td><td>공급일부터 10년이 지난 날이 속하는 과세기간의 확정신고 기한까지 확정된 대손</td></tr>
<tr><td>나중에 회수하면</td><td>회수한 날이 속하는 과세기간의 매출세액에 다시 더함</td></tr>
</table></div>

<h2>4. 반대로, 대금을 못 갚은 쪽은?</h2>
<p>공급자가 대손세액공제를 받으면, 공급받은 사업자(폐업 전)는 그 금액을 <b>자기 매입세액에서 빼야</b> 합니다. 빼지 않으면 세무서가 결정·경정합니다. 나중에 대금을 갚으면 갚은 과세기간에 다시 매입세액에 더할 수 있습니다(제45조③④).</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>세금계산서·거래명세서</td><td>공급일, 공급가액·부가세</td></tr>
<tr><td>미수금 내역(거래처 원장)</td><td>못 받은 금액, 회수기일</td></tr>
<tr><td>부도 확인서·파산/면책 결정문·강제집행 결과</td><td>대손 사유와 확정 시점</td></tr>
<tr><td>내용증명·소송 서류</td><td>회수 노력, 소멸시효 판단</td></tr>
</table></div>
<p>못 받은 외상값의 부가세는 사장님이 챙기지 않으면 돌려받을 수 없습니다. 대손 사유가 생기셨다면 다음 확정신고 전에 상의해 주세요. 법인세·소득세의 대손금 처리는 <a href="/column/86-bad-debt-deduction.html">칼럼 86</a>, 2기 부가세 확정신고는 <a href="/column/272-vat-second-half-final-return-2027.html">칼럼 272</a>를 참고해 주세요.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">거래처 부도로 못 받은 외상값</div><div class="t">부가세는<br>돌려받으세요</div><div class="series">부가세·기타 series 19편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">윤○○ 사장님</div><div class="say">못 받은 대금의<br><span class="mk">부가세까지</span><br>제가 냈어요</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">대손세액공제로<br><span class="hl">돌려받으세요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">계산 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게 받아요</div><div class="h1" style="margin-top:8px">대손세액공제</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">대손금액(부가세 포함)<br><span style="color:#c0392b">× 10/110</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">대손 확정 과세기간<br><span style="color:#1b5fa8">확정신고 때 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">대손 증명서류<br><span style="color:#1f8a57">신고서와 함께 제출</span></div></div>
</div>
{FT(3, True, '부가가치세법 제45조①②, 시행령 제87조④')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">거래처 연락이<br>끊기기만 해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">바로 공제?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 파산·부도 6개월 등<br><b style="font-weight:900">법에 정한 대손 사유</b>를 증명해야 해요.</div>
{FT(4, True, '부가가치세법 시행령 제87조①')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">외상 납품 대금 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">돌려받는 부가세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>대손금액</small><b style="color:#2fa36b">2,200만</b></div><div class="op">×</div><div class="bx"><small>공제 비율</small><b style="color:#ff5c8a">10/110</b></div></div>
<div class="total" style="top:610px"><small>대손세액공제</small><b>200만 원</b><span>나중에 회수하면 그때 다시 납부</span></div>
<img class="ch" src="ch/wink-thumb.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">기한</b><br>· 공급일부터 10년 지난<br>&nbsp;&nbsp;과세기간 확정신고까지</div>
{FT(5, True, '부가가치세법 제45조①, 시행령 제87조②')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이런 경우 인정돼요</div><div class="h1" style="margin-top:8px">대표 대손 사유</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">파산·강제집행·사망<br><span style="color:#1f8a57">회생·면책 결정</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">부도 후 6개월 경과<br><span style="color:#1b5fa8">어음·수표·중소기업 외상</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">소멸시효 완성<br><span style="color:#c0392b">중기 외상 회수기일 2년</span></div></div>
</div>
{FT(6, True, '법인세법 시행령 제19조의2①')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '확정신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">대손</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
