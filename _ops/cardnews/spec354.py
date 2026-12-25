import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 354
SLUG = 'rnd-investment-credit-regional-weight-2027'
CAT = '법인세·종합소득세'
DATE = '2026-12-25'
TITLE = '지방에서 사업하시면 연구개발비·시설투자 세액공제가 최대 1.5배 — 2027년 과세연도부터 지방우대권역 1권역 100%·2권역 110%·3권역 130%·4권역 150%를 곱합니다, 2027년 세법 개정 "지방우대권역" 한눈에 보기'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제10조①과 제24조①로 2027년 1월 1일 이후 개시하는 과세연도부터 연구·인력개발비 세액공제율과 통합투자세액공제 기본공제율에 연구개발비 발생 지역·투자지역의 지방우대권역별 비율(1권역 100분의 100, 2권역 110, 3권역 130, 4권역 150)을 곱합니다(연구개발비 공제율은 100분의 50 한도). 2026년 이전 개시 과세연도분은 종전 규정(부칙 제41조·제44조). 창업중소기업 감면·중소기업 취업자 감면·고향사랑기부금 공제 등 같은 개정의 권역별 제도도 함께 정리. 권역은 대통령령. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제10조①1호나목·제24조①2호가목5)(2027.1.1. 시행), 법률 제22152호 부칙 제41조·제44조'
TAGS = ['연구개발세액공제', '통합투자세액공제', '지방우대권역', '중소기업', '2027세법개정', '부산세무사']
ALTS = ['지방우대권역 세액공제 (표지)', '지방우대권역 세액공제 (상담 질문)', '지방우대권역 세액공제 (권역별 비율)', '지방우대권역 세액공제 (O·X 퀴즈)', '지방우대권역 세액공제 (계산 예시)', '지방우대권역 세액공제 (모아보기)', '지방우대권역 세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>2026년 12월 22일 공포된 개정 조세특례제한법</b>을 읽다 보면 <b>"지방우대권역"</b>이라는 말이 여러 번 나옵니다. 수도권에서 멀고 지역 여건이 어려운 곳일수록 1권역에서 4권역으로 높아지는데, 그 권역에 따라 감면·공제를 더 주겠다는 것입니다. 이번 글에서는 중소기업 사장님들이 많이 받으시는 <b>연구·인력개발비 세액공제</b>와 <b>통합투자세액공제</b>에 새로 붙는 <b>지역 가중 비율</b>을 정리하고, 같은 개정에서 권역에 따라 달라지는 다른 제도도 한눈에 모아 보겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2027년 1월 1일 이후 개시하는 과세연도</b>부터 연구개발비·시설투자 세액공제율에 <b>지역 비율</b>을 곱합니다: 1권역 <b>100%</b>, 2권역 <b>110%</b>, 3권역 <b>130%</b>, 4권역 <b>150%</b>.</li><li>예: 중소기업 일반 시설투자 기본공제 10%는 4권역이면 <b>15%</b>, 일반 연구개발비 당기분 25%는 4권역이면 <b>37.5%</b>(연구개발비는 50% 한도).</li><li>어느 지역이 몇 권역인지는 <b>시행령</b>으로 정하며, 2026년 이전 개시 과세연도분은 종전 규정입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제10조①제1호나목·제3호, 제24조①제2호가목5), 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제41조·제44조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부산 공장에 설비를 늘리려는데, 지방이면 세액공제를 더 받는다는 게 맞나요?"</div>

<h2>1. 연구개발비·투자 세액공제 지역 비율</h2>
<div class="tbl"><table>
<tr><th>지방우대권역</th><th>곱하는 비율</th><th>중소기업 일반 시설투자(기본 10%)</th><th>중소기업 일반 R&amp;D 당기분(25%)</th></tr>
<tr><td>1권역</td><td>100%</td><td>10%</td><td>25%</td></tr>
<tr><td>2권역</td><td>110%</td><td>11%</td><td>27.5%</td></tr>
<tr><td>3권역</td><td>130%</td><td>13%</td><td>32.5%</td></tr>
<tr><td>4권역</td><td>150%</td><td>15%</td><td>37.5%</td></tr>
</table></div>
<p class="small">※ 연구개발비는 신성장·원천기술, 국가전략기술, 일반 연구·인력개발비(증가분·당기분 방식) 모두에 지역 비율이 들어가고, 곱한 공제율은 100분의 50을 한도로 합니다. 투자세액공제는 <b>기본공제</b>에 지역 비율을 곱하며, 직전 3년 평균을 넘는 투자분의 추가공제(10%)는 따로 계산합니다. 연구개발비 발생 지역·투자지역의 판단 방법은 시행령으로 정합니다.</p>

<h2>2. 2027년 세법 개정 "지방우대권역" 모아보기</h2>
<div class="tbl"><table>
<tr><th>제도</th><th>권역에 따라 달라지는 것</th><th>자세히</th></tr>
<tr><td>창업중소기업 세액감면</td><td>일반 창업 25%~70%, 청년 창업 50%·75%·100% (2027년 이후 창업분)</td><td><a href="/column/353-startup-sme-tax-reduction-regional-2027.html">칼럼 353</a></td></tr>
<tr><td>중소기업 취업자 소득세 감면</td><td>청년 90% 감면 기간 5년(1권역)~10년(4권역) 등</td><td><a href="/column/340-sme-employee-tax-reduction-2029-regional.html">칼럼 340</a></td></tr>
<tr><td>고향사랑기부금 세액공제</td><td>10만 원 초과분 공제율 40·50%, 20만 원 초과분 15·25% (2027년 기부분)</td><td><a href="/column/344-hometown-love-donation-credit-regional-2027.html">칼럼 344</a></td></tr>
<tr><td>연구·인력개발비 세액공제</td><td>공제율 × 100%~150% (2027년 개시 과세연도)</td><td>이 글</td></tr>
<tr><td>통합투자세액공제</td><td>기본공제율 × 100%~150% (2027년 개시 과세연도)</td><td>이 글</td></tr>
</table></div>
<p class="small">※ 지방우대권역은 「지방자치분권 및 균형성장에 관한 특별법」 시행령의 지방우대지수를 반영해 대통령령으로 정합니다(제6조①2호가목1)). 이 글을 쓰는 2026년 12월 25일 현재 조세특례제한법 시행령의 권역 규정은 공포되지 않았습니다. 시행령이 나오면 부산을 포함한 지역별 권역을 이 글에 보완하겠습니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>중소기업이 2027년에 일반 사업용 설비 <b>10억 원</b>을 투자하고(추가공제 없음), 일반 연구·인력개발비 <b>1억 원</b>을 당기분 방식으로 공제받는다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>권역</th><th>투자세액공제(기본)</th><th>연구개발비 세액공제</th></tr>
<tr><td>1권역</td><td>1억 원</td><td>2,500만 원</td></tr>
<tr><td>2권역</td><td>1억 1,000만 원</td><td>2,750만 원</td></tr>
<tr><td>3권역</td><td>1억 3,000만 원</td><td>3,250만 원</td></tr>
<tr><td>4권역</td><td><b>1억 5,000만 원</b></td><td><b>3,750만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 공제액은 최저한세, 농어촌특별세, 이월공제, 다른 감면과의 중복 배제 등에 따라 달라집니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 2027년 투자·연구개발 계획이 있다면 사업장·연구소가 있는 곳의 <b>권역</b>을 시행령 공포 후 확인하세요.</li>
<li>☐ 연구개발비 공제는 시행령의 연구개발비 요건과 증빙이 필요하고, 신성장·원천기술·국가전략기술 연구개발비는 <b>구분경리</b>를 해야 합니다(제10조④).</li>
<li>☐ 투자 후 5년 이내 다른 목적으로 전용하면 공제세액과 이자상당액을 추징합니다(제24조③).</li>
<li>☐ 2026년 이전 개시 과세연도분(2026년 12월 결산법인의 2026년분 등)은 종전 공제율로 신고합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>투자 계획·계약서</td><td>투자 자산·지역·시기</td></tr>
<tr><td>연구소 인정서·연구개발비 명세</td><td>공제 대상 연구개발비</td></tr>
<tr><td>최근 3년 투자 내역</td><td>추가공제 계산</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffd27a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9ec5ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">지방에서 사업하시면</div><div class="t">R&amp;D·투자 공제<br>최대 1.5배</div><div class="series">세법 개정 series 26편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 대표님</div><div class="say">지방 공장 설비,<br>공제를<br><span class="mk">더 받나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년분부터<br><span class="hl">권역별 가중</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">공제율에 곱하는 비율</div><div class="h1" style="margin-top:8px">지방우대권역</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1권역 100%<br><span style="color:#1f8a57">2권역 110%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">3권역<br><span style="color:#1b5fa8">130%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">4권역<br><span style="color:#c0392b">150%</span></div></div>
</div>
{FT(3, True, '조특법 제10조①·제24조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">R&amp;D 공제율은<br>4권역이면 끝없이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">올라간다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 곱한 공제율은<br><b style="font-weight:900">50%가 한도</b>예요.</div>
{FT(4, True, '조특법 제10조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">중소기업 설비 10억 원 투자 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">기본공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1권역</small><b style="color:#2fa36b;font-size:58px">1억</b></div><div class="op">→</div><div class="bx"><small>4권역</small><b style="color:#ff5c8a;font-size:58px">1.5억</b></div></div>
<div class="total" style="top:610px"><small>R&amp;D 1억 원(당기분)</small><b>2,500만→3,750만</b><span>25% × 100% → 150%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">권역은<br><b style="color:#e0463c">시행령으로 정해요</b></div>
{FT(5, True, '조특법 제10조①3호·제24조①2호')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">권역이 중요해진 제도</div><div class="h1" style="margin-top:8px">모아보기</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">창업중소기업 감면<br><span style="color:#1f8a57">25~100%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">중소기업 취업자 감면<br><span style="color:#1b5fa8">5~10년</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">고향사랑기부금<br><span style="color:#c0392b">지역별 공제율</span></div></div>
</div>
{FT(6, True, '조특법 제6조·제30조·제58조')}</div>""",
CTA('지방 투자·R&amp;D,', '<span class="hl">권역</span>부터 확인하세요!', '2026.12.25'),
]
