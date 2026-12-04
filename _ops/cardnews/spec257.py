import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 257
SLUG = 'tax-penalty-basics-nonfiling-underreporting'
CAT = '국세기본법·기타'
DATE = '2026-12-04'
TITLE = '세금 신고를 안 하거나 적게 하면 가산세가 얼마나 붙을까요 — 무신고 20%(부정 40%), 과소신고 10%, 납부지연은 하루 0.022%, 고지 후 안 내면 3% 더'
DESC = '법정신고기한까지 신고하지 않으면 납부할 세액의 20%(부정행위 40%, 역외 60%), 적게 신고하면 그 부족분의 10%(부정행위 40%)가 신고 관련 가산세입니다. 여기에 법정납부기한 다음 날부터 납부일(고지일)까지 하루 10만분의 22의 납부지연가산세가 붙고, 고지된 세금을 지정납부기한까지 내지 않으면 3%와 월 1만분의 67이 더해집니다(고지서별 150만 원 미만은 월 단위 가산 제외). 국세기본법 제47조의2·제47조의3·제47조의4, 같은 법 시행령 제27조의4 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '국세기본법 제47조의2·제47조의3·제47조의4, 시행령 제27조의4'
TAGS = ['가산세', '무신고가산세', '과소신고가산세', '납부지연가산세', '국세기본법', '부산세무사']
ALTS = ['가산세 기본 (표지)', '가산세 기본 (상담 질문)', '가산세 기본 (세 가지 가산세)', '가산세 기본 (O·X 퀴즈)', '가산세 기본 (계산)', '가산세 기본 (줄이는 방법)', '가산세 기본 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"신고를 깜빡했는데 벌금이 얼마나 나오나요?" 세금을 늦게 신고하거나 적게 신고했을 때 붙는 것이 <b>가산세</b>입니다. 가산세는 크게 <b>① 신고를 안 한 것(무신고)</b>, <b>② 적게 한 것(과소신고)</b>, <b>③ 늦게 낸 것(납부지연)</b> 세 가지로 나뉩니다. 오늘은 세 가지가 어떻게 계산되는지, 줄이는 방법은 무엇인지 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>무신고가산세</b>: 납부할 세액의 <b>20%</b>(부정행위 <b>40%</b>). 복식부기의무자·법인은 수입금액의 0.07%(부정 0.14%)와 비교해 큰 금액.</li><li><b>과소신고가산세</b>: 적게 신고한 세액의 <b>10%</b>(부정행위 부분 <b>40%</b>).</li><li><b>납부지연가산세</b>: 덜 낸 세액 × 기간 × <b>하루 0.022%</b>. 고지 후 지정납부기한까지 안 내면 <b>3%</b>와 월 0.67%가 더 붙습니다(고지서별 150만 원 미만은 월 단위 가산 제외).</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제47조의2·제47조의3·제47조의4, 시행령 제27조의4 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 5월 종합소득세 신고를 못 했는데, 지금 신고하면 가산세가 얼마나 붙나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>프리랜서 정○○ 님(가칭)은 올해 5월 종합소득세 신고를 하지 못하셨습니다. 계산해 보니 납부할 세액이 <b>1,000만 원</b>이고, 법정납부기한 다음 날부터 <b>180일</b>이 지나 세무서 고지를 받게 되었다고 가정해 보겠습니다(부정행위는 없음).</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 세 가지 가산세</h2>
<div class="tbl"><table>
<tr><th>가산세</th><th>계산</th><th>근거</th></tr>
<tr><td>무신고</td><td>무신고납부세액 × <b>20%</b>(부정행위 40%, 역외거래 부정 60%). 복식부기의무자·법인은 수입금액 × 0.07%(부정 0.14%)와 비교해 큰 금액</td><td>국세기본법 제47조의2</td></tr>
<tr><td>과소신고·초과환급신고</td><td>과소신고납부세액등 × <b>10%</b>(부정행위 부분 40%)</td><td>제47조의3</td></tr>
<tr><td>납부지연(고지 전)</td><td>미납·과소납부세액 × 법정납부기한 다음 날부터 납부일(고지일) 전날까지 일수 × <b>10만분의 22</b></td><td>제47조의4제1항제1호, 시행령 제27조의4제1항</td></tr>
<tr><td>납부지연(고지 후)</td><td>지정납부기한까지 안 낸 세액 × <b>3%</b>, 이후 경과 개월 수 × <b>월 1만분의 67</b>(최대 5년, 고지서별·세목별 150만 원 미만은 월 단위 가산 제외)</td><td>제47조의4제1항제1호의2·제3호, 제7항·제8항</td></tr>
</table></div>
<p>신고 관련 가산세(무신고·과소신고)와 납부지연가산세는 <b>따로 계산해 더합니다.</b></p>

<h2>2. 정○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>무신고(원)</th><th>참고: 신고는 했지만 적게 한 경우(원)</th></tr>
<tr><td>본세</td><td>10,000,000</td><td>10,000,000(부족분)</td></tr>
<tr><td>신고 관련 가산세</td><td>2,000,000(20%)</td><td>1,000,000(10%)</td></tr>
<tr><td>납부지연가산세(180일 × 0.022%)</td><td>396,000</td><td>396,000</td></tr>
<tr><td>가산세 합계</td><td><b>2,396,000</b></td><td><b>1,396,000</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 지방소득세와 그 가산세는 별도입니다. 실제 일수는 법정납부기한과 납부일(고지일)에 따라 달라집니다.</p>

<h2>3. 가산세를 줄이는 방법</h2>
<ul class="check">
<li>✔ <b>빨리 신고하고 빨리 내는 것</b>이 가장 좋습니다. 납부지연가산세는 하루 단위로 늘어납니다.</li>
<li>✔ 기한 후 신고는 <b>1개월 안이면 무신고가산세 50% 감면</b> 등 기간에 따라 줄여 줍니다(<a href="/column/53-inheritance-tax-late-filing.html">칼럼 53</a>).</li>
<li>✔ 적게 신고한 것을 알았다면 <b>수정신고</b>를 빨리 하면 과소신고가산세를 최대 90%까지 줄일 수 있습니다(<a href="/column/222-amended-return-penalty-reduction.html">칼럼 222</a>). 세무서가 먼저 알고 고지하면 감면이 없습니다.</li>
<li>✔ 상속·증여세에서 공제 적용 착오나 감정가 평가 차이 등은 과소신고가산세를 매기지 않는 경우가 있습니다(제47조의3제4항, <a href="/column/165-valuation-difference-penalty-exemption.html">칼럼 165</a>).</li>
</ul>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 놓친 신고가 있는지(종합소득세·양도세 예정신고·부가세 등) 확인했다.</li>
<li>☐ 발견했다면 세무서 고지 <b>전에</b> 기한 후 신고·수정신고를 준비했다.</li>
<li>☐ 세금은 신고와 함께 바로 납부해 납부지연가산세를 줄였다.</li>
</ul>
<p>가산세는 시간이 갈수록 늘어납니다. 신고를 놓치셨다면 하루라도 빨리 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>놓친 신고의 소득·거래 자료</td><td>본세 계산</td></tr>
<tr><td>세무서 안내문·고지서(있는 경우)</td><td>고지일·지정납부기한</td></tr>
<tr><td>이미 낸 세금 내역</td><td>납부지연 기간</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">신고를 놓쳤다면</div><div class="t">가산세,<br>얼마나 붙을까?</div><div class="series">부가세·기타 series 16편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">프리랜서의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 님</div><div class="say">5월 신고를 놓쳤어요,<br><span class="mk">가산세</span>가<br>얼마예요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">무신고 20%에<br><span class="hl">하루 0.022%</span> 더해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">세 가지 →</div>
{FT(2, False)}</div>''',
# 3 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">가산세 세 가지</div><div class="h1" style="margin-top:8px">한눈에 보기</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">20%</div><div class="tx">무신고<br><span style="color:#c0392b">부정행위 40%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">10%</div><div class="tx">과소신고<br><span style="color:#1b5fa8">부정행위 부분 40%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">일할</div><div class="tx">납부지연<br><span style="color:#1f8a57">하루 0.022%</span></div></div>
</div>
{FT(3, True, '국세기본법 제47조의2~제47조의4')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">무신고가산세를 내면<br>납부지연가산세는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 붙는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 신고 가산세와<br><b style="font-weight:900">납부지연가산세는 따로</b> 더해요.</div>
{FT(4, True, '국세기본법 제47조의2·제47조의4')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">세액 1,000만 원 · 180일 경과 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">가산세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>무신고 20%</small><b style="color:#ff5c8a">200만</b></div><div class="op">+</div><div class="bx"><small>납부지연</small><b style="color:#ff5c8a">39.6만</b></div></div>
<div class="total" style="top:610px"><small>가산세 합계</small><b>239.6만 원</b><span>적게 신고했다면 139.6만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 지방소득세 별도<br>· 부정행위 없음 가정</div>
{FT(5, True, '국세기본법 제47조의2·제47조의4')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">조금이라도 줄이려면</div><div class="h1" style="margin-top:8px">줄이는 방법</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">기한 후 신고<br><span style="color:#1f8a57">1개월 안 50% 감면</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">수정신고<br><span style="color:#1b5fa8">빠를수록 최대 90%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">바로 납부<br><span style="color:#c0392b">하루씩 늘어나요</span></div></div>
</div>
{FT(6, True, '국세기본법 제48조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '신고를 놓치셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">하루라도</span> 빨리!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
