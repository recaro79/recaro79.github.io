import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 319
SLUG = 'lending-business-registration-name-risk'
CAT = '부가가치세·기타'
DATE = '2026-12-11'
TITLE = '가족·지인에게 사업자 명의를 빌려주신다면 — 세금은 실제 사업자에게(실질과세), 빌려 쓴 사람은 공급가액의 2% 명의위장 가산세(배우자는 제외), 조세 회피 목적이면 빌린 사람 2년·2천만 원, 빌려준 사람 1년·1천만 원 이하 처벌'
DESC = '세법은 명의가 아니라 실제로 소득이 귀속되는 사람에게 과세합니다(국세기본법 제14조). 타인 명의로 사업자등록을 하거나 그 등록을 이용해 사업하면 실제 사업자에게 공급가액의 2% 명의위장 가산세가 붙고(부가가치세법 제60조①2호, 배우자 등은 제외 — 시행령 제108조①), 조세 회피나 강제집행 면탈 목적이면 명의를 빌린 사람은 2년 이하 징역 또는 2천만 원 이하 벌금, 빌려준 사람도 1년 이하 징역 또는 1천만 원 이하 벌금에 처해질 수 있습니다(조세범 처벌법 제11조). 2026-12-11 현행 법령 기준.'
OGDESC = '국세기본법 제14조, 부가가치세법 제60조①2호, 시행령 제108조①, 조세범 처벌법 제11조'
TAGS = ['명의대여', '명의위장가산세', '실질과세', '사업자등록', '조세범처벌법', '부산세무사']
ALTS = ['사업자 명의 대여 (표지)', '사업자 명의 대여 (상담 질문)', '사업자 명의 대여 (세 가지 불이익)', '사업자 명의 대여 (O·X 퀴즈)', '사업자 명의 대여 (가산세 계산)', '사업자 명의 대여 (처벌 규정)', '사업자 명의 대여 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"형이 신용 문제로 사업자를 못 내서 제 이름으로 가게를 열어 줬어요." "어머니 명의로 사업자를 내면 건강보험료가 덜 나온다던데요." 상담을 하다 보면 이렇게 <b>사업자 명의를 빌려주거나 빌려 쓰는</b> 경우를 생각보다 자주 봅니다. 하지만 세법은 <b>이름이 아니라 실제로 돈을 버는 사람</b>에게 세금을 매기고, 명의를 빌려 쓴 것이 확인되면 <b>가산세</b>가 붙으며, 목적에 따라서는 <b>형사처벌</b> 대상이 될 수도 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>세금은 명의자가 아니라 <b>실제로 소득이 귀속되는 사람</b>에게 매깁니다(실질과세).</li><li>타인 명의로 사업한 것이 확인되면 실제 사업자에게 그 기간 <b>공급가액의 2%</b> 명의위장 가산세가 붙습니다(<b>배우자</b> 명의 등은 제외).</li><li>조세 회피·강제집행 면탈 목적이면 <b>빌린 사람 2년 이하 징역·2천만 원 이하 벌금</b>, <b>빌려준 사람도 1년 이하 징역·1천만 원 이하 벌금</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제14조, 부가가치세법 제60조①2호, 같은 법 시행령 제108조①, 조세범 처벌법 제11조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"동생이 제 이름으로 사업자를 내서 식당을 하고 있습니다. 세금은 동생이 다 낸다고 했는데, 저한테 문제 될 게 있나요?"</div>

<h2>1. 명의를 빌려주면 생기는 일</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>누가 세금을 내나</td><td>명의와 상관없이 <b>실제로 사업하고 소득을 가져간 사람</b>을 납세의무자로 봅니다. 다만 그 사실이 확인되기 전까지는 서류상 명의자 앞으로 신고·고지가 이루어집니다.</td><td>국세기본법 제14조①</td></tr>
<tr><td>명의위장 가산세</td><td>타인 명의 사업 개시일부터 실제 사업자가 확인된 날의 전날까지 <b>공급가액 합계의 2%</b>(부가가치세)</td><td>부가가치세법 제60조①2호</td></tr>
<tr><td>가산세가 없는 '타인'</td><td>자기 계산과 책임으로 사업하지 않는 사람이 '타인'이며, <b>사업자의 배우자</b>, 상속으로 사업이 승계되는 경우의 피상속인 등은 제외</td><td>시행령 제108조①</td></tr>
<tr><td>형사처벌</td><td>조세 회피·강제집행 면탈 목적일 때: 타인 명의로 등록·이용한 사람 <b>2년 이하 징역 또는 2천만 원 이하 벌금</b>, 자기 명의를 허락한 사람 <b>1년 이하 징역 또는 1천만 원 이하 벌금</b></td><td>조세범 처벌법 제11조</td></tr>
</table></div>
<p>세금 외에도 서류상 명의자 앞으로 소득이 잡혀 있는 동안에는 <b>건강보험료, 각종 지원금·대출 심사</b> 등에서 명의자가 사업자로 취급되어 불이익을 받을 수 있고, 실제 사업자가 세금을 내지 않으면 명의자에게 고지서가 먼저 오는 일도 생깁니다. 이를 바로잡으려면 실제 사업자가 누구인지 <b>입증 자료</b>를 갖춰 다투어야 해서 시간과 비용이 듭니다.</p>

<h2>2. 가산세는 얼마나 — 계산 예시</h2>
<p>동생이 형 명의로 2년 동안 식당을 운영해 공급가액 합계가 <b>3억 원</b>이었고, 세무조사에서 실제 사업자가 동생으로 확인되었다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>명의위장 가산세</td><td>3억 원 × 2%</td><td><b>6,000,000</b></td></tr>
<tr><td>그 밖에</td><td colspan="2">신고 누락 매출이 있으면 본세와 과소신고·납부지연 가산세가 별도로 붙고, 소득세도 실제 사업자 기준으로 다시 계산됩니다.</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 가산세 일반은 <a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>을 참고하세요.</p>

<h2>3. 이미 명의를 빌려주셨다면</h2>
<ul>
<li>지금이라도 <b>실제 사업자 명의로 사업자등록을 바로잡는</b> 것(명의자 폐업·실사업자 신규 등록)을 검토하세요.</li>
<li>실제 사업자가 누구인지 보여 줄 <b>임대차계약, 매출·매입 대금 흐름, 직원 급여 지급 내역</b> 등을 모아 두세요.</li>
<li>명의자 앞으로 세금 고지가 나왔다면, 고지서를 받은 날부터 90일 안에 불복 청구로 다툴 수 있습니다(<a href="/column/250-tax-appeal-90-days.html">칼럼 250</a>).</li>
</ul>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 가족·지인에게 <b>내 명의 사업자등록</b>을 허락한 적이 있는지 확인했다.</li>
<li>☐ 홈택스에서 <b>내 이름의 사업자등록 현황</b>을 조회해 보았다.</li>
<li>☐ 공동으로 사업한다면 명의를 빌리는 대신 <b>공동사업자로 등록</b>하는 방법을 검토했다(<a href="/column/70-joint-business-income-split.html">칼럼 70</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증·임대차계약서</td><td>명의자와 실제 운영자</td></tr>
<tr><td>매출 입금 통장·카드 매출 정산 내역</td><td>소득이 실제로 귀속된 사람</td></tr>
<tr><td>세금 고지서·세무서 안내문</td><td>대응 기한</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#5c7dd6;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족 부탁이라도</div><div class="t">사업자 명의<br>빌려주지 마세요</div><div class="series">부가세·기타 series 27편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님</div><div class="say">동생이 제 명의로<br>가게를 하는데<br><span class="mk">괜찮을까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">가산세에 처벌까지<br><span class="hl">위험이 커요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">불이익 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 일이 생겨요</div><div class="h1" style="margin-top:8px">세 가지 불이익</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">세금은 결국<br><span style="color:#1f8a57">실제 사업자에게</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">명의위장 가산세<br><span style="color:#1b5fa8">공급가액의 2%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">조세 회피 목적이면<br><span style="color:#c0392b">형사처벌</span></div></div>
</div>
{FT(3, True, '국세기본법 제14조, 부가세법 제60조①2호')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">명의만 빌려준<br>사람은 처벌받지<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">않는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 조세 회피 목적이면 빌려준 사람도<br><b style="font-weight:900">1년 이하 징역·1천만 원 이하 벌금</b></div>
{FT(4, True, '조세범 처벌법 제11조②')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2년간 공급가액 3억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">명의위장 가산세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>공급가액</small><b style="color:#3d8bff;font-size:60px">3억</b></div><div class="op">×</div><div class="bx"><small>가산세율</small><b style="color:#ff5c8a;font-size:60px">2%</b></div></div>
<div class="total" style="top:610px"><small>실제 사업자에게</small><b>가산세 600만 원</b><span>누락 세금·다른 가산세는 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">배우자 명의는</b><br>이 가산세에서<br>제외돼요</div>
{FT(5, True, '부가세법 제60조①2호, 시행령 제108조①')}</div>''',
f'''<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">조세 회피·강제집행 면탈 목적</div><div class="h1" style="margin-top:8px">처벌 규정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">명의를 빌린 사람<br><span style="color:#1f8a57">2년 이하·2천만 원 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">명의를 빌려준 사람<br><span style="color:#1b5fa8">1년 이하·1천만 원 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">함께 하려면<br><span style="color:#c0392b">공동사업자 등록</span></div></div>
</div>
{FT(6, True, '조세범 처벌법 제11조')}</div>''',
CTA('명의 빌려주기 전에', '<span class="hl">꼭</span> 상담!'),
]
