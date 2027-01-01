import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 473
SERIES = '32'
SLUG = 'cohabitation-house-deduction-not-allowed-cases'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '부모님과 함께 살던 집인데 동거주택 상속공제(최대 6억 원)가 안 되는 경우 — 땅(부수토지)만 가지셨거나, 재개발로 입주권이 2개가 되었거나, 다른 가족 간병으로 따로 사셨다면'
DESC = '동거주택 상속공제는 10년 이상 동거·10년 이상 1세대1주택·무주택 상속인 등 요건을 모두 갖춰야 최대 6억 원까지 적용됩니다(상증법 제23조의2). 피상속인이 주택부수토지만 가진 경우(사전-2022-법규재산-1119), 재개발로 입주권 2개를 보유한 상태에서 돌아가신 경우(서면-2021-상속증여-4087), 부동산을 취득할 수 있는 권리(재산세과-461), 다른 가족 간병으로 따로 산 기간(재산세과-851)은 적용되지 않습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제23조의2, 시행령 제20조의2, 국세청 사전-2022-법규재산-1119·서면-2021-상속증여-4087·서면-2020-상속증여-5940·재산세과-461·재산세과-851'
TAGS = ['상속세', '동거주택상속공제', '상속공제', '재개발입주권', '부모님집', '부산세무사']
ALTS = ['동거주택 상속공제 안 되는 경우 (표지)', '동거주택 공제 문의 (상담 질문)', '땅만 있어도 공제 O·X 퀴즈', '안 되는 경우 (목록)', '공제 요건 숫자 (숫자 타일)', '공제 여부 세액 비교 (계산 예시)', '동거주택 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님과 10년 넘게 한집에 살다가 그 집을 상속받으면 <b>동거주택 상속공제</b>로 최대 6억 원을 더 공제받을 수 있습니다. 그런데 "분명히 같이 살았는데 공제가 안 된다"는 경우도 적지 않습니다. 국세청 해석으로 확인된 <b>안 되는 경우</b>를 모아 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>동거주택 상속공제는 ① 10년 이상 한 주택에서 동거 ② 10년 이상 1세대1주택 ③ 무주택(또는 피상속인과 공동 1주택) 상속인이 상속 — 세 가지를 <b>모두</b> 갖춰야 합니다(상증법 제23조의2).</li><li><b>주택부수토지만</b> 가지셨거나, 재개발로 <b>입주권 2개</b>를 가진 채 돌아가셨거나, <b>부동산을 취득할 수 있는 권리</b>만 있으면 적용되지 않습니다.</li><li>징집·취학·근무·질병요양 같은 사유가 아니라 <b>다른 가족을 간병</b>하느라 따로 산 것은 동거로 보지 않습니다(재산세과-851).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제23조의2, 시행령 제20조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지와 30년을 같이 살았습니다. 집은 큰아버지 명의고 땅만 아버지 것이었는데, 동거주택 공제 받을 수 있죠?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제23조의2①</td><td>상속주택가액(주택부수토지 포함, 담보된 피상속인 채무 차감)의 <b>100%, 최대 6억 원</b> 공제. 요건: ① 피상속인과 상속인(직계비속 등)이 상속개시일부터 소급해 <b>10년 이상 계속 하나의 주택에서 동거</b>(미성년 기간 제외) ② 10년 이상 <b>1세대1주택</b>(무주택 기간 포함) ③ 상속개시일 현재 <b>무주택자</b>이거나 피상속인과 공동으로 1세대1주택을 보유한 동거 상속인이 상속</td></tr>
<tr><td>상증법 제23조의2②, 시행령 제20조의2②</td><td>징집, 취학·근무상 형편·질병 요양 등 정해진 사유로 동거하지 못한 기간은 계속 동거로 보되 <b>기간에는 넣지 않음</b></td></tr>
<tr><td>시행령 제20조의2①</td><td>일시적 2주택(2년 안 양도), 혼인·동거봉양 합가(5년 안 양도), 등록문화유산·이농·귀농주택, 제3자로부터 상속받은 <b>공동상속주택 소수지분</b>은 1주택으로 봄 — 최대지분자이면 주택 수에 포함</td></tr>
</table></div>

<h2>2. 이런 경우는 안 됩니다 (국세청 해석)</h2>
<div class="tbl"><table>
<tr><th>경우</th><th>해석</th></tr>
<tr><td>피상속인이 <b>주택부수토지만</b> 보유(건물은 다른 사람 소유)</td><td>사전-2022-법규재산-1119(2022.12.2.) — 그 부수토지를 상속받아도 동거주택 상속공제 <b>적용 안 됨</b></td></tr>
<tr><td>재개발로 종전 1주택 대신 <b>조합원입주권 2개</b>를 받아 보유하던 중 사망</td><td>서면-2021-상속증여-4087(2021.6.28.), 서면-2020-상속증여-5940 — <b>적용 안 됨</b></td></tr>
<tr><td><b>부동산을 취득할 수 있는 권리</b>를 상속</td><td>재산세과-461(2011.9.30.) — 동거주택 상속공제 <b>적용 안 됨</b></td></tr>
<tr><td>상속인이 피상속인 외의 가족(조모) <b>병간호</b>로 따로 거주</td><td>재산세과-851(2010.11.17.) — 부득이한 사유(제23조의2②)에 <b>해당하지 않음</b></td></tr>
</table></div>

<h2>3. 공제 여부에 따라 이만큼 달라집니다 (가상 사례)</h2>
<p>자녀 1명이 아버지 집(8억 원, 채무 없음)과 예금 4억 원을 상속받는 경우입니다(배우자 없음, 일괄공제 5억 원, 금융재산 상속공제 8천만 원).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>동거주택 공제 적용</th><th>적용 안 됨</th></tr>
<tr><td>상속세 과세가액</td><td colspan="2" style="text-align:center">12억 원</td></tr>
<tr><td>공제 합계</td><td>5억 + 8천만 + <b>6억</b></td><td>5억 + 8천만</td></tr>
<tr><td>과세표준</td><td>2,000만 원</td><td>6억 2,000만 원</td></tr>
<tr><td><b>산출세액</b></td><td><b>200만 원</b></td><td><b>1억 2,600만 원</b></td></tr>
</table></div>
<p>공제 하나로 <b>약 1억 2,400만 원</b>이 달라집니다.</p>
<p class="small">※ 가상 사례입니다. 신고세액공제(3%) 전 산출세액이며, 실제로는 상속공제 한도(제24조)와 재산 평가에 따라 달라집니다(세율: 상증법 제26조).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>부모님 집이 <b>재개발·재건축 중</b>이라면 입주권 개수와 사업 단계를 미리 확인하세요.</li>
<li>따로 산 기간이 있다면 <b>그 사유</b>(근무·취학·질병 요양 등)를 증명할 서류를 챙겨 두세요. 그 기간은 10년에 넣지 않습니다.</li>
<li>형제와 나눠 상속받는 경우는 <a href="/column/462-cohabitation-house-deduction-co-inheritance-share.html">칼럼 462</a>, 기본 요건은 <a href="/column/14-cohabitation-house-deduction.html">칼럼 14</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 피상속인·상속인 주민등록초본(10년 이상 주소 이력)</li>
<li>☐ 주택·토지 등기사항증명서(건물과 땅 소유자 확인)</li>
<li>☐ 지난 10년 세대원 주택 보유 내역</li>
<li>☐ 따로 산 기간의 사유 증빙(재직·재학·진료 기록)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주민등록초본</td><td>동거 기간 10년</td></tr>
<tr><td>등기사항증명서</td><td>주택·부수토지 소유, 입주권 여부</td></tr>
<tr><td>상속인 주택 보유 내역</td><td>무주택 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#f2c4d9;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">함께 살던 부모님 집인데</div><div class="t">동거주택 공제<br>안 되는 경우</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 고객님</div><div class="say">아버지와 30년 같이 살았어요.<br>집은 큰아버지 것, 땅만 아버지…<br><span class="mk">공제 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">땅만 가지셨다면<br><span class="hl">공제 안 돼요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">주택 <span style="background:linear-gradient(transparent 60%,#fff 60%)">땅(부수토지)만</span><br>상속받아도 동거주택<br>공제가 된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 부수토지만으로는<br><b style="font-weight:900">적용되지 않아요</b></div>
{FT(3, True, '사전-2022-법규재산-1119')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 땐 공제 X</div><div class="h1" style="margin-top:8px">꼭 확인하세요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">땅(부수토지)만 소유<br><span style="color:#c0392b">건물은 다른 사람 것</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">재개발 입주권 2개<br><span style="color:#b36b12">보유 중 사망</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">다른 가족 간병<br><span style="color:#1b5fa8">따로 산 기간</span></div></div>
</div>
{FT(4, True, '서면-2021-상속증여-4087, 재산세과-851')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">동거주택 상속공제</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">동거 기간</div><div class="amt" style="font-size:50px">10년 이상</div></div>
 <div class="tile t-green"><div class="who">1세대1주택</div><div class="amt" style="font-size:50px">10년 이상</div></div>
 <div class="tile t-orange"><div class="who">공제율</div><div class="amt" style="font-size:50px">100%</div></div>
 <div class="tile t-violet"><div class="who">공제 한도</div><div class="amt" style="font-size:50px">6억 원</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">상속인은 무주택(또는 공동 1주택)</div>
{FT(5, True, '상증법 제23조의2①')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">집 8억 + 예금 4억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 차이는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>공제 적용</small><b style="font-size:54px">200만</b></div><div class="op">vs</div><div class="bx"><small>적용 안 됨</small><b style="font-size:50px">1.26억</b></div></div>
<div class="total" style="top:610px"><small>달라지는 상속세</small><b>약 1억 2,400만 원</b><span>산출세액 기준 · 자녀 1명 상속</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">주민등록초본으로<br><b style="color:#e0463c">10년 동거 먼저 확인!</b></div>
{FT(6, True, '상증법 제21조·제22조·제26조')}</div>""",
CTA('부모님과 함께 살던 집이라면,', '<span class="hl">공제 요건</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
