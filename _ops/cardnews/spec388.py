import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 388
SLUG = 'redevelopment-cash-settlement-capital-gains-tax'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '재개발·재건축에서 분양신청을 안 하고 현금청산을 받으신다면 — 청산금도 양도소득세 대상, 1세대1주택이면 비과세 판단, 요건을 갖추면 정비사업 양도세 15% 감면(2028년 말 양도분까지 연장)'
DESC = '도시 및 주거환경정비법 제73조에 따라 분양신청을 하지 않은 조합원 등은 관리처분계획 인가·고시 후 사업시행자와 손실보상 협의를 하고, 협의가 안 되면 수용재결이나 매도청구소송으로 넘어갑니다. 받은 현금청산금은 사업시행자에게 토지·건물을 유상으로 넘긴 것이므로 양도소득세 대상이며, 1세대1주택 요건을 갖추면 비과세를 판단합니다. 정비기반시설을 수반하는 정비구역의 토지등을 사업시행자에게 양도하면 조세특례제한법 제77조제1항제2호에 따라 사업인정고시일 2년 전 취득분은 양도세 15%를 감면합니다(2028.12.31. 이전 양도분까지). 2026-12-25 현행 법령 기준.'
OGDESC = '도시 및 주거환경정비법 제65조·제73조, 소득세법 제88조·제89조, 조세특례제한법 제77조(2026.12.22. 개정)'
TAGS = ['재개발', '재건축', '현금청산', '양도소득세', '수용감면', '부산세무사']
ALTS = ['재개발 현금청산 양도세 (표지)', '재개발 현금청산 양도세 (상담 질문)', '재개발 현금청산 양도세 (진행 절차)', '재개발 현금청산 양도세 (O·X 퀴즈)', '재개발 현금청산 양도세 (세금 예시)', '재개발 현금청산 양도세 (감면 요건)', '재개발 현금청산 양도세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
재개발·재건축 구역에 집이나 땅이 있지만 새 아파트를 받지 않고 <b>분양신청을 하지 않으면</b>, 조합(사업시행자)이 그 부동산을 돈으로 사 가는 <b>현금청산</b>을 하게 됩니다. "보상금이니 세금이 없겠지" 생각하시기 쉽지만, 현금청산금도 <b>양도소득세</b> 대상입니다. 대신 <b>1세대1주택 비과세</b>나 <b>정비사업 양도세 감면</b>을 받을 수 있는지 꼭 따져 보셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>분양신청을 하지 않으면 관리처분계획 인가·고시 다음 날부터 <b>90일 안</b>에 손실보상 협의를 하고, 협의가 안 되면 <b>60일 안</b>에 수용재결 신청이나 매도청구소송으로 넘어갑니다.</li><li>현금청산금은 사업시행자에게 부동산을 <b>유상으로 넘긴 것</b>이라 양도소득세 대상이며, <b>1세대1주택</b> 요건을 갖추면 비과세(12억 원 초과분은 과세)를 판단합니다.</li><li>정비기반시설을 수반하는 정비구역의 토지등을 사업시행자에게 넘기면, <b>사업인정고시일 2년 전</b> 취득분은 양도세 <b>15% 감면</b>을 받을 수 있고, 이 감면은 <b>2028.12.31. 이전 양도분</b>까지 연장되었습니다.</li></ol>
<div class="small" style="margin-top:8px">(도시 및 주거환경정비법 제65조②·제73조, 소득세법 제88조·제89조①3호, 조세특례제한법 제77조①2호·③ / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"사하구 재개발 구역에 10년 전 2억 원에 산 빌라가 있는데, 분양신청을 안 해서 6억 원쯤 현금청산을 받을 것 같습니다. 집이 두 채라 비과세는 안 되는데, 세금이 얼마나 나올까요?"</div>

<h2>1. 현금청산 절차</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>근거</th></tr>
<tr><td>대상</td><td>분양신청을 하지 않은 자, 기간 안에 철회한 자, 분양신청을 할 수 없는 자, 관리처분계획에서 분양대상에서 빠진 자</td><td>도정법 제73조①</td></tr>
<tr><td>협의</td><td>관리처분계획 인가·고시 다음 날부터 <b>90일 안</b>에 손실보상 협의(분양신청기간 종료 다음 날부터 시작 가능)</td><td>도정법 제73조①</td></tr>
<tr><td>협의 불성립</td><td>그 기간 만료 다음 날부터 <b>60일 안</b>에 <b>수용재결 신청 또는 매도청구소송</b></td><td>도정법 제73조②</td></tr>
<tr><td>늦어지면</td><td>사업시행자가 기간을 넘기면 지연일수에 따른 이자(15% 이하, 대통령령 이율) 지급</td><td>도정법 제73조③</td></tr>
</table></div>
<p class="small">※ 정비사업은 <b>사업시행계획인가 고시</b>가 있으면 공익사업법상 <b>사업인정 및 그 고시</b>가 있은 것으로 봅니다(도정법 제65조②). 감면의 "사업인정고시일 2년 전 취득" 여부도 이 날을 기준으로 검토합니다.</p>

<h2>2. 세금은 이렇게 판단합니다</h2>
<ul>
<li><b>양도소득세 대상</b>: 현금청산은 부동산을 사업시행자에게 대가를 받고 넘기는 것이므로 양도에 해당합니다(소득세법 제88조).</li>
<li><b>1세대1주택이라면</b>: 2년 이상 보유(취득 당시 조정대상지역이면 2년 거주) 등 요건을 갖추면 비과세, 청산금이 12억 원을 넘으면 넘는 부분만 과세합니다(소득세법 제89조①3호).</li>
<li><b>감면</b>: 정비기반시설을 수반하는 정비구역의 토지등을 사업시행자에게 양도하고, 사업인정고시일부터 소급해 2년 이전에 취득했다면 <b>양도세 15% 감면</b>(조특법 제77조①2호). 2026.12.22. 개정으로 <b>2028.12.31. 이전 양도분</b>까지 적용됩니다.</li>
<li>감면받으면 감면세액의 <b>20%를 농어촌특별세</b>로 냅니다(<a href="/column/179-rural-special-tax-on-reduction.html">칼럼 179</a>). 사업시행자가 기한 안에 사업시행계획인가를 받지 못하거나 사업을 완료하지 못하면 사업시행자가 감면세액을 납부합니다(조특법 제77조③2호).</li>
</ul>

<h2>3. 세금 예시 (가상 사례)</h2>
<p>사연처럼 10년 이상 보유한 빌라(취득가 2억 원)를 <b>6억 원</b>에 현금청산 받고, 2주택이라 비과세가 안 되며 중과 대상이 아닌 지역이라고 가정합니다(필요경비 없음, 감면 요건 충족 가정).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도차익</td><td>6억 − 2억 = 4억 원</td></tr>
<tr><td>장기보유특별공제(10년, 20%)</td><td>8,000만 원</td></tr>
<tr><td>과세표준</td><td>4억 − 8,000만 − 기본공제 250만 = 3억 1,750만 원</td></tr>
<tr><td>산출세액</td><td>3억 1,750만 × 40% − 2,594만 = 1억 106만 원</td></tr>
<tr><td>정비사업 감면 15%</td><td>− 1,515만 9천 원</td></tr>
<tr><td>농어촌특별세(감면세액 × 20%)</td><td>+ 303만 1,800원</td></tr>
<tr><td>최종 부담(지방소득세 별도)</td><td><b>약 8,893만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 1세대1주택 비과세가 되면 12억 원 이하 청산금에는 양도세가 없습니다. 실제 세액은 보유·거주 기간, 필요경비, 다른 감면과의 종합한도 등에 따라 달라집니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>사업시행계획인가 고시일</b>과 내 부동산 <b>취득일</b>을 비교해 2년 요건을 확인하세요.</li>
<li>☐ 협의 내용·청산금 지급일·<b>소유권 이전 등기일</b>을 정리해 두세요. 양도 시기와 신고기한 판단에 필요합니다.</li>
<li>☐ 감면은 <b>사업시행자가 감면신청</b>을 하도록 되어 있으니 조합에 감면신청 여부를 확인하세요(조특법 제77조⑥).</li>
<li>☐ 조합원 지위로 새 아파트를 받으실 경우는 <a href="/column/58-redevelopment-membership-right.html">칼럼 58(입주권 비과세)</a>을 보세요.</li>
<li>☐ 일반 공익사업 수용 감면과 연장 내용은 <a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>, <a href="/column/384-expropriation-diligent-business-relief-extended-2027.html">칼럼 384</a>를 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업시행계획인가·관리처분계획 고시문</td><td>고시일·정비기반시설 여부</td></tr>
<tr><td>손실보상 협의서·재결서</td><td>청산금액·지급일</td></tr>
<tr><td>등기부·취득 계약서</td><td>취득일·취득가액</td></tr>
<tr><td>세대 주택 보유 현황</td><td>1세대1주택 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">재개발·재건축 현금청산</div><div class="t">청산금도<br>양도세 대상입니다</div><div class="series">양도세 절세 series 47편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 고객님</div><div class="say">분양신청을 안 해서<br>현금청산을 받아요.<br><span class="mk">보상금도 세금 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">양도세 대상이지만<br><span class="hl">비과세·감면</span> 확인!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">절차 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">분양신청을 안 하면</div><div class="h1" style="margin-top:8px">현금청산 절차</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">관리처분 인가·고시 후<br><span style="color:#1b5fa8">90일 안 보상 협의</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">협의 안 되면 60일 안<br><span style="color:#c0392b">수용재결·매도청구</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">청산금 수령<br><span style="color:#1f8a57">양도세 신고</span></div></div>
</div>
{FT(3, True, '도정법 제73조①②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">현금청산금은<br>보상금이라<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">세금이 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 부동산을 넘긴 것이라<br><b style="font-weight:900">양도소득세 대상</b>이에요.</div>
{FT(4, True, '소득세법 제88조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2억 취득 → 6억 청산, 10년 보유, 2주택 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 예시</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>산출세액</small><b style="font-size:54px">1억 106만</b></div><div class="op">−</div><div class="bx"><small>감면 15%</small><b style="color:#2fa36b;font-size:54px">1,516만</b></div></div>
<div class="total" style="top:610px"><small>농특세 20% 더한 최종 부담</small><b>약 8,893만 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">1세대1주택이면<br><b style="color:#e0463c">12억 이하 비과세</b></div>
{FT(5, True, '조특법 제77조①2호')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">정비사업 양도세 15%</div><div class="h1" style="margin-top:8px">감면 요건</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">정비기반시설을<br><span style="color:#1b5fa8">수반하는 정비구역</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">사업인정고시일<br><span style="color:#1f8a57">2년 전 취득</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2028.12.31. 이전<br><span style="color:#c0392b">사업시행자에게 양도</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">감면신청은 사업시행자가!</div>
{FT(6, True, '조특법 제77조①2호·⑥, 도정법 제65조②')}</div>""",
CTA('현금청산 받기 전에,', '<span class="hl">비과세·감면</span> 확인!', '2026.12.25'),
]
