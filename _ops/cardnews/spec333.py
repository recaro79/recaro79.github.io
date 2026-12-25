import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 333
SLUG = 'long-residence-house-basic-deduction-25m-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '10년 넘게 산 집 한 채를 파신다면, 2027년부터 양도세 기본공제가 250만 원에서 2,500만 원으로 — 1세대 1주택·거주 10년 이상·양도가액 30억 원 이하, 특수관계인에게 판 경우는 제외'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제103조①단서로 2027년 1월 1일 이후 양도분부터, 보유기간 중 거주기간이 10년 이상이고 양도가액이 30억 원 이하인 1세대 1주택(장기거주주택)을 양도하면 양도소득 기본공제가 연 2,500만 원으로 늘어납니다. 250만 원을 넘는 부분은 그 주택의 양도소득금액에서만 공제하고, 특수관계인에게 양도한 경우는 제외됩니다. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제103조①단서·④·⑤(2027.1.1. 시행), 법률 제22151호 부칙 제13조'
TAGS = ['양도소득세', '양도소득기본공제', '장기거주주택', '1세대1주택', '2027세법개정', '부산세무사']
ALTS = ['장기거주주택 기본공제 2,500만 원 (표지)', '장기거주주택 기본공제 (상담 질문)', '장기거주주택 기본공제 (요건)', '장기거주주택 기본공제 (O·X 퀴즈)', '장기거주주택 기본공제 (계산 예시)', '장기거주주택 기본공제 (챙길 것)', '장기거주주택 기본공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
양도소득세에는 누구나 1년에 한 번 받는 <b>양도소득 기본공제 250만 원</b>이 있습니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2027년 1월 1일 이후</b> <b>10년 이상 거주한 1세대 1주택</b>을 파시는 분은 이 공제가 <b>연 2,500만 원</b>으로 열 배가 됩니다. 1세대 1주택이라도 양도가액 12억 원을 넘는 고가주택은 넘는 부분에 양도세가 나오는데(<a href="/column/36-long-term-holding-deduction-80.html">칼럼 36</a>), 이런 분들께 도움이 되는 개정입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2027년 1월 1일 이후 양도분</b>부터 <b>장기거주주택</b>을 팔면 양도소득 기본공제가 <b>연 2,500만 원</b>(지금 250만 원).</li><li>요건: <b>1세대 1주택</b> + 보유기간 중 <b>거주 10년 이상</b> + <b>양도가액 30억 원 이하</b>, 특수관계인에게 판 경우는 제외.</li><li>250만 원을 넘는 2,250만 원은 <b>그 장기거주주택의 양도소득금액에서만</b> 빼 줍니다. 같은 해 판 다른 부동산에는 250만 원만 쓸 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제103조①단서·④·⑤(2027. 1. 1. 시행), 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제13조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"20년 넘게 살던 집을 22억 원에 팔려고 합니다. 내년에 팔면 세금이 줄어든다는 말이 있던데요?"</div>

<h2>1. 누가 받나요 — 요건 4가지</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th></tr>
<tr><td>① 1세대 1주택</td><td>대통령령으로 정하는 1세대 1주택(딸린 토지 포함)</td></tr>
<tr><td>② 거주 10년 이상</td><td><b>보유기간 중</b> 실제 거주한 기간이 10년 이상</td></tr>
<tr><td>③ 양도가액 30억 원 이하</td><td>30억 원을 넘으면 250만 원만 공제</td></tr>
<tr><td>④ 특수관계인 양도 제외</td><td>대통령령으로 정하는 특수관계인에게 판 경우는 제외</td></tr>
</table></div>
<p class="small">※ 양도가액 12억 원 이하로 1세대 1주택 비과세를 받는 집은 낼 양도세가 없으므로 이 공제와 관계가 없습니다. 주로 <b>12억 원 초과 ~ 30억 원 이하</b> 고가주택이 대상입니다.</p>

<h2>2. 이렇게 공제합니다</h2>
<ul class="check">
<li>☐ 그해 부동산 등(소득세법 제94조①1호·2호·4호) 양도소득금액에서 <b>연 2,500만 원</b>을 뺍니다.</li>
<li>☐ 다만 250만 원을 넘는 <b>2,250만 원</b>은 <b>장기거주주택의 양도소득금액에서만</b> 공제합니다(같은 해 판 땅·상가에는 쓸 수 없음).</li>
<li>☐ 2인 이상이 공동으로 가진 집이나 나누어 파는 집은 지분·분할 비율로 나눠 공제합니다. 다만 <b>본인과 배우자의 공동소유는 이 안분 대상에서 빠져 있습니다</b>(제103조④). 구체적인 계산은 시행령으로 정합니다.</li>
<li>☐ 미등기 양도자산에는 기본공제가 없습니다(지금과 같음).</li>
</ul>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>2027년에 1세대 1주택을 <b>25억 원</b>에 양도, 취득가액 12억 원(양도차익 13억 원), <b>10년 이상 보유·거주</b>(장기보유특별공제 80%)라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>지금(250만 원)</th><th>2027년 이후(2,500만 원)</th></tr>
<tr><td>고가주택 과세분 양도차익 (13억 × 13/25)</td><td>6억 7,600만 원</td><td>6억 7,600만 원</td></tr>
<tr><td>장기보유특별공제 80% 뒤 양도소득금액</td><td>1억 3,520만 원</td><td>1억 3,520만 원</td></tr>
<tr><td>양도소득 기본공제</td><td>250만 원</td><td><b>2,500만 원</b></td></tr>
<tr><td>과세표준</td><td>1억 3,270만 원</td><td>1억 1,020만 원</td></tr>
<tr><td>산출세액(기본세율)</td><td>3,100만 5천 원</td><td><b>2,313만 원</b></td></tr>
<tr><td>지방소득세 포함</td><td>약 3,410만 원</td><td><b>약 2,544만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(필요경비 없음 가정). 2027년 양도분은 장기보유특별공제를 지금 규정대로 적용합니다. 2028년부터는 장기보유특별공제가 거주기간 중심으로 바뀝니다(<a href="/column/332-long-term-residence-deduction-2028.html">칼럼 332</a>).</p>
<p>이 사례에서는 세금이 약 <b>866만 원</b>(지방소득세 포함) 줄어듭니다. 과세표준 구간에 따라 줄어드는 세금은 다르며, 최대 2,250만 원 × 세율만큼입니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 거주기간 10년은 <b>주민등록 초본(주소 변동 이력)</b>으로 확인합니다. 중간에 이사 나간 기간이 있었다면 미리 따져 보세요.</li>
<li>☐ 집을 팔고 같은 해에 다른 땅·상가도 파신다면, 추가 공제 2,250만 원은 집 쪽에서만 쓰입니다.</li>
<li>☐ 가족 등 특수관계인에게 파는 경우는 대상이 아닙니다(<a href="/column/18-related-party-low-price-sale.html">칼럼 18</a>).</li>
<li>☐ 1세대 1주택 판정·거주기간 계산 세부 기준은 개정 시행령이 나오면 이 글을 보완하겠습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본·취득 계약서</td><td>취득일·취득가액</td></tr>
<tr><td>주민등록 초본</td><td>거주기간 10년 이상</td></tr>
<tr><td>매매계약서(예정)</td><td>양도가액 30억 원 이하, 매수인</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff0b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffffff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">10년 산 집 한 채, 2027년부터</div><div class="t">기본공제<br>250만 → 2,500만</div><div class="series">세법 개정 series 5편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 님</div><div class="say">20년 산 집,<br>내년에 팔면<br><span class="mk">세금 줄어요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">기본공제가<br><span class="hl">2,500만 원</span>이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건은? →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1. 양도분부터</div><div class="h1" style="margin-top:8px">요건 체크</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1세대 1주택<br><span style="color:#1f8a57">거주 10년 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">양도가액<br><span style="color:#1b5fa8">30억 원 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">특수관계인 양도<br><span style="color:#c0392b">제외</span></div></div>
</div>
{FT(3, True, '소득세법 제103조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">같은 해 판 상가에도<br>추가 공제 2,250만 원을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">쓸 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 추가분은<br><b style="font-weight:900">장기거주주택 소득에서만</b> 공제해요.</div>
{FT(4, True, '소득세법 제103조①단서')}</div>""",
f"""<div class="c dk bg-lilac">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#5b3fa8">25억 원 양도·10년 거주 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>공제 250만</small><b style="color:#ff5c8a;font-size:54px">3,100만</b></div><div class="op">→</div><div class="bx"><small>공제 2,500만</small><b style="color:#2fa36b;font-size:54px">2,313만</b></div></div>
<div class="total" style="top:610px"><small>절세 효과</small><b>약 788만 원</b><span>지방소득세 포함 약 866만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도차익 13억 원,<br><b style="color:#e0463c">장특공 80%</b> 적용 뒤</div>
{FT(5, True, '소득세법 제55조·제103조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">파시기 전</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">거주 10년 확인<br><span style="color:#1f8a57">주민등록 초본</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">양도 시기<br><span style="color:#1b5fa8">2027.1.1. 이후</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2028년부터<br><span style="color:#c0392b">장특공도 거주 중심</span></div></div>
</div>
{FT(6, True, '소득세법 제103조, 부칙 제13조')}</div>""",
CTA('10년 산 집 파실 때,', '<span class="hl">공제</span> 꼭 챙기세요!', '2026.12.25'),
]
