import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 482
SERIES = '34'
SLUG = 'bequest-to-family-corporation-shareholder-inheritance-tax'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '유언으로 가족법인에 재산을 남기신다면 — 법인은 법인세를 내고, 주주인 자녀·손자(2026년 상속분부터 그 배우자도)가 지분만큼 상속세를 냅니다'
DESC = '영리법인이 유증·사인증여로 재산을 받으면 그 법인은 상속세 납부의무가 없지만(상증법 제3조의2①), 법인의 주주 중 상속인, 상속인의 배우자, 상속인의 직계비속 또는 그 배우자가 있으면 {법인이 받은 재산에 대한 상속세 상당액 − 받은 재산 × 10%} × 지분율만큼 상속세를 납부합니다(제3조의2②, 시행령 제3조②). 배우자 확대는 2026.1.1. 이후 상속개시분부터 적용되고(부칙 제21219호 제2조), 사인증여는 상속에 해당하므로 특정법인 거래 증여의제(제45조의5)는 적용하지 않습니다(재정경제부 재산세제과-837, 2026.5.11.). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제3조의2①②, 시행령 제3조②, 부칙 제21219호 제2조, 제45조의5, 재정경제부 재산세제과-837'
TAGS = ['상속세', '가족법인', '유증', '사인증여', '영리법인', '부산세무사']
ALTS = ['가족법인 유증 상속세 (표지)', '가족법인 유증 문의 (상담 질문)', '법인에 주면 상속세 없음 O·X 퀴즈', '누가 무엇을 내나 (목록)', '핵심 숫자 (숫자 타일)', '주주 상속세 계산 (계산식)', '가족법인 상속 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
자녀들이 주주인 <b>가족법인</b>에 유언으로 건물이나 예금을 넘기면 "법인은 상속세를 안 내니 절세가 된다"는 이야기를 듣곤 합니다. 절반만 맞는 말입니다. 법인은 상속세 대신 <b>법인세</b>를 내고, 그 법인의 <b>주주인 가족</b>이 따로 상속세를 낼 수 있습니다. 2026년부터 범위가 넓어진 부분까지 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>영리법인이 유증·사인증여로 받은 재산에 대해 <b>법인은 상속세 납부의무가 없고</b>(상증법 제3조의2①), 받은 재산은 법인의 <b>수익(법인세)</b>이 됩니다.</li><li>그 법인 주주 중 <b>상속인, 상속인의 배우자, 상속인의 직계비속(손자 등) 또는 그 배우자</b>가 있으면 {법인 몫 상속세 상당액 − 받은 재산 × 10%} × <b>지분율</b>만큼 <b>상속세</b>를 냅니다(제3조의2②, 시행령 제3조②). 배우자는 <b>2026.1.1. 이후 상속분</b>부터 추가됐습니다.</li><li>사인증여는 상속으로 보므로 가족법인에 대한 <b>특정법인 증여의제(제45조의5)는 적용되지 않습니다</b>(재정경제부 재산세제과-837).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제3조의2·제45조의5, 시행령 제3조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아들과 손자가 주주인 부동산 법인에 제 상가 건물을 유언으로 넘기려 합니다. 법인이 받으면 상속세가 없다던데 맞나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제3조의2①</td><td>상속인·수유자는 받은 재산 비율에 따라 상속세 납부. 단, <b>영리법인인 수유자·특별연고자는 제외</b></td></tr>
<tr><td>상증법 제3조의2②</td><td>수유자(특별연고자)가 영리법인이고 그 주주 중 <b>상속인, 상속인의 배우자, 상속인의 직계비속 또는 그 직계비속의 배우자</b>가 있으면 지분상당액을 그 주주가 납부</td></tr>
<tr><td>시행령 제3조②</td><td>지분상당액 = {영리법인이 받은 상속재산에 대한 상속세 상당액 − (영리법인이 받은 상속재산 × <b>10%</b>)} × 해당 주주의 지분율</td></tr>
<tr><td>부칙 제21219호 제2조</td><td>"배우자"를 더한 개정규정은 <b>2026.1.1. 이후 상속이 개시되는 경우</b>부터 적용</td></tr>
</table></div>
<p class="small">※ 10%를 빼 주는 것은 법인이 받은 재산에 대해 법인세를 낸다는 점을 고려한 것입니다.</p>

<h2>2. 정부 해석은 이렇습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>재정경제부 재산세제과-837<br>(2026.5.11.)</td><td>피상속인이 특정법인(가족법인)에 재산을 <b>사인증여</b>한 경우, 상증법은 사인증여를 "상속"에 포함하므로 <b>특정법인과의 거래를 통한 이익의 증여의제(제45조의5)는 적용할 수 없음</b> — 제3조의2②(2025.12.23. 개정)를 참고</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>아들 50%, 손자 50%가 주주인 가족법인에 상가 건물 5억 원을 유증했고, 전체 상속세 중 그 5억 원에 해당하는 상속세 상당액이 1억 5천만 원인 경우입니다.</p>
<div class="tbl"><table>
<tr><th>단계</th><th>금액</th></tr>
<tr><td>법인 몫 상속세 상당액</td><td>1억 5,000만 원</td></tr>
<tr><td>빼 주는 금액(5억 × 10%)</td><td>− 5,000만 원</td></tr>
<tr><td>주주 납부 대상</td><td>1억 원</td></tr>
<tr><td>아들(50%) 납부</td><td><b>5,000만 원</b></td></tr>
<tr><td>손자(50%) 납부</td><td><b>5,000만 원</b></td></tr>
</table></div>
<p>이와 별도로 법인은 받은 건물 5억 원을 수익으로 잡아 <b>법인세</b>를 냅니다.</p>
<p class="small">※ 가상 사례입니다. 상속세 상당액은 전체 상속재산·공제에 따라 달라지며, 손자 등 세대를 건너뛴 상속에는 할증(제27조)이 문제될 수 있으니 따로 검토해야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>주주가 <b>며느리·사위</b>라면 2026년 이후 상속분부터 납부 대상에 포함됩니다.</li>
<li>법인이 받은 재산은 상속공제 한도 계산에서 빠질 수 있어(상속인 아닌 자에 대한 유증) 전체 상속세가 늘어날 수 있습니다.</li>
<li>살아 계실 때 가족법인에 <b>증여</b>하면 특정법인 증여의제(1억 원 기준 등, <a href="/column/452-specific-corporation-deemed-gift-100m-threshold-aggregation.html">칼럼 452</a>)가 적용되는 등 규정이 달라집니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 유언장·사인증여 계약서</li>
<li>☐ 가족법인 주주명부(지분율, 주주의 가족관계)</li>
<li>☐ 유증 대상 재산의 평가 자료</li>
<li>☐ 법인 재무제표(법인세 영향)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부·가족관계증명서</td><td>납부의무 주주, 지분율</td></tr>
<tr><td>전체 상속재산 목록</td><td>상속세 상당액 안분</td></tr>
<tr><td>법인 결산서</td><td>수증이익 법인세</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">유언으로 가족법인에 재산을</div><div class="t">주주인 가족이<br>상속세를 내요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 회장님</div><div class="say">아들·손자 법인에<br>건물을 유언으로 주면<br><span class="mk">상속세 없죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">주주인 가족이<br><span class="hl">지분만큼</span> 내요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">가족법인에 유증하면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">아무도</span> 상속세를<br>내지 않는다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 주주인 상속인·<br><b style="font-weight:900">직계비속이 납부</b>해요</div>
{FT(3, True, '상증법 제3조의2②')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">가족법인에 유증하면</div><div class="h1" style="margin-top:8px">누가 무엇을?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">법인<br><span style="color:#1b5fa8">상속세 X · 법인세 O</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">주주인 자녀·손자<br><span style="color:#c0392b">지분만큼 상속세</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">주주인 며느리·사위<br><span style="color:#b36b12">2026년 상속분부터 포함</span></div></div>
</div>
{FT(4, True, '상증법 제3조의2, 부칙 제21219호')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">가족법인 유증</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">빼 주는 금액</div><div class="amt" style="font-size:50px">재산 10%</div></div>
 <div class="tile t-green"><div class="who">배우자 확대</div><div class="amt" style="font-size:50px">2026.1.1.~</div></div>
 <div class="tile t-orange"><div class="who">증여의제</div><div class="amt" style="font-size:50px">적용 X</div></div>
 <div class="tile t-violet"><div class="who">계산 기준</div><div class="amt" style="font-size:50px">지분율</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">사인증여도 상속으로 봐요</div>
{FT(5, True, '시행령 제3조②, 재산세제과-837')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">건물 5억 유증 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">주주 상속세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>상속세 상당액</small><b style="font-size:50px">1.5억</b></div><div class="op">−</div><div class="bx"><small>5억×10%</small><b style="font-size:50px">0.5억</b></div></div>
<div class="total" style="top:610px"><small>아들·손자 각 50%</small><b>각 5,000만 원</b><span>법인은 별도로 법인세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">유언 전에<br><b style="color:#e0463c">주주 구성부터 확인!</b></div>
{FT(6, True, '상증법 제3조의2②, 시행령 제3조②')}</div>""",
CTA('가족법인에 재산을 남기신다면,', '<span class="hl">주주 상속세</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
