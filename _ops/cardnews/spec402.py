import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 402
SLUG = 'individual-investment-government-bond-separate-tax'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '개인투자용국채, 세금은 어떻게 될까요 — 전용계좌로 2027년 말까지 사서 만기(5년 이상)까지 보유하면 매입액 2억 원까지 이자에 14% 분리과세, 금융소득 종합과세에 합산하지 않습니다'
DESC = '조세특례제한법 제91조의23과 시행령 제93조의9에 따라 거주자가 1인 1계좌인 개인투자용국채 전용계좌로 2027.12.31.까지 개인투자용국채를 매입하고, 발행일부터 만기일까지 5년 이상인 국채를 만기까지 보유하면 총 2억 원까지의 매입금액에서 생긴 이자소득에 14% 세율을 적용하고 종합소득과세표준에 합산하지 않습니다. 상속·유증·강제집행으로 이전받으면 이전 전 보유기간을 이어서 봅니다. 2026-12-25 현행 법령 기준.'
OGDESC = '조세특례제한법 제91조의23, 시행령 제93조의9'
TAGS = ['개인투자용국채', '분리과세', '금융소득종합과세', '국채투자', '절세상품', '부산세무사']
ALTS = ['개인투자용국채 분리과세 (표지)', '개인투자용국채 분리과세 (상담 질문)', '개인투자용국채 분리과세 (요건)', '개인투자용국채 분리과세 (O·X 퀴즈)', '개인투자용국채 분리과세 (세금 예시)', '개인투자용국채 분리과세 (주의할 점)', '개인투자용국채 분리과세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
은퇴 자금이나 목돈을 안전하게 굴리려고 <b>개인투자용국채</b>를 알아보시는 분이 많습니다. 정부가 개인에게 직접 파는 장기 국채인데, 세금 면에서도 혜택이 있습니다. 요건을 갖추면 이자에 <b>14%만 떼고 끝(분리과세)</b>나서, 이자·배당이 많아 <b>금융소득 종합과세</b>가 걱정되는 분께 특히 도움이 됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>1인 1계좌</b> 개인투자용국채 <b>전용계좌</b>로 <b>2027.12.31.까지</b> 매입해야 합니다.</li><li>발행일부터 만기일까지 <b>5년 이상</b>인 국채를 <b>만기까지 보유</b>하면, 매입액 <b>총 2억 원까지</b>의 이자에 <b>14% 분리과세</b>합니다.</li><li>분리과세된 이자는 <b>종합소득과세표준에 합산하지 않습니다</b>. 상속·유증으로 받으면 돌아가신 분의 보유기간을 이어서 봅니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제91조의23, 시행령 제93조의9 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"정기예금 이자에 배당까지 있어서 매년 금융소득 종합과세 대상이 됩니다. 개인투자용국채를 사면 이자가 따로 과세된다던데, 얼마까지 되나요?"</div>

<h2>1. 분리과세 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>누가</td><td><b>거주자</b></td><td>조특법 제91조의23①</td></tr>
<tr><td>계좌</td><td>1명당 1개, 개인투자용국채 매입에만 쓰는 <b>전용계좌</b>(매입대금·원금 상환·이자 지급 용도)</td><td>같은 항 1·2호, 시행령 제93조의9④</td></tr>
<tr><td>매입 기한</td><td><b>2027년 12월 31일</b>까지 매입</td><td>조특법 제91조의23①</td></tr>
<tr><td>보유</td><td>발행일부터 만기일까지 <b>5년 이상</b>인 국채를 <b>발행일부터 만기일까지</b> 보유</td><td>시행령 제93조의9①</td></tr>
<tr><td>한도</td><td>매입액 <b>총 2억 원</b>까지에서 생긴 이자</td><td>조특법 제91조의23①</td></tr>
<tr><td>세율</td><td><b>14%</b>, 종합소득과세표준에 <b>합산하지 않음</b>(지방소득세 별도)</td><td>같은 항</td></tr>
</table></div>
<p class="small">※ 2억 원 한도는 각 국채의 액면금액을 <b>만기일이 먼저 오는 순서</b>(같으면 이자율이 높은 것부터)로 더해 계산합니다. 상속·유증으로 받은 국채는 본인이 산 국채와 <b>따로</b> 계산합니다(시행령 제93조의9③).</p>

<h2>2. 세금 예시 (가상 사례)</h2>
<p>10년물 개인투자용국채를 <b>1억 원</b> 매입해 만기까지 보유하고, 만기에 받는 이자가 <b>4,000만 원</b>이라고 가정합니다(실제 이자는 발행 조건에 따라 다릅니다).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>이자소득</td><td>4,000만 원</td></tr>
<tr><td>분리과세 소득세(14%)</td><td><b>560만 원</b>(지방소득세 별도)</td></tr>
<tr><td>종합소득 합산 여부</td><td><b>합산하지 않음</b> → 다른 금융소득·사업소득 세율에 영향 없음</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 금융소득 종합과세의 일반 원리는 <a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>을 보세요.</p>

<h2>3. 주의할 점</h2>
<ul>
<li><b>만기 전에 팔거나 중도에 환매</b>하면 "만기까지 보유" 요건을 채우지 못해 분리과세 특례를 받을 수 없습니다(구체적인 중도 환매 조건은 국채 발행 공고를 확인하세요).</li>
<li>만기까지 기간이 <b>5년 미만</b>인 국채는 대상이 아닙니다.</li>
<li>2억 원을 넘게 산 부분의 이자는 일반 이자소득으로 과세됩니다.</li>
<li>다른 절세 계좌(ISA 등)와 비교해 보세요(<a href="/column/251-isa-account-tax-free-limit.html">칼럼 251</a>, <a href="/column/366-business-growth-fund-bdc-account-9pct-2027.html">칼럼 366</a>).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>전용계좌</b>를 먼저 개설하세요(1인 1계좌).</li>
<li>☐ 매입 국채의 <b>발행일·만기일</b>(5년 이상인지)을 확인하세요.</li>
<li>☐ 2027년 말까지 매입분만 대상이니 <b>매입 시기</b>를 계획하세요.</li>
<li>☐ 가족 명의로 나눠 사실 때는 자금 출처(증여 여부)도 함께 검토하세요(<a href="/column/81-borrowed-name-account-gift.html">칼럼 81</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>전용계좌 거래내역</td><td>매입일·매입액</td></tr>
<tr><td>국채 발행 조건(만기·이자율)</td><td>5년 이상 여부·이자</td></tr>
<tr><td>다른 금융소득 원천징수영수증</td><td>종합과세 비교</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">개인투자용국채 이자</div><div class="t">2억 원까지<br>14% 분리과세</div><div class="series">종합소득세 절세 series 52편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">백○○ 고객님</div><div class="say">매년 금융소득<br>종합과세 대상이에요.<br><span class="mk">국채 이자는요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 갖추면<br><span class="hl">14%로 끝</span>나요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">개인투자용국채</div><div class="h1" style="margin-top:8px">분리과세 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">1인 1계좌<br><span style="color:#1b5fa8">전용계좌로 매입</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2027.12.31.까지<br><span style="color:#1f8a57">매입</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">만기 5년 이상 국채를<br><span style="color:#c0392b">만기까지 보유</span></div></div>
</div>
{FT(3, True, '조특법 제91조의23①, 시행령 제93조의9')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">중간에 팔아도<br>14% 분리과세를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">받을 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 발행일부터<br><b style="font-weight:900">만기일까지 보유</b>해야 해요.</div>
{FT(4, True, '조특법 시행령 제93조의9①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1억 매입, 만기 이자 4천만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 예시</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>이자</small><b style="font-size:54px">4,000만</b></div><div class="op">×</div><div class="bx"><small>분리과세</small><b style="color:#2fa36b;font-size:54px">14%</b></div></div>
<div class="total" style="top:610px"><small>소득세</small><b>560만 원</b><span>종합소득에 합산 안 함 · 지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">2억 원 넘게 산 부분은<br><b style="color:#e0463c">일반 과세</b></div>
{FT(5, True, '조특법 제91조의23①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">알아 두세요</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">만기 5년 미만<br><span style="color:#1b5fa8">국채는 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2억 한도는 만기<br><span style="color:#1f8a57">빠른 순서로 합산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속받은 국채는<br><span style="color:#c0392b">보유기간 이어서</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">2027년 말까지 매입분만 대상!</div>
{FT(6, True, '조특법 시행령 제93조의9②③')}</div>""",
CTA('국채 투자 전에,', '<span class="hl">분리과세 요건</span> 확인!', '2026.12.25'),
]
