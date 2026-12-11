import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 303
SLUG = 'income-tax-late-filing-penalty-relief'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '5월 종합소득세 신고를 놓치셨다면 하루라도 빨리 — 무신고가산세 20%(복식부기의무자는 수입금액 0.07%와 비교), 기한 후 신고 1개월 안 50%·3개월 안 30%·6개월 안 20% 감면, 납부지연가산세 하루 0.022%'
DESC = '종합소득세 신고기한(5월 31일)을 놓치면 무신고가산세(납부할 세액의 20%, 부정행위 40%, 복식부기의무자는 수입금액의 0.07%와 비교해 큰 금액)와 납부지연가산세(하루 10만분의 22)가 붙습니다. 세무서가 결정하기 전에 스스로 기한 후 신고를 하면 무신고가산세를 1개월 안 50%, 3개월 안 30%, 6개월 안 20% 깎아 줍니다. 국세기본법 제47조의2·제47조의4·제48조, 시행령 제27조의4 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '국세기본법 제45조의3·제47조의2·제47조의4·제48조'
TAGS = ['기한후신고', '무신고가산세', '가산세감면', '납부지연가산세', '종합소득세', '부산세무사']
ALTS = ['종소세 기한 후 신고 (표지)', '종소세 기한 후 신고 (상담 질문)', '종소세 기한 후 신고 (가산세)', '종소세 기한 후 신고 (O·X 퀴즈)', '종소세 기한 후 신고 (감면율)', '종소세 기한 후 신고 (계산)', '종소세 기한 후 신고 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
바쁜 일정에 <b>5월 종합소득세 신고를 깜빡하셨다는</b> 분들이 계십니다. <b>"이미 늦었으니 세무서 연락이 올 때까지 기다려야 하나요?"</b> 그렇지 않습니다. 기한이 지나도 <b>스스로 기한 후 신고</b>를 하면 가산세를 크게 줄일 수 있고, 빠를수록 감면이 큽니다. 오늘은 기한 후 신고와 가산세를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>신고를 안 하면 <b>무신고가산세 20%</b>(부정행위 40%), 복식부기의무자는 <b>수입금액의 0.07%</b>와 비교해 큰 금액입니다.</li><li>세무서가 결정하기 전에 <b>기한 후 신고</b>를 하면 무신고가산세를 <b>1개월 안 50%, 3개월 안 30%, 6개월 안 20%</b> 감면합니다.</li><li>늦게 낸 세금에는 <b>하루 0.022%</b>(10만분의 22)의 납부지연가산세가 붙으므로 신고와 납부를 함께 서두르세요.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제45조의3·제47조의2·제47조의4·제48조②, 같은 법 시행령 제27조의4 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"5월에 신고를 못 했습니다. 지금이라도 하면 가산세가 얼마나 나오나요?"</div>

<h2>1. 신고를 안 하면 붙는 가산세</h2>
<div class="tbl"><table>
<tr><th>가산세</th><th>계산</th><th>근거</th></tr>
<tr><td>무신고가산세(일반)</td><td>무신고납부세액 × <b>20%</b></td><td>제47조의2①2호</td></tr>
<tr><td>무신고가산세(부정행위)</td><td>무신고납부세액 × <b>40%</b>(역외거래 60%)</td><td>제47조의2①1호</td></tr>
<tr><td>복식부기의무자</td><td>위 금액과 <b>수입금액 × 0.07%</b>(부정행위 0.14%) 중 큰 금액</td><td>제47조의2②1호</td></tr>
<tr><td>납부지연가산세</td><td>미납세액 × 법정납부기한 다음 날부터 납부일 전날까지 일수 × <b>10만분의 22</b></td><td>제47조의4①1호, 시행령 제27조의4①</td></tr>
</table></div>

<h2>2. 기한 후 신고 감면율</h2>
<div class="tbl"><table>
<tr><th>법정신고기한이 지난 뒤</th><th>무신고가산세 감면</th></tr>
<tr><td>1개월 이내</td><td><b>50%</b></td></tr>
<tr><td>1개월 초과 3개월 이내</td><td><b>30%</b></td></tr>
<tr><td>3개월 초과 6개월 이내</td><td><b>20%</b></td></tr>
<tr><td>6개월 초과</td><td>감면 없음</td></tr>
</table></div>
<p class="small">※ 국세기본법 제48조②2호. 세무서가 과세표준과 세액을 결정할 것을 미리 알고 신고한 경우는 감면되지 않습니다. 납부지연가산세는 이 감면 대상이 아닙니다.</p>

<h2>3. 얼마나 차이 날까요 — 계산 예시</h2>
<p>간편장부대상자인 이○○ 사장님(가칭)이 2026년 귀속 종합소득세(납부할 세액 <b>300만 원</b>)를 법정신고기한 <b>2027년 5월 31일</b>까지 신고하지 못한 경우입니다(부정행위 없음).</p>
<div class="tbl"><table>
<tr><th>기한 후 신고·납부일</th><th>무신고가산세(감면 후)</th><th>납부지연가산세</th><th>총 납부액</th></tr>
<tr><td>2027.6.20.(1개월 안)</td><td>60만 × 50% = 300,000원</td><td>19일 → 12,540원</td><td><b>3,312,540원</b></td></tr>
<tr><td>2027.8.20.(3개월 안)</td><td>60만 × 70% = 420,000원</td><td>80일 → 52,800원</td><td>3,472,800원</td></tr>
<tr><td>2027.11.20.(6개월 안)</td><td>60만 × 80% = 480,000원</td><td>172일 → 113,520원</td><td>3,593,520원</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 지방소득세와 그 가산세는 따로 계산됩니다.</p>

<h2>4. 기한 후 신고, 이렇게 하세요</h2>
<ul class="check">
<li>☐ 세무서가 <b>결정·통지하기 전에</b> 기한 후 신고서를 제출했다(국세기본법 제45조의3).</li>
<li>☐ 신고와 함께 세금도 <b>바로 납부</b>했다(납부지연가산세는 하루 단위로 늘어납니다).</li>
<li>☐ 장부·증빙을 정리해 <b>필요경비와 공제</b>를 빠짐없이 넣었다(<a href="/column/283-business-income-tax-calculation-steps.html">칼럼 283</a>).</li>
<li>☐ 환급받을 세금이 있다면 기한 후 신고로 <b>환급</b>도 받을 수 있다는 점을 확인했다.</li>
<li>☐ 가산세 전체 구조(<a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>)와 적게 신고했을 때의 수정신고 감면(<a href="/column/222-amended-return-penalty-reduction.html">칼럼 222</a>)도 함께 확인했다.</li>
</ul>
<p>신고를 놓쳤을 때 가장 좋은 방법은 "지금 바로" 신고하는 것입니다. 자료가 정리되지 않았더라도 편하게 연락 주시면 빠르게 도와드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매출 자료(카드·현금영수증·세금계산서)</td><td>총수입금액</td></tr>
<tr><td>경비 증빙·인건비 자료</td><td>필요경비</td></tr>
<tr><td>홈택스 신고 안내문·중간예납 납부 내역</td><td>신고 유형·기납부세액</td></tr>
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
<img class="ch" src="ch/wow-calc-sweat.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">종합소득세 기한 후 신고</div><div class="t">신고를 놓쳤다면<br>지금 바로!</div><div class="series">종합소득세 절세 series 34편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">이○○ 사장님</div><div class="say">5월 신고를 못 했어요.<br>세무서 연락을<br><span class="mk">기다려야</span> 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">지금 신고하면<br>가산세 <span class="hl">최대 50% 감면</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">가산세 보기 →</div>
{FT(2, False)}</div>''',
# 3 가산세
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">신고를 안 하면</div><div class="h1" style="margin-top:8px">붙는 가산세</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">무신고가산세<br><span style="color:#c0392b">세액의 20%(부정 40%)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">복식부기의무자<br><span style="color:#1b5fa8">수입금액 0.07%와 비교</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">납부지연가산세<br><span style="color:#1f8a57">하루 0.022%</span></div></div>
</div>
{FT(3, True, '국세기본법 제47조의2·제47조의4, 시행령 제27조의4')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">기한이 지났으니<br>세무서 연락을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">기다린다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 결정 전에 <b style="font-weight:900">스스로 신고</b>해야<br>가산세가 감면돼요.</div>
{FT(4, True, '국세기본법 제45조의3·제48조②2호')}</div>''',
# 5 감면율
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">빠를수록 크게</div><div class="h1" style="margin-top:8px">무신고가산세 감면</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">50</div><div class="tx">기한 후 1개월 안<br><span style="color:#1f8a57">50% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">30</div><div class="tx">3개월 안<br><span style="color:#1b5fa8">30% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">20</div><div class="tx">6개월 안<br><span style="color:#c0392b">20% 감면</span></div></div>
</div>
{FT(5, True, '국세기본법 제48조②2호')}</div>''',
# 6 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">세액 300만 원 · 5.31. 기한 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">언제 내느냐</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>6.20. 신고</small><b style="color:#2fa36b;font-size:60px">331만</b></div><div class="op">vs</div><div class="bx"><small>11.20. 신고</small><b style="color:#ff5c8a;font-size:60px">359만</b></div></div>
<div class="total" style="top:610px"><small>가산세 포함 총 납부액</small><b>약 28만 원 차이</b><span>6개월 넘으면 감면 없음</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">무신고가산세</b><br>60만 원에서<br>50%·20% 감면</div>
{FT(6, True, '국세기본법 제47조의2·제47조의4·제48조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '늦었다면 지금').replace('<span class="hl">기한</span> 확인!', '<span class="hl">바로</span> 신고!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
