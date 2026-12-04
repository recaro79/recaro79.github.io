import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 243
SLUG = 'commercial-unit-purchase-vat-refund'
CAT = '부가가치세'
DATE = '2026-12-04'
TITLE = '상가를 분양받으셨다면 건물분 부가세는 돌려받을 수 있습니다 — 일반과세자로 사업자등록, 과세기간이 끝난 뒤 20일 안 등록이면 등록 전 매입세액도 공제, 간이과세자는 환급 없음'
DESC = '임대용 상가를 분양받거나 사면 건물 공급가액의 10% 부가세를 내지만, 일반과세자로 사업자등록을 하고 세금계산서를 받으면 매입세액으로 공제·환급받을 수 있습니다. 사업자등록 신청 전 매입세액은 공제되지 않지만, 공급시기가 속하는 과세기간이 끝난 후 20일 이내에 등록을 신청하면 그 과세기간 기산일 이후 매입세액은 공제됩니다. 간이과세자는 공제액이 납부세액을 넘어도 환급되지 않고, 사업 설비 취득은 조기환급을 신청할 수 있습니다. 부가가치세법 제8조·제38조·제39조·제59조·제63조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '부가가치세법 제8조·제39조제1항제8호·제59조·제63조제6항'
TAGS = ['상가분양', '부가세환급', '일반과세자', '사업자등록', '조기환급', '부산세무사']
ALTS = ['상가 분양 부가세 환급 (표지)', '상가 분양 부가세 환급 (상담 질문)', '상가 분양 부가세 환급 (환급 조건)', '상가 분양 부가세 환급 (O·X 퀴즈)', '상가 분양 부가세 환급 (금액 계산)', '상가 분양 부가세 환급 (일정)', '상가 분양 부가세 환급 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
노후 대비로 <b>상가를 분양받아 세를 놓으려는</b> 분들이 많으십니다. 분양계약서를 보면 건물값에 <b>부가가치세 10%</b>가 따로 붙어 있어 깜짝 놀라시곤 하는데요, 이 부가세는 <b>일반과세자로 사업자등록</b>을 하고 절차를 지키면 돌려받을 수 있습니다. 반대로 등록 시기를 놓치거나 간이과세자로 등록하면 돌려받지 못할 수 있습니다. 오늘은 그 요건을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상가 분양가 중 <b>건물분 부가세</b>는 <b>일반과세자</b>로 사업자등록하고 <b>세금계산서</b>를 받으면 매입세액으로 공제·환급받습니다. 토지분은 부가세가 없습니다.</li><li>등록 전 매입세액은 원칙적으로 공제되지 않지만, <b>공급시기가 속하는 과세기간이 끝난 후 20일 이내</b>에 등록을 신청하면 그 과세기간 시작일 이후 것은 공제됩니다. 계약금 내기 전에 등록하시는 것이 가장 안전합니다.</li><li><b>간이과세자</b>는 공제액이 납부세액보다 커도 <b>환급되지 않습니다.</b> 건물 같은 사업 설비 취득은 <b>조기환급</b>을 신청할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제8조·제38조·제39조·제59조·제63조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"상가 분양계약서에 건물 부가세가 3천만 원이라는데, 이 돈은 그냥 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>윤○○ 님(가칭)은 부산의 신축 상가 1개 호실을 분양받아 세를 놓으려고 합니다. 분양가는 토지분 <b>2억 원</b>, 건물분 <b>3억 원</b>에 건물분 부가세 <b>3천만 원</b>입니다. 계약금은 2026년 8월에 내고, 중도금·잔금은 내년에 냅니다. 아직 사업자등록은 하지 않으셨습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 환급받기 위한 조건</h2>
<div class="tbl"><table>
<tr><th>조건</th><th>내용</th><th>근거</th></tr>
<tr><td>사업자등록</td><td>사업 개시일부터 20일 이내(사업 개시 전에도 등록 가능). 상가 임대는 과세사업</td><td>부가가치세법 제8조제1항</td></tr>
<tr><td>등록 전 매입세액</td><td>원칙적으로 불공제. 다만 <b>공급시기가 속하는 과세기간이 끝난 후 20일 이내</b> 등록 신청 시, 등록신청일부터 그 과세기간 기산일까지 역산한 기간의 매입세액은 공제</td><td>제39조제1항제8호</td></tr>
<tr><td>세금계산서</td><td>계약금·중도금·잔금마다 분양회사에서 <b>세금계산서</b>를 받아야 함(필요적 기재사항 누락 시 불공제)</td><td>제39조제1항제2호</td></tr>
<tr><td>과세 유형</td><td><b>일반과세자</b>여야 환급 가능. 간이과세자는 공제액이 납부세액을 넘어도 초과분은 없는 것으로 봄</td><td>제63조제6항</td></tr>
<tr><td>조기환급</td><td>사업 설비를 신설·취득·확장·증축하는 경우 조기환급 신청 가능</td><td>제59조제2항제2호</td></tr>
</table></div>

<h2>2. 윤○○ 님 사례 — 등록 시기에 따라 달라집니다</h2>
<div class="tbl"><table>
<tr><th>등록 시기</th><th>2026년 8월 계약금분 부가세(예: 300만 원)</th></tr>
<tr><td>계약금 내기 전 등록</td><td>공제·환급 가능</td></tr>
<tr><td>2027년 1월 20일까지 등록 신청(2026년 2기 과세기간 종료 후 20일 이내)</td><td>7월 1일 이후 매입분 공제 가능</td></tr>
<tr><td>2027년 1월 21일 이후 등록</td><td><b>공제 불가</b>(돌려받지 못함)</td></tr>
</table></div>
<p>건물분 부가세 <b>3천만 원 전부</b>를 돌려받으려면 계약금 단계부터 일반과세자 사업자등록이 되어 있고, 각 단계마다 세금계산서를 받는 것이 가장 확실합니다.</p>
<p class="small">※ 계약금 부가세 300만 원은 건물분 계약금을 3천만 원으로 가정한 예시입니다. 공급시기(세금계산서 발급 시기)는 분양계약의 대금 지급 조건에 따라 달라집니다.</p>

<h2>3. 돌려받은 뒤 주의할 점</h2>
<ul class="check">
<li>✔ 환급받은 건물로 임대를 계속해야 합니다. 일정 기간 안에 폐업하거나 면세사업(주택 임대 등)으로 바꾸면 남은 기간만큼 부가세를 다시 낼 수 있습니다(<a href="/column/224-vat-on-remaining-assets-at-closure.html">칼럼 224</a>).</li>
<li>✔ 상가를 다시 팔 때는 건물분에 부가세를 받아 내야 하며, 임대사업을 통째로 넘기는 포괄양도면 부가세 없이 넘길 수 있습니다(<a href="/column/147-commercial-building-business-transfer-vat.html">칼럼 147</a>).</li>
<li>✔ 임대보증금에는 간주임대료 부가세가 붙습니다(<a href="/column/207-commercial-deposit-deemed-rent-vat.html">칼럼 207</a>).</li>
</ul>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 계약금을 내기 <b>전에</b> 일반과세자로 사업자등록을 신청했다.</li>
<li>☐ 분양회사에서 계약금·중도금·잔금 <b>세금계산서</b>를 받았다.</li>
<li>☐ 환급 신고(예정·확정 또는 <b>조기환급</b>) 일정을 확인했다.</li>
<li>☐ 공동명의라면 공동사업자로 등록했다.</li>
</ul>
<p>상가 분양은 등록 시기 하나로 수천만 원이 달라질 수 있습니다. 계약 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분양계약서(토지·건물·부가세 구분)</td><td>건물분 부가세</td></tr>
<tr><td>대금 납부 일정표</td><td>공급시기·환급 시기</td></tr>
<tr><td>신분증, (공동명의 시) 동업계약서</td><td>사업자등록</td></tr>
<tr><td>임대 계획(업종·임대료)</td><td>과세 유형 판단</td></tr>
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
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상가를 분양받으셨다면</div><div class="t">건물분 부가세<br>돌려받으세요</div><div class="series">부가세·기타 series 7편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">분양자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">윤○○ 님</div><div class="say">건물 부가세<br><span class="mk">3천만 원</span>,<br>그냥 내야 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">일반과세자 등록하면<br><span class="hl">환급</span>받아요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">조건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">환급받으려면 꼭</div><div class="h1" style="margin-top:8px">세 가지 조건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">일반과세자<br><span style="color:#1b5fa8">간이과세자는 환급 X</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">계약금 전에<br><span style="color:#1f8a57">사업자등록</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">단계마다<br><span style="color:#c0392b">세금계산서 수취</span></div></div>
</div>
{FT(3, True, '부가가치세법 제8조·제39조·제63조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">간이과세자로<br>등록해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">부가세 환급된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 간이과세자는 공제액이 커도<br><b style="font-weight:900">초과분을 돌려주지 않아요.</b></div>
{FT(4, True, '부가가치세법 제63조⑥')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">토지 2억 + 건물 3억 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">부가세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>건물분</small><b style="color:#16213e">3억</b></div><div class="op">×</div><div class="bx"><small>부가세율</small><b style="color:#16213e">10%</b></div></div>
<div class="total" style="top:610px"><small>일반과세자 환급 가능액</small><b>3,000만 원</b><span>토지분은 부가세 없음</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">조건</b><br>· 계약금 전 사업자등록<br>· 세금계산서 모두 수취</div>
{FT(5, True, '부가가치세법 제38조·제59조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">등록 늦었다면 이 날짜!</div><div class="h1" style="margin-top:8px">20일 규칙</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">공급시기 7~12월<br><span style="color:#1f8a57">다음 해 1월 20일까지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공급시기 1~6월<br><span style="color:#1b5fa8">7월 20일까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">그 뒤 등록<br><span style="color:#c0392b">그 부가세 공제 불가</span></div></div>
</div>
{FT(6, True, '부가가치세법 제39조①8호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '상가 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">환급</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
