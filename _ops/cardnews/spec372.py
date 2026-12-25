import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 372
SLUG = 'birth-adoption-marriage-tax-credit-end-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 사라지는 세액공제 두 가지 — 출산·입양 세액공제(첫째 30만·둘째 50만·셋째 70만 원)는 2026년 출산·입양분까지, 혼인 세액공제 50만 원은 2026년 12월 31일(목) 혼인신고분까지'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호)으로 출산·입양 세액공제를 정한 제59조의2③이 삭제되어, 2027년 1월 1일 이후 출산하거나 입양 신고한 자녀는 이 공제를 받지 못합니다. 2026년 12월 31일까지 출산·입양 신고한 자녀는 종전대로 첫째 30만·둘째 50만·셋째 이상 70만 원 공제(부칙 제21조). 조세특례제한법 제92조 혼인 세액공제(50만 원, 생애 1회)는 이번 개정에서 연장되지 않아 2026년 12월 31일 이전 혼인신고분까지만 적용됩니다. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제59조의2③ 삭제(2027.1.1. 시행), 법률 제22151호 부칙 제21조, 조세특례제한법 제92조'
TAGS = ['출산세액공제', '입양', '혼인세액공제', '연말정산', '2027세법개정', '부산세무사']
ALTS = ['출산·혼인 세액공제 종료 (표지)', '출산·혼인 세액공제 종료 (상담 질문)', '출산·혼인 세액공제 종료 (사라지는 것)', '출산·혼인 세액공제 종료 (O·X 퀴즈)', '출산·혼인 세액공제 종료 (계산 예시)', '출산·혼인 세액공제 종료 (그대로인 것)', '출산·혼인 세액공제 종료 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
2026년 12월 22일 공포된 개정 세법을 살펴보니, 아기를 낳거나 결혼한 가정이 받던 세액공제 두 가지가 <b>2027년부터는 적용되지 않습니다</b>. 하나는 <b>출산·입양 세액공제</b>(<a href="/column/226-child-birth-adoption-tax-credit.html">칼럼 226</a>)로 법 조문이 삭제됐고, 다른 하나는 <b>혼인 세액공제</b>(<a href="/column/167-marriage-tax-credit-2026.html">칼럼 167</a>)로 이번 개정에서 적용기한이 연장되지 않았습니다. 올해 출산·입양·혼인신고를 하신 분은 <b>2026년 귀속 연말정산(2027년 2월)이나 5월 신고</b>에서 꼭 챙기세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>출산·입양 세액공제</b>(첫째 30만·둘째 50만·셋째 이상 70만 원)는 소득세법 제59조의2③이 삭제되어 <b>2027년 1월 1일 이후 출산·입양 신고분부터 없습니다</b>.</li><li><b>2026년 12월 31일까지</b> 출산하거나 입양 신고한 자녀는 종전대로 공제받습니다(부칙 제21조).</li><li><b>혼인 세액공제 50만 원</b>(생애 1회)은 <b>2026년 12월 31일(목) 이전 혼인신고분까지</b>입니다. 이번 개정에서 연장되지 않았습니다(조특법 제92조).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제59조의2, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제21조, 조세특례제한법 제92조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년 봄에 둘째가 태어나요. 첫째 때 받았던 출산 세액공제, 둘째는 50만 원이라던데 그대로 받을 수 있나요?"</div>

<h2>1. 무엇이 사라지나요</h2>
<div class="tbl"><table>
<tr><th>공제</th><th>2026년까지</th><th>2027년부터</th><th>근거</th></tr>
<tr><td>출산·입양 세액공제</td><td>그해 출산·입양 신고한 자녀 첫째 30만·둘째 50만·셋째 이상 70만 원</td><td><b>없음</b>(2027.1.1. 이후 출산·입양 신고분)</td><td>소득세법 제59조의2③ 삭제, 부칙 제21조</td></tr>
<tr><td>혼인 세액공제</td><td>2026.12.31. 이전 혼인신고, 생애 1회 50만 원(혼인신고한 해의 산출세액에서 공제)</td><td><b>없음</b>(현행 법률상 2027년 혼인신고분 대상 아님)</td><td>조특법 제92조①</td></tr>
</table></div>
<p class="small">※ 혼인 세액공제는 부부가 각자 요건을 갖추면 각각 받을 수 있고, 공제할 산출세액이 없으면 받을 수 없습니다. 출산·입양 세액공제는 그 자녀를 기본공제대상자로 올린 사람이 받습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>맞벌이 부부가 결혼과 첫째 출산 시기에 따라 받는 세액공제를 비교하면(부부 모두 공제할 산출세액이 충분하고, 자녀는 남편이 기본공제 받는다고 가정),</p>
<div class="tbl"><table>
<tr><th>상황</th><th>혼인 세액공제</th><th>출산 세액공제</th><th>부부 합계</th></tr>
<tr><td>2026년 12월 혼인신고 + 2026년 첫째 출산</td><td>50만 + 50만</td><td>30만</td><td><b>130만 원</b></td></tr>
<tr><td>2027년 1월 혼인신고 + 2027년 첫째 출산</td><td>0원</td><td>0원</td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 혼인신고는 세금 때문이 아니라 두 분의 사정에 맞춰 하시는 것이 맞습니다. 다만 이미 올해 안에 하실 계획이었다면 12월 31일(목)까지라는 점을 참고하세요.</p>

<h2>3. 그대로이거나 오히려 늘어나는 것</h2>
<ul class="check">
<li>☐ <b>자녀세액공제</b>(나이 요건을 갖춘 자녀·손자녀 1명 25만·2명 55만·셋째부터 1명당 40만 원)는 그대로입니다(제59조의2①).</li>
<li>☐ 회사가 주는 <b>출산지원금 비과세</b>는 2027년부터 임신기간 중 받는 금액까지 넓어집니다(<a href="/column/350-childbirth-support-pregnancy-tax-free-2027.html">칼럼 350</a>).</li>
<li>☐ <b>혼인·출산 증여재산공제 1억 원</b>(상증법 제53조의2)은 이번 개정과 별개로 그대로입니다(<a href="/column/02-marriage-birth-gift-deduction.html">칼럼 02</a>).</li>
<li>☐ 2026년 출산·입양·혼인신고분은 <b>2027년 2월 연말정산</b>(사업자·프리랜서는 5월 신고)에서 빠뜨리지 마세요. 놓쳤다면 5년 안에 경정청구로 돌려받을 수 있습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서·혼인관계증명서</td><td>출생·입양 신고일, 혼인신고일</td></tr>
<tr><td>연말정산 간소화 자료·원천징수영수증</td><td>공제 반영 여부, 산출세액</td></tr>
<tr><td>회사 출산지원금 지급 내역</td><td>비과세 적용 여부</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년부터 사라져요</div><div class="t">출산·혼인<br>세액공제</div><div class="series">종합소득세 절세 series 45편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">예비 엄마의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 님</div><div class="say">내년 봄 둘째 출산,<br>출산 세액공제 50만 원<br><span class="mk">받을 수 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 출생분부터는<br><span class="hl">공제가 없어요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">사라지는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 1월 1일부터</div><div class="h1" style="margin-top:8px">사라지는 공제</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">출산·입양 세액공제<br><span style="color:#c0392b">30만·50만·70만 원 삭제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">혼인 세액공제 50만 원<br><span style="color:#1b5fa8">2026.12.31. 신고분까지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2026년 출산·혼인분<br><span style="color:#1f8a57">종전대로 공제</span></div></div>
</div>
{FT(3, True, '소득세법 제59조의2③, 조특법 제92조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 12월에 태어난<br>아기는 출산 세액공제를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">받을 수 있다?</span></div>
<div class="ox o" style="left:60px;top:640px"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">O</b>! 2026년 출산·입양분은<br><b style="font-weight:900">2027년 2월 연말정산</b>에서 공제돼요.</div>
{FT(4, True, '부칙 제21조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">맞벌이 부부 혼인신고 + 첫째 출산 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세액공제 합계</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년에</small><b style="color:#2fa36b;font-size:58px">130만</b></div><div class="op">vs</div><div class="bx"><small>2027년에</small><b style="color:#ff5c8a;font-size:58px">0원</b></div></div>
<div class="total" style="top:610px"><small>혼인 50만 × 2명 + 출산 30만</small><b>130만 원</b><span>산출세액이 충분한 경우</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">혼인신고 계획이 있다면<br><b style="color:#e0463c">12월 31일(목)</b>까지</div>
{FT(5, True, '조특법 제92조, 소득세법 제59조의2')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이건 그대로예요</div><div class="h1" style="margin-top:8px">계속 받는 혜택</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">자녀세액공제<br><span style="color:#1f8a57">1명 25만·2명 55만</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">혼인·출산 증여공제<br><span style="color:#1b5fa8">1억 원 그대로</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">회사 출산지원금<br><span style="color:#c0392b">임신 중에도 비과세</span></div></div>
</div>
{FT(6, True, '소득세법 제59조의2①·제12조, 상증법 제53조의2')}</div>""",
CTA('올해 출산·혼인하셨다면,', '<span class="hl">연말정산</span>에서 꼭 챙기세요!', '2026.12.25'),
]
