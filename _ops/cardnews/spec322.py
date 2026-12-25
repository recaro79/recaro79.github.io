import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 322
SLUG = 'commercial-land-acquisition-tax-4-6'
CAT = '취득세'
DATE = '2026-12-25'
TITLE = '상가·오피스텔·토지를 사시면 취득세는 4%입니다 — 지방교육세 0.4%·농어촌특별세 0.2%를 더해 실제로는 4.6%, 농지는 3%, 잔금일부터 60일 안 신고·납부'
DESC = '주택이 아닌 상가·사무실·업무용 오피스텔·토지(농지 외)를 사면 취득세 표준세율은 4%이고(지방세법 제11조①7호나목), 지방교육세는 (4% − 2%) × 20% = 0.4%(제151조①1호), 농어촌특별세는 2%로 계산한 취득세의 10% = 0.2%(농어촌특별세법 제5조①6호)여서 합계 4.6%입니다. 유상 취득 농지는 3%입니다. 취득일부터 60일 안에 신고·납부하고, 그 전에 등기하면 등기 신청일까지 내야 합니다(지방세법 제20조①④). 2026-12-25 현행 법령 기준.'
OGDESC = '지방세법 제11조①7호·제20조·제151조, 농어촌특별세법 제5조①6호'
TAGS = ['취득세', '상가취득세', '오피스텔취득세', '토지취득세', '지방교육세', '부산세무사']
ALTS = ['상가·토지 취득세 4.6% (표지)', '상가·토지 취득세 4.6% (상담 질문)', '상가·토지 취득세 4.6% (세율 한눈에)', '상가·토지 취득세 4.6% (O·X 퀴즈)', '상가·토지 취득세 4.6% (계산 예시)', '상가·토지 취득세 4.6% (신고 기한)', '상가·토지 취득세 4.6% (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
노후 대비로 <b>상가 한 칸</b>이나 <b>오피스텔</b>, 작은 <b>땅</b>을 알아보시는 분이 많습니다. 집을 살 때는 1~3%였는데, 상가·토지는 취득세가 얼마일까요? 결론부터 말씀드리면 <b>취득세 4%</b>, 여기에 함께 내는 세금을 더하면 <b>4.6%</b>입니다. 5억 원짜리 상가라면 <b>2,300만 원</b>이니 매수 자금 계획에 꼭 넣어 두셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주택이 아닌 <b>상가·사무실·업무용 오피스텔·토지(농지 외)</b>를 사면 취득세 표준세율은 <b>4%</b>, 유상으로 사는 <b>농지는 3%</b>입니다.</li><li>취득세와 함께 <b>지방교육세 0.4%</b>((4% − 2%) × 20%)와 <b>농어촌특별세 0.2%</b>(2%로 계산한 취득세의 10%)를 내므로 실제 부담은 <b>4.6%</b>입니다.</li><li>잔금일 등 <b>취득일부터 60일 안</b>에 신고·납부하고, 그 전에 소유권 이전 등기를 하면 <b>등기 신청일까지</b> 내야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제11조①7호·8호, 제20조①④, 제151조①1호, 농어촌특별세법 제5조①6호 / 2026-12-25 현행 법령 기준, 2027.1.1. 시행 개정본도 같은 세율)</div>
</div>

{{CARDNEWS}}
<div class="quote">"집 살 때 취득세가 1%였는데, 상가는 4%가 넘는다고 해서 깜짝 놀랐습니다. 정말 그런가요?"</div>

<h2>1. 무엇을 사느냐에 따라 세율이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>유상 취득(매매) 대상</th><th>취득세</th><th>근거</th></tr>
<tr><td>주택(건축물대장·등기부상 주택)</td><td>1~3%(6억 원 이하 1%, 9억 원 초과 3%)</td><td>제11조①8호</td></tr>
<tr><td><b>상가·사무실·공장 등 건물</b></td><td><b>4%</b></td><td>제11조①7호나목</td></tr>
<tr><td><b>오피스텔</b>(건축물대장상 업무시설)</td><td><b>4%</b></td><td>제11조①7호나목</td></tr>
<tr><td><b>토지</b>(농지 외: 대지·임야·잡종지 등)</td><td><b>4%</b></td><td>제11조①7호나목</td></tr>
<tr><td><b>농지</b>(논·밭·과수원 등)</td><td><b>3%</b></td><td>제11조①7호가목</td></tr>
</table></div>
<p class="small">※ 주택 세율 1~3%는 건축물대장·사용승인서·등기부에 <b>주택으로 기재된</b> 건물에만 적용됩니다. 오피스텔은 실제로 살더라도 대장상 업무시설이면 취득세는 4%입니다. 주택 취득세율 계산은 <a href="/column/312-house-purchase-acquisition-tax-rate-6-9.html">칼럼 312</a>, 다주택 중과는 <a href="/column/255-multi-home-acquisition-tax-surcharge.html">칼럼 255</a>를 참고하세요.</p>

