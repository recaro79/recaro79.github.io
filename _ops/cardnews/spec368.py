import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 368
SLUG = 'estimated-filing-startup-reduction-denied-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '장부 없이 추계로 신고하시는 사장님, 2027년부터는 창업중소기업 감면을 못 받습니다 — 추계 시 배제되는 감면에 창업 감면·농공단지 감면 등 추가, 이미 감면기간 중인 사업자도 2027년 과세연도부터 적용'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제128조(조세감면의 제한)①2호·3호로 2027년 1월 1일 이후 개시하는 과세연도부터 소득세법 제80조③ 단서·법인세법 제66조③ 단서에 따라 추계로 과세표준을 정하는 경우 창업중소기업 등 세액감면(제6조), 수도권 밖 공장 이전 감면(제63조①), 농공단지 입주기업 감면(제64조) 등 세액감면과 일부 과세특례를 적용하지 않습니다. 시행 전 창업해 감면기간 중인 사업자도 2027년 이후 개시 과세연도를 추계하면 감면 배제(부칙 제33조①). 중소기업 특별세액감면(제7조)은 추계 배제 목록에 없음. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제128조①2호·3호(2027.1.1. 시행), 법률 제22152호 부칙 제33조'
TAGS = ['추계신고', '창업중소기업감면', '장부작성', '개인사업자', '2027세법개정', '부산세무사']
ALTS = ['추계신고 감면 배제 (표지)', '추계신고 감면 배제 (상담 질문)', '추계신고 감면 배제 (바뀌는 것)', '추계신고 감면 배제 (O·X 퀴즈)', '추계신고 감면 배제 (계산 예시)', '추계신고 감면 배제 (챙길 것)', '추계신고 감면 배제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
매출이 크지 않은 개인사업자분들은 장부를 쓰지 않고 단순경비율·기준경비율로 소득을 계산하는 <b>추계신고</b>를 많이 하십니다. 지금까지는 추계로 신고해도 <b>창업중소기업 세액감면</b>은 받을 수 있었습니다. 그런데 <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년 1월 1일 이후 시작하는 과세연도</b>(개인은 2027년 귀속, 2028년 5월 신고)부터는 <b>추계로 신고하면 창업 감면 등 여러 세액감면을 받을 수 없습니다</b>.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>추계(장부 없이 경비율로 계산)로 과세표준을 정하면 <b>창업중소기업 등 세액감면(제6조)</b>, 수도권 밖 공장 이전 감면(제63조①), 농공단지 입주기업 감면(제64조) 등을 <b>적용하지 않습니다</b>.</li><li><b>이미 창업해 감면기간 중인 사업자</b>도 <b>2027년 이후 개시 과세연도</b>를 추계로 신고하면 그 해 감면을 받지 못합니다(2026년 귀속까지는 종전대로).</li><li>중소기업 특별세액감면(제7조)은 이번 추계 배제 목록에 들어가지 않았지만, 장부를 쓰면 감면을 지키고 기장세액공제도 받을 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제128조①2호·3호, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제33조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 창업해서 청년 감면 100%를 받고 있어요. 장부는 안 쓰고 경비율로 신고하는데, 계속 괜찮을까요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 이전 개시 과세연도</th><th>2027년 이후 개시 과세연도</th></tr>
<tr><td>추계 시 배제되는 세액공제 등(1호)</td><td colspan="2">R&amp;D 세액공제, 통합투자세액공제(거주자는 증빙 제출 시 적용), 통합고용세액공제 등 — 종전과 같은 취지(국내생산세액공제 추가)</td></tr>
<tr><td>추계 시 배제되는 <b>세액감면</b>(2호, 신설)</td><td>—</td><td><b>창업중소기업 등 감면(제6조)</b>, 제12조의2, 제63조①, 제63조의2①, 제64조, 제99조의9, 제104조의24, 제121조의8·9·17·20~22·33 등</td></tr>
<tr><td>추계 시 배제되는 과세특례(3호, 신설)</td><td>—</td><td>제60조·제61조(공장·본사 이전 과세특례), 제63조④, 제63조의2④, 제85조의8, 제121조의34</td></tr>
</table></div>
<p class="small">※ "추계"는 소득세법 제80조③ 단서·법인세법 제66조③ 단서에 따라 장부·증빙이 없거나 미비해 추계로 과세표준을 정하는 경우입니다. 결정·기한 후 신고 때 창업 감면 등을 배제하는 규정(제128조②)은 종전부터 있었습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>2026년에 창업해 창업중소기업 감면 100%(청년, 종전 규정) 대상인 사장님의 2027년 귀속 감면 대상 소득세가 <b>300만 원</b>이라고 가정하면,</p>
<div class="tbl"><table>
<tr><th>신고 방식</th><th>창업 감면</th><th>낼 소득세(감면 대상분)</th></tr>
<tr><td>장부 작성(간편장부·복식부기)</td><td>300만 × 100% = 300만 원</td><td><b>0원</b></td></tr>
<tr><td>추계신고(경비율)</td><td>배제</td><td><b>300만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제로는 장부 작성 여부에 따라 소득금액 자체도 달라지고, 최저한세·농어촌특별세 등이 영향을 줍니다. 간편장부대상자가 복식부기로 신고하면 기장세액공제도 받을 수 있습니다(<a href="/column/20-bookkeeping-obligation.html">칼럼 20</a>).</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 창업 감면(<a href="/column/129-startup-sme-tax-reduction.html">칼럼 129</a>·<a href="/column/353-startup-sme-tax-reduction-regional-2027.html">칼럼 353</a>)을 받고 계시다면 <b>2027년 1월부터 장부</b>를 꼭 쓰세요.</li>
<li>☐ 사업용 카드·계좌를 분리하고, 매입 증빙(세금계산서·카드전표·현금영수증)을 모아 두세요.</li>
<li>☐ 2026년 귀속(2027년 5월 신고)은 종전 규정이지만, 장부를 쓰면 손해 볼 일이 적습니다.</li>
<li>☐ 법인도 추계 결정을 받으면 같은 감면이 배제됩니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증·창업 감면 신청 내역</td><td>감면 종류·남은 기간</td></tr>
<tr><td>매출·매입 증빙, 사업용 계좌 내역</td><td>장부 작성 가능 여부</td></tr>
<tr><td>지난해 종합소득세 신고서</td><td>신고 유형(추계·장부)</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">장부 없이 추계신고하시면</div><div class="t">2027년부터<br>창업 감면 배제</div><div class="series">종합소득세 절세 series 41편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">청년 사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">송○○ 사장님</div><div class="say">경비율로 신고해도<br>창업 감면<br><span class="mk">계속되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년분부터는<br><span class="hl">장부</span>가 필요해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">추계 시 배제 (2027년~)</div><div class="h1" style="margin-top:8px">못 받는 감면</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">창업중소기업 감면<br><span style="color:#c0392b">제6조</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">농공단지 입주 감면<br><span style="color:#1b5fa8">제64조</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">공장 지방 이전 감면<br><span style="color:#1f8a57">제63조 등</span></div></div>
</div>
{FT(3, True, '조특법 제128조①2호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년에 창업했으면<br>추계해도 감면이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">계속된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 과세연도부터<br><b style="font-weight:900">추계하면 배제</b>돼요.</div>
{FT(4, True, '부칙 제33조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">청년 창업 100% 감면, 세액 300만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">낼 소득세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>장부 작성</small><b style="color:#2fa36b;font-size:58px">0원</b></div><div class="op">vs</div><div class="bx"><small>추계신고</small><b style="color:#ff5c8a;font-size:58px">300만</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>300만 원</b><span>2027년 귀속분부터</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">장부를 쓰면<br><b style="color:#e0463c">기장세액공제도</b></div>
{FT(5, True, '조특법 제6조·제128조①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">새해부터</div><div class="h1" style="margin-top:8px">이렇게 준비</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">장부 작성<br><span style="color:#1f8a57">2027년 1월부터</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사업용 카드·계좌<br><span style="color:#1b5fa8">분리 사용</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">매입 증빙<br><span style="color:#c0392b">빠짐없이 보관</span></div></div>
</div>
{FT(6, True, '조특법 제128조, 부칙 제33조')}</div>""",
CTA('창업 감면 지키려면,', '<span class="hl">장부</span>부터 시작하세요!', '2026.12.25'),
]
