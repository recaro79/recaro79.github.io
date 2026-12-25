import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 357
SLUG = 'year-end-settlement-changes-2027-income'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '직장인 연말정산, 2027년 소득분(2028년 2월 정산)부터 이렇게 달라집니다 — 부양가족 소득요건 300만 원, 월세 한도 1,400만 원, 카드 대중교통 40% 삭제, 주택담보대출 이자는 실거주, 고향사랑기부 지역별 공제, 임신 중 출산지원금 비과세'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호)·조세특례제한법(법률 제22152호) 중 근로자 연말정산에 영향을 주는 내용을 모았습니다. 2027년 소득분부터: 배우자·부양가족 기본공제 소득요건 소득금액 300만 원(총급여 750만 원) 이하, 월세 세액공제 한도 연 1,400만 원, 신용카드 소득공제 대중교통 40% 삭제·문화체육 30% 총급여 무관·추가 한도 변경, 주택담보대출 이자 공제는 실거주(기존 대출은 2029년까지 종전), 전세대출 원리금 공제 배우자 포함, 고향사랑기부금 지역별 공제율, 출산지원금 임신기간 비과세. 2026년 소득분(2027년 2월 연말정산)은 종전 규정. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제12조·제50조·제52조, 조특법 제58조·제95조의2·제126조의2 등(2027.1.1. 시행)'
TAGS = ['연말정산', '직장인절세', '월세세액공제', '부양가족공제', '2027세법개정', '부산세무사']
ALTS = ['연말정산 2027 소득분 (표지)', '연말정산 2027 소득분 (상담 질문)', '연말정산 2027 소득분 (공제 늘어나는 것)', '연말정산 2027 소득분 (O·X 퀴즈)', '연말정산 2027 소득분 (계산 예시)', '연말정산 2027 소득분 (조심할 것)', '연말정산 2027 소득분 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
곧 시작될 <b>2027년 1~2월 연말정산은 2026년 소득분</b>이라 지금 규정 그대로입니다. 하지만 <b>2026년 12월 22일 공포된 개정 세법</b>으로 <b>2027년 1월 1일부터 쓰고 내는 돈</b>, 즉 <b>2028년 2월 연말정산</b>부터는 공제 규정이 여러 가지 바뀝니다. 그동안 하나씩 정리한 내용을 직장인 눈높이에서 한 장으로 모았습니다. 새해 소비·월세·대출 계획을 세우실 때 참고하세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>공제가 늘어나는 것</b>: 부양가족 소득요건 <b>300만 원(총급여 750만 원)</b> 이하, 월세 한도 <b>1,400만 원</b>, 문화체육 카드 30%는 총급여 무관, 임신 중 출산지원금 비과세.</li><li><b>조심할 것</b>: 대중교통 카드 <b>40% 삭제</b>, 주택담보대출 이자는 <b>실제로 살아야</b> 공제(2026년까지 받은 대출은 2029년까지 종전).</li><li><b>2027년 2월 연말정산(2026년 소득분)은 종전 규정</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(2026. 12. 22. 공포 소득세법(제22151호)·조세특례제한법(제22152호) 및 각 부칙 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년부터 연말정산이 바뀐다던데, 저는 뭘 챙기면 되나요?"</div>

<h2>1. 2027년 소득분부터 달라지는 것</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>바뀌는 내용</th><th>자세히</th></tr>
<tr><td>부양가족 기본공제</td><td>소득요건 소득금액 100만 → <b>300만 원</b>, 근로소득만 있으면 총급여 500만 → <b>750만 원</b> 이하</td><td><a href="/column/329-dependent-income-limit-3m-2027.html">칼럼 329</a></td></tr>
<tr><td>월세 세액공제</td><td>한도 연 1,000만 → <b>1,400만 원</b>, 공제율 15%(총급여 5,500만 원 이하·청년 17%), 따로 사는 배우자와 합산</td><td><a href="/column/337-monthly-rent-credit-limit-14m-2027.html">칼럼 337</a></td></tr>
<tr><td>신용카드 소득공제</td><td>대중교통 40% 삭제(결제수단별 15%·30%), 문화체육 30% 총급여 무관, 추가 한도 전통시장+문화체육 100만(7천만 원 이하 200만 원)</td><td><a href="/column/343-credit-card-deduction-changes-2027.html">칼럼 343</a></td></tr>
<tr><td>주택자금 공제</td><td>주택담보대출 이자는 실거주해야(기존 대출은 2029년까지 종전), 전세대출 원리금은 따로 사는 배우자도</td><td><a href="/column/335-housing-loan-deduction-changes-2027.html">칼럼 335</a></td></tr>
<tr><td>고향사랑기부금</td><td>10만 원 초과분 공제율이 기부 지자체 권역별로 달라짐</td><td><a href="/column/344-hometown-love-donation-credit-regional-2027.html">칼럼 344</a></td></tr>
<tr><td>출산지원금·보육수당</td><td>임신 중 받은 출산지원금도 비과세, 보육수당 위탁아동 포함</td><td><a href="/column/350-childbirth-support-pregnancy-tax-free-2027.html">칼럼 350</a></td></tr>
<tr><td>중소기업 취업자 감면</td><td>2029년 취업분까지 연장, 지방일수록 감면 기간이 길어짐</td><td><a href="/column/340-sme-employee-tax-reduction-2029-regional.html">칼럼 340</a></td></tr>
</table></div>
<p class="small">※ 청년 범위, 권역별 지역 등 세부 요건은 시행령으로 정합니다. 이 글을 쓰는 2026년 12월 25일 현재 관련 시행령 개정은 공포되지 않았습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>사례</th><th>2026년 소득분</th><th>2027년 소득분</th></tr>
<tr><td>총급여 5천만 원, 무주택 세대주가 월세 연 1,400만 원 납부 → 월세 세액공제(17%)</td><td>1,000만 × 17% = 170만 원</td><td>1,400만 × 17% = <b>238만 원</b></td></tr>
<tr><td>어머니가 근로소득(총급여 700만 원)만 있음 → 기본공제 150만 원</td><td>소득요건 초과로 공제 불가</td><td>공제 가능 → 세금 약 <b>24만 7,500원</b> 감소(15% 구간, 지방소득세 포함)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 월세 세액공제는 결정세액 범위에서 공제되며, 실제 금액은 다른 공제와 세율 구간에 따라 달라집니다. 어머니가 60세 이상 등 다른 부양가족 요건을 갖추었다고 가정했습니다.</p>

<h2>3. 새해에 챙기실 것</h2>
<ul class="check">
<li>☐ 교통비는 2027년부터 <b>체크카드·현금영수증</b>으로 결제하면 30%로 공제율이 높습니다.</li>
<li>☐ 주택담보대출로 산 집에 살지 않는다면 2027년 이후 새 대출 이자는 공제가 안 될 수 있습니다.</li>
<li>☐ 소득이 조금 있는 부모님·배우자도 2027년부터 기본공제 대상이 될 수 있으니 소득을 확인해 두세요.</li>
<li>☐ 월세 계약서·이체 내역을 1년 내내 보관하세요.</li>
<li>☐ 2026년 소득분 연말정산(2027년 2월)은 종전 규정으로 꼼꼼히 챙기세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연말정산 간소화 자료</td><td>공제 항목별 금액</td></tr>
<tr><td>임대차계약서·월세 이체 내역</td><td>월세 세액공제</td></tr>
<tr><td>부양가족 소득 자료</td><td>기본공제 소득요건</td></tr>
<tr><td>대출 약정서·주민등록등본</td><td>주택자금 공제·실거주</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.35"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">직장인 연말정산</div><div class="t">2027년 소득분부터<br>이렇게 달라져요</div><div class="series">종합소득세 절세 series 40편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 님</div><div class="say">연말정산이<br>바뀐다는데<br><span class="mk">뭘 챙겨요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년에 쓰는 돈부터<br><span class="hl">7가지</span>가 달라요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">늘어나는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 소득분부터</div><div class="h1" style="margin-top:8px">공제가 늘어나요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">부양가족 소득요건<br><span style="color:#1f8a57">300만 원(총급여 750만)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">월세 한도<br><span style="color:#1b5fa8">1,400만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">문화체육 카드 30%<br><span style="color:#c0392b">총급여 관계없이</span></div></div>
</div>
{FT(3, True, '소득세법 제50조, 조특법 제95조의2·제126조의2')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년 2월 연말정산부터<br>바뀐 규정이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 바뀐 규정은<br><b style="font-weight:900">2028년 2월 정산</b>부터예요.</div>
{FT(4, True, '각 법률 부칙')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월세 연 1,400만 원, 총급여 5천 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">월세 세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년분</small><b style="color:#2fa36b;font-size:58px">170만</b></div><div class="op">→</div><div class="bx"><small>2027년분</small><b style="color:#ff5c8a;font-size:58px">238만</b></div></div>
<div class="total" style="top:610px"><small>늘어나는 공제</small><b>68만 원</b><span>한도 1,000만 → 1,400만 × 17%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">결정세액<br><b style="color:#e0463c">범위에서 공제</b></div>
{FT(5, True, '조특법 제95조의2')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년 소득분부터</div><div class="h1" style="margin-top:8px">조심할 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">대중교통 40%<br><span style="color:#c0392b">별도 공제율 삭제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">주택담보대출 이자<br><span style="color:#1b5fa8">실거주해야 공제</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">고향사랑기부<br><span style="color:#1f8a57">지역별 공제율</span></div></div>
</div>
{FT(6, True, '소득세법 제52조, 조특법 제58조·제126조의2')}</div>""",
CTA('2027년 연말정산 준비,', '<span class="hl">새해 첫날</span>부터 시작!', '2026.12.25'),
]