<h2>2. 함께 내는 세금까지 더하면 4.6%</h2>
<div class="tbl"><table>
<tr><th>세목</th><th>계산</th><th>세율(과세표준 대비)</th></tr>
<tr><td>취득세</td><td>과세표준 × 4%</td><td>4.0%</td></tr>
<tr><td>지방교육세</td><td>과세표준 × (4% − 2%) × 20%</td><td>0.4%</td></tr>
<tr><td>농어촌특별세</td><td>과세표준 × 2% × 10%</td><td>0.2%</td></tr>
<tr><td><b>합계</b></td><td></td><td><b>4.6%</b></td></tr>
</table></div>
<p class="small">※ 지방세법 제151조①1호, 농어촌특별세법 제5조①6호. 과세표준은 원칙적으로 <b>사실상 취득가격</b>(매매대금 등)입니다. 부가가치세는 과세표준에 들어가지 않습니다. 감면을 받거나 중과 대상(사치성 재산, 과밀억제권역 안 법인의 취득 등)이면 계산이 달라집니다.</p>

<h2>3. 계산 예시</h2>
<p>상가 한 칸을 5억 원(건물분 부가세 별도)에 사는 경우를 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>취득세</td><td>5억 × 4%</td><td>20,000,000</td></tr>
<tr><td>지방교육세</td><td>5억 × 2% × 20%</td><td>2,000,000</td></tr>
<tr><td>농어촌특별세</td><td>5억 × 2% × 10%</td><td>1,000,000</td></tr>
<tr><td><b>합계</b></td><td>5억 × 4.6%</td><td><b>23,000,000</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위한 가상 사례이며 python으로 계산·검산했습니다. 3억 원 토지(농지 외)라면 같은 방식으로 1,380만 원입니다. 농지 2억 원은 취득세 3% 600만 원에 지방교육세 (3% − 2%) × 20% = 40만 원이 붙습니다.</p>

<h2>4. 언제까지 내야 하나요</h2>
<ul class="check">
<li>☐ <b>취득일</b>(보통 잔금일, 잔금 전 등기하면 등기일)부터 <b>60일 안</b>에 부동산 소재지 시·군·구에 신고·납부합니다.</li>
<li>☐ 60일 전에 <b>소유권 이전 등기</b>를 하려면 <b>등기 신청서 접수일까지</b> 먼저 취득세를 내야 합니다.</li>
<li>☐ 토지거래허가구역 땅을 허가 전에 잔금까지 치렀다면 기한은 <b>허가일</b>(또는 지정 해제일)부터 60일입니다.</li>
<li>☐ 낸 취득세·등기 비용은 나중에 팔 때 <b>양도세 취득가액</b>에 넣을 수 있으니 영수증을 보관하세요(<a href="/column/39-capital-gains-necessary-expenses.html">칼럼 39</a>).</li>
<li>☐ 상가 건물분 부가세는 일반과세자로 사업자등록하면 돌려받을 수 있습니다(<a href="/column/243-commercial-unit-purchase-vat-refund.html">칼럼 243</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서</td><td>매매대금·잔금일·부가세 별도 여부</td></tr>
<tr><td>건축물대장·토지대장</td><td>용도(주택·업무시설·근린생활시설)·지목(농지 여부)</td></tr>
<tr><td>등기 예정일</td><td>신고·납부 기한</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-sky">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상가·오피스텔·토지 살 때</div><div class="t">취득세는<br>4.6%예요</div><div class="series">부가세·기타 series 28편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 고객님</div><div class="say">집은 1%였는데<br><span class="mk">상가</span>는 취득세가<br>더 많다고요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">네, 주택이 아니면<br><span class="hl">4% + 0.6%</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">세율 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">매매로 살 때</div><div class="h1" style="margin-top:8px">취득세율 한눈에</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">주택<br><span style="color:#1f8a57">1~3%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">상가·오피스텔·토지<br><span style="color:#1b5fa8">4%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">농지(논·밭)<br><span style="color:#c0392b">3%</span></div></div>
</div>
{FT(3, True, '지방세법 제11조①7호·8호')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">오피스텔에 살면<br>주택처럼 취득세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">1%가 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 대장상 <b style="font-weight:900">업무시설</b>이면<br>살더라도 취득세는 4%예요.</div>
{FT(4, True, '지방세법 제11조①8호')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5억 원 상가를 산다면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마 낼까요</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>취득세 4%</small><b style="color:#ff5c8a;font-size:54px">2,000만</b></div><div class="op">+</div><div class="bx"><small>교육·농특세</small><b style="color:#2fa36b;font-size:54px">300만</b></div></div>
<div class="total" style="top:610px"><small>합계 (4.6%)</small><b>2,300만 원</b><span>건물분 부가세는 과세표준에서 제외</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">매수 자금</b>에<br>꼭 넣어 두세요</div>
{FT(5, True, '지방세법 제151조①1호, 농특세법 제5조①6호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">놓치면 가산세</div><div class="h1" style="margin-top:8px">신고·납부 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">잔금일(취득일)부터<br><span style="color:#1f8a57">60일 안</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">그 전에 등기하면<br><span style="color:#1b5fa8">등기 신청일까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">낸 취득세 영수증<br><span style="color:#c0392b">양도세 때 경비로</span></div></div>
</div>
{FT(6, True, '지방세법 제20조①④')}</div>''',
CTA('계약하기 전에', '<span class="hl">취득세</span> 먼저 계산!', '2026.12.25'),
]
