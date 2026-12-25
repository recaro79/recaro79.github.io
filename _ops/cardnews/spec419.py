import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 419
SERIES = '56'
SLUG = 'coop-deposit-equity-interest-tax-5-9-percent-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '농협·신협·새마을금고 예탁금과 출자금, 세금이 달라졌습니다 — 2026년 가입분은 5%, 2027년부터는 9%, 농·수·산림조합 조합원과 총급여 7천만 원 이하 등은 2028년 말 가입분까지 비과세(예탁금 3천만 원·출자금 2천만 원 한도)'
DESC = '조세특례제한법 제89조의3에 따라 농·수·산림조합, 신용협동조합, 새마을금고의 조합원·회원 등의 예탁금(1인당 합계 3천만 원 이하) 이자는 2025년 말 가입분까지 비과세, 2026년 가입분 5%, 2027년 이후 가입분 9%로 분리과세하며 개인지방소득세는 없습니다. 출자금(1인당 2천만 원 이하) 배당소득도 같은 방식입니다(제88조의5). 다만 농·수·산림조합 조합원이나 직전 연도 총급여 7천만 원 이하(근로소득만 있는 경우 등)·종합소득금액 6천만 원 이하인 분은 2026.1.1.~2028.12.31. 가입·출자분이 비과세이고, 소득기준으로 적용받으려면 세무서 소득확인증명서를 조합에 내야 합니다(시행령 제82조의5·제83조의3). 2026-12-25 현행 법령 기준.'
OGDESC = '조특법 제88조의5·제89조의3(2027.1.1. 시행본 대조), 시행령 제82조의5·제83조의3'
TAGS = ['조합예탁금', '출자금', '새마을금고', '신협', '비과세', '부산세무사']
ALTS = ['조합 예탁금·출자금 세금 (표지)', '조합 예탁금·출자금 세금 (상담 질문)', '조합 예탁금·출자금 세금 (가입 시기별 세율)', '조합 예탁금·출자금 세금 (O·X 퀴즈)', '조합 예탁금·출자금 세금 (계산 예시)', '조합 예탁금·출자금 세금 (비과세 대상)', '조합 예탁금·출자금 세금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
동네 <b>농협·수협·신협·새마을금고</b>에 예금(예탁금)을 넣으면 이자에 세금이 거의 없다는 말, 많이 들어 보셨을 겁니다. 이 혜택이 <b>2026년부터 단계적으로 줄어들고</b> 있습니다. 2025년까지 가입한 예탁금은 비과세였지만, <b>2026년 가입분은 5%, 2027년부터 가입하는 분은 9%</b>의 세금을 냅니다. 다만 <b>조합원이거나 소득이 일정 금액 이하</b>인 분은 2028년 말 가입분까지 비과세가 이어집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>조합 <b>예탁금</b>(모든 조합 합쳐 1인당 <b>3천만 원</b>까지) 이자와 <b>출자금</b>(1인당 <b>2천만 원</b>까지) 배당은 <b>가입(출자) 시기</b>에 따라 세율이 정해집니다: 2025년까지 <b>비과세</b> → 2026년 <b>5%</b> → 2027년 이후 <b>9%</b>(분리과세).</li><li><b>농협·수협·산림조합 조합원</b>이나 직전 연도 <b>총급여 7천만 원 이하</b>(근로소득만 있는 경우 등)·<b>종합소득금액 6천만 원 이하</b>인 분은 2026~2028년 가입분도 <b>비과세</b>입니다.</li><li>소득기준으로 비과세를 받으려면 세무서에서 <b>소득확인증명서</b>를 받아 조합에 내야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제88조의5·제89조의3, 시행령 제82조의5·제83조의3 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"새마을금고 예금이 만기가 돼서 다시 넣으려고 하는데, 직원분이 내년부터는 세금이 9%라고 하네요. 올해 안에 넣는 게 나을까요?"</div>

<h2>1. 대상이 되는 조합과 한도</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>대상 조합</td><td>농업협동조합, 수산업협동조합, 산림조합, 신용협동조합, 새마을금고 (시행령 제82조의5①)</td></tr>
<tr><td>가입 자격</td><td>조합원·준조합원·계원·준계원·회원 (예탁금은 가입 당시 <b>19세 이상</b> 거주자)</td></tr>
<tr><td>예탁금 한도</td><td>모든 조합 예탁금 합계 <b>1인당 3천만 원</b> 이하 (시행령 제83조의3①)</td></tr>
<tr><td>출자금 한도</td><td>모든 조합 출자금 합계 <b>1인당 2천만 원</b> 이하 (시행령 제82조의5①)</td></tr>
</table></div>

<h2>2. 가입 시기별 세금</h2>
<div class="tbl"><table>
<tr><th>가입·출자 시기</th><th>일반 가입자</th><th>조합원·소득기준 충족자</th></tr>
<tr><td>2025년 12월 31일까지</td><td><b>비과세</b></td><td><b>비과세</b></td></tr>
<tr><td>2026년</td><td><b>5%</b></td><td><b>비과세</b></td></tr>
<tr><td>2027년~2028년</td><td><b>9%</b></td><td><b>비과세</b></td></tr>
<tr><td>2029년</td><td>9%</td><td>5%</td></tr>
<tr><td>2030년 이후</td><td>9%</td><td>9%</td></tr>
</table></div>
<p class="small">※ 조특법 제89조의3①②(예탁금 이자), 제88조의5①②(출자금 배당·이용고배당). 모두 <b>분리과세</b>라 금융소득 종합과세(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>)에 더하지 않으며, 예탁금 이자에는 개인지방소득세도 붙지 않습니다. 2026.12.22. 개정 세법에서 이 조문의 세율·기한은 바뀌지 않았습니다(2027.1.1. 시행본 대조).</p>

<h2>3. 비과세가 이어지는 분 (조특법 제88조의5②1호)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>요건</th><th>확인 방법</th></tr>
<tr><td>조합원</td><td><b>농협·수협·산림조합</b>의 조합원 (신협·새마을금고 회원은 해당 없음)</td><td>조합원 자격</td></tr>
<tr><td>근로자</td><td>직전 과세기간 <b>총급여 7천만 원 이하</b>(근로소득만 있거나, 근로소득과 분리과세 소득만 있는 분)</td><td rowspan="2">세무서 <b>소득확인증명서</b>를 조합에 제출 (시행령 제82조의5③, 제83조의3②)</td></tr>
<tr><td>그 밖의 분</td><td>직전 과세기간 종합소득금액 <b>6천만 원 이하</b>(총급여 7천만 원 초과 근로소득이 있으면 제외)</td></tr>
</table></div>

<h2>4. 계산 예시 (가상 사례)</h2>
<p>예탁금 <b>3천만 원</b>, 연 이자율 3%로 1년에 이자 <b>90만 원</b>을 받는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>가입 시기·대상</th><th>세율</th><th>세금</th></tr>
<tr><td>조합원·소득기준 충족자(2026~2028년 가입)</td><td>비과세</td><td><b>0원</b></td></tr>
<tr><td>일반 가입자, 2026년 가입</td><td>5%</td><td>4만 5천 원</td></tr>
<tr><td>일반 가입자, 2027년 가입</td><td>9%</td><td>8만 1천 원</td></tr>
<tr><td>(비교) 일반 은행 정기예금</td><td>15.4%(소득세 14% + 지방소득세)</td><td>13만 8,600원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 이자율은 조합마다 다릅니다.</p>

<h2>5. 확인하실 점</h2>
<ul>
<li>한도 3천만 원(예탁금)·2천만 원(출자금)은 <b>여러 조합을 합친 금액</b>입니다. 넘는 부분은 일반 과세(15.4%)입니다.</li>
<li>세율은 <b>가입(출자)한 시기</b> 기준입니다. 만기 후 다시 넣으면 새로 가입한 해의 세율이 적용될 수 있으니 조합에 확인하세요.</li>
<li>소득기준 비과세는 <b>직전 연도</b> 소득으로 판단합니다. 2027년 1~2월 가입이라면 2026년 소득 확인이 늦을 수 있어, 조합이 국세청 확인 결과를 다음 해 2월 말까지 통보받는 절차가 있습니다(시행령 제82조의5④⑤).</li>
<li>세금 혜택이 있는 다른 통장(ISA·개인투자용국채)은 <a href="/column/251-isa-account-tax-free-limit.html">칼럼 251</a>, <a href="/column/402-individual-investment-government-bond-separate-tax.html">칼럼 402</a>를 보세요.</li>
</ul>

<h2>6. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 내가 가진 모든 조합의 <b>예탁금·출자금 합계</b> 확인</li>
<li>☐ 농협·수협·산림조합 <b>조합원 여부</b> 확인</li>
<li>☐ 총급여 7천만 원 이하 등이면 홈택스·세무서에서 <b>소득확인증명서</b> 발급</li>
<li>☐ 가입(재예치) 날짜와 적용 세율을 통장·약정서로 확인</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>조합 예탁금·출자금 통장</td><td>가입일·금액·한도</td></tr>
<tr><td>직전 연도 원천징수영수증·종합소득세 신고서</td><td>소득기준 충족 여부</td></tr>
<tr><td>다른 금융소득 내역</td><td>종합과세 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe08a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">농협·신협·새마을금고 예금</div><div class="t">2027년 가입부터<br>세금 9%</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">오○○ 고객님</div><div class="say">새마을금고 예금 만기,<br>내년부터 세금 9%래요.<br><span class="mk">올해 넣을까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">소득 7천만 원 이하면<br><span class="hl">2028년까지 비과세</span></div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">세율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">가입 시기가 세율을 정해요</div><div class="h1" style="margin-top:8px">일반 가입자 세율</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-green"><div class="who">2025년까지 가입</div><div class="amt" style="font-size:56px">비과세</div></div>
 <div class="tile t-blue"><div class="who">2026년 가입</div><div class="amt">5<small>%</small></div></div>
 <div class="tile t-red"><div class="who">2027년부터 가입</div><div class="amt">9<small>%</small></div></div>
 <div class="tile t-blue"><div class="who">한도(예탁·출자)</div><div class="amt" style="font-size:48px">3천·2천만</div></div>
</div>
{FT(3, True, '조특법 제88조의5①·제89조의3①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">새마을금고 회원이면<br>소득과 상관없이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">계속 비과세다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 조합원 비과세는 <b style="font-weight:900">농·수·산림조합</b>만,<br>신협·금고는 소득기준 충족 시</div>
{FT(4, True, '조특법 제88조의5②, 시행령 제82조의5②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">예탁금 3천만 원·이자 90만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">이자 세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년 가입 9%</small><b style="color:#2fa36b;font-size:54px">8.1만</b></div><div class="op">vs</div><div class="bx"><small>일반 예금 15.4%</small><b style="font-size:54px">13.86만</b></div></div>
<div class="total" style="top:610px"><small>조합원·소득기준 충족자</small><b>0원(비과세)</b><span>2026~2028년 가입분</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">예탁금 이자에는<br><b style="color:#e0463c">지방소득세도 없어요</b></div>
{FT(5, True, '조특법 제89조의3')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2028년 가입분까지</div><div class="h1" style="margin-top:8px">비과세 대상</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">농협·수협·산림조합<br><span style="color:#1f8a57">조합원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">직전 연도 총급여<br><span style="color:#1b5fa8">7천만 원 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">직전 연도 종합소득금액<br><span style="color:#c0392b">6천만 원 이하</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">②·③은 소득확인증명서를 조합에 내세요!</div>
{FT(6, True, '조특법 제88조의5②1호, 시행령 제83조의3②')}</div>""",
CTA('조합 예금·출자금이 있으시다면,', '<span class="hl">비과세 대상</span>인지 확인!', '2026.12.25'),
]
