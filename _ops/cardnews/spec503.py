import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 503
SERIES = '39'
SLUG = 'daughter-in-law-substitute-heir-cohabitation-house-deduction'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '남편을 먼저 떠나보내고 시부모님을 모셔 온 며느리 — 지금은 동거주택 상속공제(최대 6억 원)를 받을 수 있습니다, 2022년 전 결정분은 헌법재판소도 합헌'
DESC = '동거주택 상속공제는 10년 이상 한 주택에서 피상속인과 동거한 직계비속 상속인에게 주택가액(채무 차감)의 100%, 최대 6억 원을 공제합니다. 2021.12.21. 개정으로 민법 제1003조제2항에 따라 대습상속인이 된 직계비속의 배우자(며느리·사위)도 대상에 포함되었고, 2022.1.1. 이후 결정·경정하는 분부터 적용합니다(부칙 제18591호 제3조). 그 전 구법이 직계비속으로 한정한 것은 헌법재판소가 합헌으로 결정했습니다(2021헌바373, 2026.9.17.). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제23조의2, 부칙 제18591호 제3조, 민법 제1003조②, 헌법재판소 2021헌바373'
TAGS = ['상속세', '동거주택상속공제', '며느리', '대습상속', '헌법재판소', '부산세무사']
ALTS = ['며느리 동거주택 공제 (표지)', '시아버지 모신 며느리 문의 (상담 질문)', '며느리는 절대 불가 O·X 퀴즈', '공제 요건 (목록)', '핵심 숫자 (숫자 타일)', '헌재 사건 금액 (예시)', '상속세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
남편이 먼저 세상을 떠난 뒤에도 <b>시아버지를 모시고 한집에서 오래 산 며느리</b>는 시아버지가 돌아가시면 남편 몫을 대신 상속받는 <b>대습상속인</b>이 됩니다. 이때 <b>동거주택 상속공제</b>를 받을 수 있을까요? 법이 바뀌어 지금은 받을 수 있지만, 예전 규정이 적용된 사건에서는 받지 못했고 헌법재판소는 그 규정이 <b>합헌</b>이라고 결정했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>동거주택 상속공제는 10년 이상 한 주택에서 함께 산 상속인이 그 집을 받으면 주택가액의 <b>100%, 최대 6억 원</b>을 공제합니다(상증법 제23조의2).</li><li>2021.12.21. 개정으로 <b>대습상속인이 된 직계비속의 배우자(며느리·사위)</b>도 대상이 되었고, <b>2022.1.1. 이후 결정·경정</b>하는 분부터 적용합니다.</li><li>그 전 구법은 직계비속만 대상이었고, 헌법재판소는 이를 <b>합헌</b>으로 결정했습니다(2021헌바373, 2026.9.17.).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제23조의2, 부칙 제18591호 제3조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"남편이 10년 전에 세상을 떠났고, 그 뒤로도 시아버님을 모시고 시댁에서 살았습니다. 시아버님이 돌아가셔서 제가 그 집을 상속받는데, 동거주택 공제가 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제23조의2①</td><td>다음을 모두 갖추면 상속주택가액(담보된 피상속인 채무 차감)의 <b>100%, 최대 6억 원</b> 공제<br>1. 피상속인과 상속인(<b>직계비속</b> 및 <b>민법 제1003조②에 따라 상속인이 된 그 직계비속의 배우자</b>로 한정)이 상속개시일부터 소급해 <b>10년 이상</b> 계속 하나의 주택에서 동거(상속인이 미성년자인 기간 제외)<br>2. 그 10년 이상 1세대를 구성하며 1세대1주택(무주택 기간 포함)<br>3. 상속개시일 현재 무주택자이거나 피상속인과 공동으로 1세대1주택을 보유한, 동거한 상속인이 상속받은 주택</td></tr>
<tr><td>부칙 제18591호 제3조</td><td>위 제1호 개정규정(직계비속의 배우자 추가)은 2022.1.1. 전에 상속이 개시되었더라도 <b>2022.1.1. 이후 과세표준과 세액을 결정 또는 경정하는 경우에도 적용</b></td></tr>
<tr><td>민법 제1003조②</td><td>(참고) 상속개시 전에 사망한 직계비속 등의 배우자는 그 직계비속과 같은 순위로 공동상속인이 되고, 단독이면 단독상속인이 됨(대습상속)</td></tr>
</table></div>

<h2>2. 헌법재판소는 이렇게 판단했습니다</h2>
<div class="tbl"><table>
<tr><th>결정</th><th>내용</th></tr>
<tr><td>헌법재판소 2021헌바373<br>(2026.9.17.)</td><td>1998년부터 시아버지와 함께 살았고 2014년 남편 사망 뒤에도 계속 모신 며느리가 2017.12. 시아버지 사망으로 대습상속인으로서 주택을 상속, 동거주택 공제 455,400,000원을 적용해 신고 → 세무서가 2019.12. 직계비속이 아니라는 이유로 상속세 182,080,000원과 가산세를 추징 → 행정소송 패소(대법원 2021두59748) → <b>구법(2019.12.31. 개정 전)의 "직계비속인 경우로 한정" 부분은 헌법에 위반되지 않음</b></td></tr>
</table></div>

<h2>3. 나는 어디에 해당할까요</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>며느리(대습상속인)의 동거주택 공제</th></tr>
<tr><td>2022.1.1. 이후 결정·경정</td><td><b>가능</b>(다른 요건 충족 시)</td></tr>
<tr><td>2022.1.1. 전에 결정이 끝난 사건</td><td>구법 적용 → <b>불가</b>(헌재 합헌)</td></tr>
<tr><td>남편이 살아 있는 며느리</td><td>상속인이 아니므로 <b>해당 없음</b></td></tr>
</table></div>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>10년 동거</b>와 <b>1세대1주택</b> 요건을 증명할 주민등록초본, 주택 보유 이력을 준비하세요.</li>
<li>며느리가 상속개시일 현재 <b>다른 주택을 갖고 있으면</b> 공제를 받을 수 없습니다.</li>
<li>동거주택 공제의 기본은 <a href="/column/14-cohabitation-house-deduction.html">칼럼 14</a>, 공제가 안 되는 사례는 <a href="/column/473-cohabitation-house-deduction-not-allowed-cases.html">칼럼 473</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 가족관계증명서(남편 사망·대습상속 관계)</li>
<li>☐ 주민등록초본(10년 동거)</li>
<li>☐ 주택 등기부·보유 이력</li>
<li>☐ 상속재산 분할협의서</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서</td><td>대습상속인 여부</td></tr>
<tr><td>주민등록초본</td><td>동거 기간</td></tr>
<tr><td>주택 평가 자료</td><td>공제액(최대 6억)</td></tr>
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
<div class="cv-txt"><div class="kick">시부모님 모신 며느리</div><div class="t">동거주택 공제<br>받을 수 있어요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님(며느리)</div><div class="say">남편 먼저 보내고<br>시아버님 모셨어요.<br><span class="mk">공제 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">대습상속인이면<br><span class="hl">지금은 가능해요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">며느리는 어떤 경우에도<br>동거주택 공제를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">못 받는다</span>?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 대습상속인이면<br><b style="font-weight:900">2022년부터 가능해요</b></div>
{FT(3, True, '상증법 제23조의2①1호')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">동거주택 공제 요건</div><div class="h1" style="margin-top:8px">세 가지 모두</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3a6fd8">①</div><div class="tx">10년 이상<br>한 주택에서 동거</div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">그동안 계속<br>1세대1주택</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">상속인이 무주택,<br>동거한 그 집 상속</div></div>
</div>
{FT(4, True, '상증법 제23조의2①')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">동거주택 상속공제</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">공제율</div><div class="amt">100%</div></div>
 <div class="tile t-green"><div class="who">한도</div><div class="amt">6억</div></div>
 <div class="tile t-orange"><div class="who">동거 기간</div><div class="amt">10년</div></div>
 <div class="tile t-violet"><div class="who">며느리 적용</div><div class="amt" style="font-size:46px">2022년~</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">2022.1.1. 이후 결정·경정분부터예요</div>
{FT(5, True, '부칙 제18591호 제3조')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">헌재 2021헌바373 사건</div><div class="h1" style="font-size:62px;margin-top:6px">구법이 적용되어</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>신고한 공제</small><b style="font-size:46px">4억 5,540만</b></div><div class="op">→</div><div class="bx"><small>추징 상속세</small><b style="font-size:46px">1억 8,208만</b></div></div>
<div class="total" style="top:610px"><small>2019년 결정 · 구법 적용</small><b>합헌 결정</b><span>가산세 별도 · 지금 법은 며느리도 대상</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">가족관계부터<br><b style="color:#e0463c">확인하세요!</b></div>
{FT(6, True, '헌법재판소 2021헌바373')}</div>""",
CTA('시부모님을 모시고 사신다면,', '<span class="hl">동거주택 공제</span>를 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
