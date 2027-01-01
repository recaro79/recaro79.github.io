import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 462
SLUG = 'cohabitation-house-deduction-co-inheritance-share'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '부모님과 10년 넘게 함께 산 집을 형제와 나눠 상속받으신다면 — 동거주택 상속공제(최대 6억 원)는 요건을 갖춘 동거 자녀의 지분만큼만 받습니다, 신고를 빠뜨려도 적용되고 부모님과 공동명의였던 자녀도 가능'
DESC = '동거주택 상속공제는 피상속인과 직계비속 상속인이 상속개시일부터 소급해 10년 이상 한 주택에서 동거하고 그 기간 1세대 1주택이었으며, 상속개시일 현재 무주택자이거나 피상속인과 공동으로 1세대 1주택을 보유한 동거 상속인이 상속받은 경우 상속주택가액(담보 채무 차감)의 100%를 6억 원 한도로 공제합니다(상속세 및 증여세법 제23조의2). 요건을 갖춘 상속인과 다른 상속인이 공동으로 상속등기하면 요건을 충족하는 상속인의 지분 상당액만 공제합니다(국세청 재산세과-97, 서면-2022-상속증여-3987). 상속세 신고를 하지 않았거나 공제 신청을 하지 않아도 적용받을 수 있습니다(재산세과-50). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제23조의2, 시행령 제20조의2, 국세청 재산세과-97·50, 서면-2022-상속증여-3987'
TAGS = ['상속세', '동거주택상속공제', '공동상속', '6억공제', '상속공제', '부산세무사']
ALTS = ['동거주택 공제 지분 (표지)', '동거주택 공제 (상담 질문)', '동거주택 공제 요건 (목록)', '공동상속 지분 O·X 퀴즈', '분할 방법별 공제액 (숫자 타일)', '동거주택 공제 계산 예시', '동거주택 공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님과 10년 넘게 한 집에서 함께 살아온 자녀가 그 집을 상속받으면 상속세에서 <b>최대 6억 원</b>을 더 빼 주는 <b>동거주택 상속공제</b>가 있습니다(기본 요건은 <a href="/column/14-cohabitation-house-deduction.html">칼럼 14</a>). 그런데 형제들과 그 집을 <b>지분으로 나눠</b> 상속받으면 공제가 어떻게 되는지 자주 물어보십니다. 국세청 해석으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>동거주택을 <b>여러 상속인이 공동으로 상속등기</b>하면, 공제는 요건을 갖춘 <b>동거 자녀의 지분 상당액</b>만큼만 적용됩니다(재산세과-97, 서면-2022-상속증여-3987).</li><li>상속세 <b>신고를 하지 않았거나</b> 신고 때 <b>공제 신청을 빠뜨렸어도</b> 적용받을 수 있습니다(재산세과-50).</li><li>상속개시일 현재 무주택자뿐 아니라 <b>부모님과 공동으로 1세대 1주택을 보유</b>한 동거 자녀도 요건을 갖출 수 있습니다(상증법 제23조의2①3호).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제23조의2, 시행령 제20조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"어머니와 15년을 같이 산 집을 동생과 반반 상속받기로 했습니다. 동생은 따로 살았어요. 동거주택 공제 6억 원을 다 받을 수 있나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>요건 (상증법 제23조의2①)</th><th>내용</th></tr>
<tr><td>동거</td><td>피상속인과 상속인(직계비속 등)이 상속개시일부터 소급해 <b>10년 이상 계속 한 주택에서 동거</b>(상속인이 미성년자인 기간 제외)</td></tr>
<tr><td>1세대 1주택</td><td>그 10년 동안 계속 <b>1세대를 구성하며 1세대 1주택</b>(무주택 기간은 포함, 일시적 2주택 등 예외는 시행령 제20조의2①)</td></tr>
<tr><td>상속인</td><td>상속개시일 현재 <b>무주택자</b>이거나 <b>피상속인과 공동으로 1세대 1주택</b>을 보유한 자로서, 피상속인과 동거한 상속인이 상속받을 것</td></tr>
<tr><td>공제액</td><td>상속주택가액(주택부수토지 포함, 담보된 피상속인 채무 차감)의 <b>100%</b>, 한도 <b>6억 원</b></td></tr>
</table></div>
<p class="small">※ 징집, 취학·근무상 형편·질병 요양 등으로 동거하지 못한 경우에는 계속 동거한 것으로 보되, 그 기간은 동거 기간에 넣지 않습니다(같은 조 ②, 시행령 제20조의2②).</p>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>재산세과-97<br>(2010.2.16.)</td><td>요건을 갖춘 상속인과 그 외의 상속인이 주택을 <b>공동으로 상속등기</b>해 지분을 확인할 수 있으면 <b>요건 충족 상속인의 지분 상당액</b>을 공제</td></tr>
<tr><td>서면-2022-상속증여-3987<br>(2022.9.29.)</td><td>주택가액에서 공제요건을 충족하는 상속인의 지분 상당액을 상속세 과세가액에서 공제(재산세과-97 참고)</td></tr>
<tr><td>재산세과-50<br>(2010.1.26.)</td><td>상속세 과세표준 <b>신고를 하지 않았거나</b> 신고 시 동거주택 상속공제 <b>신청을 하지 않은 경우에도</b> 적용 가능</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>어머니와 15년을 함께 산 자녀(무주택)와 따로 산 동생이 <b>9억 원</b>짜리 주택(담보 채무 없음)을 상속받는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>분할 방법</th><th>동거 자녀 지분</th><th>동거주택 상속공제</th></tr>
<tr><td>동거 자녀가 단독 상속</td><td>9억 원</td><td><b>6억 원</b>(한도)</td></tr>
<tr><td>반반 공동상속</td><td>4억 5천만 원</td><td><b>4억 5천만 원</b></td></tr>
<tr><td>동생이 단독 상속</td><td>0원</td><td><b>0원</b></td></tr>
</table></div>
<p>같은 집이라도 <b>누가 얼마만큼 상속받느냐</b>에 따라 공제가 최대 6억 원까지 차이 납니다. 다른 재산으로 동생 몫을 맞추는 방법도 상속재산 분할 협의에서 함께 검토해 보세요.</p>
<p class="small">※ 가상 사례입니다. 동거주택 공제는 일괄공제·배우자공제와 별도이지만, 상속공제 전체에는 한도가 있습니다(<a href="/column/412-inheritance-deduction-limit-prior-gift-renunciation.html">칼럼 412</a>).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>10년 동거는 <b>주민등록과 실제 거주</b>로 입증합니다. 중간에 주소를 옮긴 기간이 있으면 부득이한 사유에 해당하는지 확인하세요.</li>
<li>동거 기간 중 <b>다른 집을 가졌던 기간</b>이 있으면 1세대 1주택 요건을 따져야 합니다.</li>
<li>상속재산 분할 협의를 <b>신고기한 전</b>에 마무리하시는 것이 좋습니다. 신고기한이 지나 지분을 다시 나누면 증여 문제가 생길 수 있습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 피상속인·상속인 <b>주민등록초본</b>(10년 이상)</li>
<li>☐ 10년간 <b>세대 주택 보유 내역</b></li>
<li>☐ <b>상속재산 분할협의서</b>·상속등기 지분</li>
<li>☐ 주택 담보 채무 잔액 증명</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주민등록초본</td><td>동거 기간</td></tr>
<tr><td>등기부등본</td><td>1세대 1주택·상속 지분</td></tr>
<tr><td>분할협의서(안)</td><td>공제 극대화 분할 방법</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">함께 산 집을 형제와 나누면</div><div class="t">동거주택 공제는<br>내 지분만큼</div><div class="series">상속세 절세 series 30편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">백○○ 고객님</div><div class="say">어머니와 15년 산 집,<br>동생과 반반 상속해요.<br><span class="mk">6억 다 공제되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">고객님 <span class="hl">지분만큼</span><br>공제돼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">동거주택 상속공제</div><div class="h1" style="margin-top:8px">꼭 볼 세 가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">10년 이상 동거<br><span style="color:#1b5fa8">+ 1세대 1주택</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">무주택 또는<br><span style="color:#1f8a57">부모님과 공동 1주택</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">공동상속이면<br><span style="color:#c0392b">동거 자녀 지분만</span></div></div>
</div>
{FT(3, True, '상증법 제23조의2, 재산세과-97')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">상속세 신고 때<br>동거주택 공제를 빠뜨리면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">다시는 못 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 신고·신청을 안 했어도<br><b style="font-weight:900">적용받을 수 있어요</b></div>
{FT(4, True, '국세청 재산세과-50')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">9억 원 주택 (가상)</div><div class="h1" style="margin-top:8px">분할 방법별 공제</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">동거 자녀 단독</div><div class="amt" style="font-size:54px">6억</div></div>
 <div class="tile t-blue"><div class="who">반반 공동상속</div><div class="amt" style="font-size:54px">4.5억</div></div>
 <div class="tile t-red"><div class="who">동생 단독</div><div class="amt" style="font-size:54px">0원</div></div>
 <div class="tile t-blue"><div class="who">공제 한도</div><div class="amt" style="font-size:54px">6억</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">담보 채무 없다고 가정</div>
{FT(5, True, '서면-2022-상속증여-3987')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">반반 공동상속 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>주택가액</small><b style="font-size:54px">9억</b></div><div class="op">×</div><div class="bx"><small>동거 자녀 지분</small><b style="font-size:54px">1/2</b></div></div>
<div class="total" style="top:610px"><small>동거주택 상속공제</small><b>4억 5천만 원</b><span>단독 상속이면 6억 원(한도)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">분할 협의 전에<br><b style="color:#e0463c">공제액 비교</b></div>
{FT(6, True, '상속세 및 증여세법 제23조의2①')}</div>""",
CTA('함께 산 집을 상속받으신다면,', '<span class="hl">분할 방법</span>부터 상담하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
