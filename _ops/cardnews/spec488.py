import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 488
SERIES = '37'
SLUG = 'marriage-gift-deduction-repaid-then-married-later-reapply'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '혼인공제를 받았는데 2년 안에 결혼을 못 했다면 — 수정신고하면 가산세는 없고 이자상당액만, 나중에 실제로 결혼하면 혼인공제를 다시 받을 수 있습니다'
DESC = '혼인 전에 혼인 증여재산공제(1억 원)를 받았는데 증여일부터 2년 안에 혼인하지 않으면, 2년이 되는 날이 속하는 달의 말일부터 3개월 안에 수정신고하면 신고·납부 가산세 없이 이자상당액만 냅니다(상증법 제53조의2⑥, 시행령 제46조③④). 약혼자 사망·약혼해제 사유로 3개월 안에 재산을 돌려주면 처음부터 증여가 없던 것으로 봅니다(⑤). 이렇게 수정신고한 뒤 실제로 혼인해 요건을 갖추면 혼인공제를 다시 받을 수 있다는 것이 국세청 해석입니다(서면-2025-상속증여-0458). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제53조의2, 시행령 제46조, 국세청 서면-2025-상속증여-0458'
TAGS = ['증여세', '혼인공제', '결혼자금', '수정신고', '증여재산공제', '부산세무사']
ALTS = ['혼인공제 재적용 (표지)', '결혼이 미뤄진 경우 문의 (상담 질문)', '한 번 취소되면 끝 O·X 퀴즈', '상황별 처리 (목록)', '핵심 숫자 (숫자 타일)', '수정신고 세액 예시 (계산 예시)', '증여세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
결혼을 앞두고 부모님께 자금을 받으면서 <b>혼인 증여재산공제 1억 원</b>을 미리 받는 분이 많습니다. 그런데 사정이 생겨 <b>2년 안에 혼인신고를 못 하는</b> 경우도 있지요. 이때 어떻게 정리해야 하는지, 그리고 나중에 실제로 결혼하면 혼인공제를 <b>다시 받을 수 있는지</b> 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>혼인 전에 공제를 받고 증여일부터 <b>2년 안에 혼인하지 않으면</b>, 2년이 되는 날이 속하는 달의 말일부터 <b>3개월 안에 수정신고</b>하면 가산세 없이 <b>이자상당액</b>만 더해 냅니다.</li><li>약혼자 사망·약혼해제 사유 등으로 <b>3개월 안에 돌려주면</b> 처음부터 증여가 없던 것으로 봅니다.</li><li>수정신고로 정리한 뒤 <b>실제로 혼인</b>해 요건을 갖추면 혼인공제를 <b>다시 받을 수 있습니다</b>(서면-2025-상속증여-0458).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제53조의2, 시행령 제46조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2년 전에 결혼자금으로 1억 5천만 원을 받고 혼인공제를 받았는데, 결혼이 미뤄졌습니다. 세금을 다시 내야 하나요? 나중에 결혼하면 공제를 또 받을 수 있나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제53조의2①</td><td>직계존속에게 <b>혼인일(혼인관계증명서상 신고일) 전후 2년 이내</b>에 증여받으면 일반 공제와 별개로 <b>1억 원</b> 공제(평생 1억 원 한도, 출산공제와 합쳐 1억 원)</td></tr>
<tr><td>같은 조 ⑤</td><td>공제 후 약혼자 사망 등 부득이한 사유가 생겨 그 사유가 생긴 달의 말일부터 <b>3개월 이내에 증여자에게 반환</b>하면 처음부터 증여가 없던 것으로 봄</td></tr>
<tr><td>같은 조 ⑥</td><td>혼인 전에 공제를 받고 증여일(여러 번이면 최초 증여일)부터 <b>2년 이내에 혼인하지 않은 경우</b>, 2년이 되는 날이 속하는 달의 말일부터 <b>3개월이 되는 날까지 수정신고·기한 후 신고</b>하면 가산세를 부과하지 않고 이자상당액을 가산</td></tr>
<tr><td>같은 조 ⑦</td><td>혼인이 <b>무효</b>가 된 경우: 판결 확정일이 속하는 달의 말일부터 3개월까지 신고하면 같은 방식</td></tr>
<tr><td>시행령 제46조②③④</td><td>부득이한 사유 = 약혼자 사망, 민법 제804조 제1호~제7호 약혼해제 사유 등 / 신고불성실·납부지연 가산세 면제 / 이자상당액 = 증여세액 × 당초 신고기한 다음 날부터 신고일까지 기간 × 정해진 이자율</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2025-상속증여-0458<br>(2025.7.9.)</td><td>혼인공제를 받은 거주자가 증여일부터 2년 이내에 혼인하지 않아 제53조의2⑥에 따라 증여세와 이자상당액을 수정신고·납부한 경우로서, <b>이후 실제 혼인</b>하여 같은 조 ①의 요건을 충족하면 <b>혼인 증여재산공제를 적용받을 수 있음</b></td></tr>
</table></div>

<h2>3. 수정신고하면 이만큼 냅니다 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>당초 신고</th><th>수정신고</th></tr>
<tr><td>아버지에게 받은 금액</td><td>1억 5천만 원</td><td>1억 5천만 원</td></tr>
<tr><td>직계존속 공제</td><td>5천만 원</td><td>5천만 원</td></tr>
<tr><td>혼인공제</td><td>1억 원</td><td><b>0원</b></td></tr>
<tr><td>과세표준</td><td>0원</td><td>1억 원</td></tr>
<tr><td>산출세액(10%)</td><td>0원</td><td><b>1,000만 원 + 이자상당액</b></td></tr>
</table></div>
<p class="small">※ 2024년 1월 증여라면 2년이 되는 달(2026년 1월)의 말일부터 3개월인 <b>2026.4.30.</b>까지 수정신고합니다. 이후 혼인하면서 새로 증여받을 때는 10년 이내 같은 분(부모님)의 증여가 합산되고 이미 낸 세액은 빼 주므로, 증여 전에 함께 계산해 보시는 것이 좋습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>혼인일은 <b>혼인관계증명서상 신고일</b>입니다. 식을 올렸어도 신고를 안 했다면 혼인 전입니다.</li>
<li>기한을 넘겨 신고하면 <b>가산세 면제를 받지 못합니다</b>. 달력에 기한을 꼭 표시해 두세요.</li>
<li>약혼해제처럼 부득이한 사유라면 <b>3개월 안에 돌려주는 방법</b>도 비교해 보세요.</li>
<li>혼인·출산공제의 기본은 <a href="/column/02-marriage-birth-gift-deduction.html">칼럼 02</a>, 사례는 <a href="/column/187-marriage-birth-gift-deduction-cases.html">칼럼 187</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 당초 증여세 신고서</li>
<li>☐ 증여일·이체 내역</li>
<li>☐ 혼인관계증명서(혼인 후)</li>
<li>☐ 약혼해제 사유 증빙(해당 시)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>당초 신고서</td><td>공제 적용 내역</td></tr>
<tr><td>10년 증여 내역</td><td>합산·기납부세액</td></tr>
<tr><td>결혼 예정일</td><td>재적용 가능 시기</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">결혼이 미뤄졌다면</div><div class="t">혼인공제<br>다시 받을 수 있어요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 님</div><div class="say">혼인공제 받았는데<br>결혼이 미뤄졌어요.<br><span class="mk">이제 어떻게 하죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">기한 안에 수정신고,<br><span class="hl">가산세는 없어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">혼인공제가 한 번<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">취소되면</span> 다시는<br>못 받는다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 실제로 결혼하면<br><b style="font-weight:900">다시 받을 수 있어요</b></div>
{FT(3, True, '서면-2025-상속증여-0458')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상황별로 이렇게</div><div class="h1" style="margin-top:8px">혼인공제 사후관리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">약혼해제 등 사유<br>3개월 내 반환 → 없던 일</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">2년 내 미혼인<br>기한 내 수정신고</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">이후 실제 혼인<br><span style="color:#2456b3">혼인공제 재적용</span></div></div>
</div>
{FT(4, True, '상증법 제53조의2⑤⑥')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">혼인공제</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">공제 금액</div><div class="amt">1억</div></div>
 <div class="tile t-green"><div class="who">혼인 전후</div><div class="amt">2년</div></div>
 <div class="tile t-orange"><div class="who">수정신고 기한</div><div class="amt" style="font-size:50px">+3개월</div></div>
 <div class="tile t-violet"><div class="who">가산세</div><div class="amt">면제</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">대신 이자상당액은 더해서 내요</div>
{FT(5, True, '상증법 제53조의2, 시행령 제46조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">1억 5천만 원 증여 예시</div><div class="h1" style="font-size:62px;margin-top:6px">수정신고하면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>당초 세액</small><b style="font-size:50px">0원</b></div><div class="op">→</div><div class="bx"><small>수정신고</small><b style="font-size:50px">1,000만</b></div></div>
<div class="total" style="top:610px"><small>2024년 1월 증여라면</small><b>2026.4.30.까지</b><span>+ 이자상당액 (가산세 없음)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">기한을 넘기면<br><b style="color:#e0463c">가산세가 붙어요!</b></div>
{FT(6, True, '상증법 제53조의2⑥')}</div>""",
CTA('결혼자금 증여를 받으셨다면,', '<span class="hl">혼인 기한</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
