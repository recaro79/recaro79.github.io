import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 390
SLUG = 'security-transfer-not-capital-gains'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '돈을 빌리면서 부동산 명의를 채권자에게 넘기셨다면 — 양도담보는 요건을 갖춘 계약서를 확정신고서에 붙이면 양도가 아닙니다, 빚을 못 갚아 부동산으로 갚는 순간 양도'
DESC = '소득세법 제88조제1호와 시행령 제151조에 따라 채무자가 채무 변제를 담보하려고 자산을 넘기는 계약(양도담보)은 ① 담보 목적이라는 의사표시 ② 채무자가 원래대로 사용·수익한다는 의사표시 ③ 원금·이율·변제기한·변제방법 약정을 모두 갖춘 계약서 사본을 양도소득 과세표준 확정신고서에 첨부해 신고하면 양도로 보지 않습니다. 요건을 어기거나 채무불이행으로 그 자산을 변제에 충당하면 그때 양도한 것으로 봅니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제88조제1호, 시행령 제151조제1항·제2항'
TAGS = ['양도담보', '양도소득세', '부동산담보', '명의이전', '사업자금', '부산세무사']
ALTS = ['양도담보 양도세 (표지)', '양도담보 양도세 (상담 질문)', '양도담보 양도세 (계약서 요건)', '양도담보 양도세 (O·X 퀴즈)', '양도담보 양도세 (양도가 되는 순간)', '양도담보 양도세 (양도로 보지 않는 경우)', '양도담보 양도세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
사업자금을 급히 빌리면서 채권자가 근저당 대신 <b>부동산 명의 자체를 넘겨 달라</b>고 하는 경우가 있습니다. 이렇게 빚을 갚을 때까지 담보로 소유권을 넘기는 것을 <b>양도담보</b>라고 합니다. 등기부상 소유자가 바뀌니 "양도세를 내야 하나" 걱정되시는데, 세법은 <b>요건을 갖춘 계약서를 확정신고 때 함께 내면 양도로 보지 않습니다</b>. 다만 <b>빚을 못 갚아 그 부동산으로 갚게 되면</b> 그때 양도가 됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>양도는 등기와 관계없이 <b>대가를 받고 사실상 이전</b>하는 것입니다. 담보 목적으로 명의만 넘긴 것은 요건을 갖추면 <b>양도로 보지 않습니다</b>.</li><li>요건은 계약서에 <b>① 담보 목적 ② 채무자가 계속 사용·수익 ③ 원금·이율·변제기한·변제방법</b>이 모두 있고, 그 사본을 <b>양도소득 확정신고서에 첨부</b>해 신고하는 것입니다.</li><li>요건을 어기거나 <b>채무불이행으로 부동산을 빚 갚는 데 충당</b>하면, <b>그때</b> 양도한 것으로 보아 양도소득세를 신고해야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조제1호, 시행령 제151조제1항·제2항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"공장 운영자금 2억 원을 빌리면서 빌려주신 분 요구로 제 상가 명의를 그분 앞으로 옮겼습니다. 상가는 지금도 제가 쓰고 있는데, 명의가 넘어갔으니 양도세를 내야 하나요?"</div>

<h2>1. 양도로 보지 않으려면 — 계약서 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>계약서에 들어가야 할 내용</th><th>근거</th></tr>
<tr><td>① 담보 목적</td><td>당사자 사이에 <b>채무의 변제를 담보하기 위해</b> 양도한다는 의사표시</td><td>시행령 제151조①1호</td></tr>
<tr><td>② 계속 사용</td><td>그 자산을 <b>채무자가 원래대로 사용·수익</b>한다는 의사표시</td><td>시행령 제151조①2호</td></tr>
<tr><td>③ 채무 약정</td><td><b>원금·이율·변제기한·변제방법</b> 등에 관한 약정</td><td>시행령 제151조①3호</td></tr>
<tr><td>④ 신고</td><td>위 요건을 모두 갖춘 <b>계약서 사본</b>을 <b>양도소득 과세표준 확정신고서에 첨부</b>해 신고</td><td>시행령 제151조① 본문</td></tr>
</table></div>
<p class="small">※ 계약서가 있어도 <b>확정신고 때 첨부해 신고</b>해야 양도로 보지 않는다는 점이 중요합니다. 명의가 넘어간 해의 다음 해 5월 확정신고 기간을 놓치지 마세요.</p>

<h2>2. 이럴 때는 "그때" 양도가 됩니다</h2>
<ul>
<li>계약 후 위 <b>요건을 어긴 경우</b>(채무자가 원래대로 사용·수익한다는 약정 등을 지키지 않게 된 경우)</li>
<li><b>채무불이행</b>으로 그 부동산을 <b>빚 갚는 데 충당</b>한 경우</li>
</ul>
<p>이 경우 <b>그때를 양도한 때</b>로 보아 양도소득세를 계산합니다(시행령 제151조②). 빚을 부동산으로 갚는 것도 대가를 받고 넘기는 것이므로, 1세대1주택 비과세 등 다른 규정에 해당하지 않으면 양도세가 나옵니다.</p>

<h2>3. 양도로 보지 않는 다른 경우들</h2>
<div class="tbl"><table>
<tr><th>경우</th><th>근거</th><th>자세한 글</th></tr>
<tr><td>도시개발 등 <b>환지처분</b>으로 지목·지번이 바뀌거나 보류지로 충당</td><td>소득세법 제88조1호가목</td><td><a href="/column/268-land-readjustment-replotting-tax.html">칼럼 268</a></td></tr>
<tr><td>토지 <b>경계 변경</b>을 위한 분할 등 방법의 토지 교환</td><td>같은 호 나목</td><td>-</td></tr>
<tr><td>위탁자가 신탁을 해지하거나 수익자를 바꿀 수 있는 등 <b>신탁재산을 실질적으로 지배</b>하는 신탁 설정</td><td>같은 호 다목</td><td><a href="/column/267-trust-beneficial-right-transfer-tax.html">칼럼 267</a></td></tr>
</table></div>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 계약서에 <b>담보 목적·계속 사용·원금·이율·변제기한·변제방법</b>이 모두 들어갔는지 확인하세요.</li>
<li>☐ 명의가 넘어간 해의 다음 해 <b>5월 확정신고 때 계약서 사본을 첨부</b>하세요.</li>
<li>☐ 계속 <b>직접 사용</b>하고 있다는 자료(사업자등록·관리비·공과금 납부)를 남겨 두세요.</li>
<li>☐ 빚을 갚고 명의를 돌려받을 때의 <b>등기 원인</b>도 담보 해제임이 드러나게 해 두세요.</li>
<li>☐ 부동산으로 빚을 갚게 될 것 같다면 <b>그 전에</b> 양도세를 미리 계산해 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>양도담보 계약서·차용증</td><td>시행령 제151조① 요건</td></tr>
<tr><td>등기부등본</td><td>소유권 이전일·등기 원인</td></tr>
<tr><td>사용·수익 자료</td><td>채무자가 계속 사용하는지</td></tr>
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
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">빚 담보로 명의를 넘겼다면</div><div class="t">양도담보는<br>양도가 아닙니다</div><div class="series">양도세 절세 series 48편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 사장님</div><div class="say">돈 빌리며 상가 명의를<br>채권자에게 넘겼어요.<br><span class="mk">양도세 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 갖춘 계약서를<br><span class="hl">신고 때 첨부</span>하세요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">계약서에 꼭 들어갈 것</div><div class="h1" style="margin-top:8px">양도담보 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">빚 갚는 것을<br><span style="color:#1b5fa8">담보하기 위한 이전</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">채무자가 계속<br><span style="color:#1f8a57">사용·수익</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">원금·이율·<br><span style="color:#c0392b">변제기한·방법</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제151조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">계약서만 있으면<br>신고는 안 해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">양도가 아니다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 계약서 사본을<br><b style="font-weight:900">확정신고서에 첨부해 신고</b>해야 해요.</div>
{FT(4, True, '소득세법 시행령 제151조① 본문')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">명의 이전 후 세금은?</div><div class="h1" style="font-size:62px;margin-top:6px">양도가 되는 순간</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>요건 갖춘 담보</small><b style="color:#2fa36b;font-size:50px">양도 아님</b></div><div class="op">→</div><div class="bx"><small>빚 대신 충당</small><b style="color:#e0463c;font-size:50px">그때 양도</b></div></div>
<div class="total" style="top:610px"><small>요건 위반·채무불이행 시</small><b>양도소득세 신고</b><span>그때를 양도한 때로 봄</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">충당 전에<br><b style="color:#e0463c">세금 미리 계산</b></div>
{FT(5, True, '소득세법 시행령 제151조②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것도 양도가 아니에요</div><div class="h1" style="margin-top:8px">양도 제외 사유</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">도시개발 등<br><span style="color:#1b5fa8">환지처분</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">경계 변경을 위한<br><span style="color:#1f8a57">토지 교환</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">위탁자가 지배하는<br><span style="color:#c0392b">신탁 설정</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">요건은 꼭 세무사와 확인하세요!</div>
{FT(6, True, '소득세법 제88조1호가~다목')}</div>""",
CTA('담보로 명의를 넘기셨다면,', '<span class="hl">계약서·신고</span> 확인!', '2026.12.25'),
]
