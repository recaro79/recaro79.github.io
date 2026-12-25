import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 367
SLUG = 'domestic-production-tax-credit-2027'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '국내에서 만들어 국내에 팔면 세액공제 — 2027년 신설 "국내생산세액공제", 태양광·풍력·이차전지·반도체·핵심소재·AI로봇부품·전기차 적격품목 판매량 × 품목별 공제액 × 지역 비율, 2036년까지(2034년부터 단계 축소)'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제29조로 국내생산세액공제가 신설되었습니다. 2027년 1월 1일 이후 개시하는 과세연도부터 2036년 12월 31일이 속하는 과세연도까지, 내국인이 태양광 발전·풍력 발전·이차전지·반도체·핵심소재·인공지능로봇부품·전기자동차 분야의 적격품목(시행령)을 직접 국내 생산(통합투자세액공제 받은 설비 제외)하고 직접 국내에 판매하면 판매량 × 품목별 공제액(시행령) × 생산지역 비율(지방우대권역 100~150%) × 연도별 비율(2033년까지 100%, 2034년 75%, 2035년 50%, 2036년 25%)을 소득세·법인세에서 공제. 한도는 생산 직접비용의 50%와 설비 투자누계액 50%(기공제액 차감) 중 적은 금액. 자료 10년 보관. 부칙 제10조. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제29조(2027.1.1. 시행) — 국내생산세액공제, 법률 제22152호 부칙 제10조'
TAGS = ['국내생산세액공제', '법인세', '이차전지', '반도체', '2027세법개정', '부산세무사']
ALTS = ['국내생산세액공제 (표지)', '국내생산세액공제 (상담 질문)', '국내생산세액공제 (대상 분야)', '국내생산세액공제 (O·X 퀴즈)', '국내생산세액공제 (계산 예시)', '국내생산세액공제 (요건)', '국내생산세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지금까지 기업 세액공제는 주로 <b>투자</b>(통합투자세액공제)나 <b>연구개발</b>(R&amp;D 세액공제)에 따라 주어졌습니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>에는 처음으로 <b>"국내에서 생산해 국내에서 판매한 양"</b>에 따라 세금을 깎아 주는 <b>국내생산세액공제</b>(제29조)가 신설되었습니다. 태양광·풍력·이차전지·반도체 등 전략 품목을 만드는 제조기업, 그리고 그 협력업체 대표님들께서 눈여겨보실 제도입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>대상</b>: 태양광 발전, 풍력 발전, 이차전지, 반도체, 핵심소재, 인공지능로봇부품, 전기자동차 분야의 <b>적격품목</b>(시행령으로 정함)을 <b>직접 국내 생산·직접 국내 판매</b>하는 내국인.</li><li><b>공제액</b>: 판매량 × 품목별 공제액(시행령) × <b>생산지역 비율</b>(지방우대권역 100~150%) × <b>연도별 비율</b>(2033년까지 100%, 2034년 75%, 2035년 50%, 2036년 25%).</li><li><b>한도</b>: 생산 직접비용의 50%와 설비 투자누계액의 50%(이미 공제받은 금액 차감) 중 적은 금액. <b>2027년 이후 개시 과세연도</b>부터 2036년까지.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제29조, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제10조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"저희가 이차전지 부품을 국내 공장에서 만들어 국내 업체에 납품하는데, 새로 생긴 세액공제 대상이 되나요?"</div>

<h2>1. 공제 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>요건</th></tr>
<tr><td rowspan="3">생산</td><td>해당 내국인이 <b>직접 생산</b></td></tr>
<tr><td>핵심 공정의 국내 수행, 국내 지출 비용 비중 등 시행령 <b>국내생산 요건</b> 충족</td></tr>
<tr><td>생산에 직접 쓴 사업용 유형자산이 <b>통합투자세액공제(제24조)를 받은 자산이 아닐 것</b></td></tr>
<tr><td rowspan="5">판매</td><td>해당 내국인이 <b>직접 판매</b></td></tr>
<tr><td>공급장소가 <b>국내</b>(국내에서 받은 상태 그대로 수출 등 시행령 예외)</td></tr>
<tr><td>생산한 과세연도 또는 다음 과세연도에 판매</td></tr>
<tr><td>특수관계인에게 팔면 영리 목적 거래임을 확인하는 자료 제출</td></tr>
<tr><td>중고품이 아닐 것</td></tr>
</table></div>
<p class="small">※ 적격품목은 탄소중립·공급망 안정 등 전략적 중요성, 현재 수익성 부족, 국내 생산기반 취약 등 요건을 갖춘 품목으로 시행령에서 정합니다. 이 글을 쓰는 2026년 12월 25일 현재 시행령(품목·품목별 공제액·권역)은 공포되지 않았습니다.</p>

<h2>2. 공제액·한도·사후관리</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>공제액</td><td>적격품목 판매량 × [품목별 공제액(시행령) × 생산지역 비율 × 연도별 비율]</td></tr>
<tr><td>생산지역 비율</td><td>지방우대권역 1권역 100%, 2권역 110%, 3권역 130%, 4권역 150%(제10조①1호나목 준용)</td></tr>
<tr><td>연도별 비율</td><td>2027~2033년이 속하는 과세연도 100%, 2034년 75%, 2035년 50%, 2036년 25%</td></tr>
<tr><td>한도</td><td>① 그 해 적격품목 생산 직접비용의 50% ② 생산설비 투자누계액의 50% − 이미 공제받은 금액 → 둘 중 적은 금액</td></tr>
<tr><td>신청·보관</td><td>세액공제 신청, 생산비용·생산량·판매량 입증자료 <b>10년 보관</b> 및 제출</td></tr>
</table></div>
<p class="small">※ 같은 설비에 통합투자세액공제를 받으면 국내생산세액공제를 받을 수 없으므로, 둘 중 어느 쪽이 유리한지 비교해야 합니다. 통합투자세액공제 취소 신청 특례(제29조의2)도 함께 신설되었습니다.</p>

<h2>3. 계산 예시 (가상 사례 — 공제액은 임의 가정)</h2>
<p>시행령 공제액이 아직 정해지지 않았으므로, 구조를 이해하기 위해 <b>품목별 공제액을 1개당 1만 원으로 임의 가정</b>하고 3권역 공장에서 2027년에 <b>10만 개</b>를 국내 판매했다고 가정하겠습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>계산상 공제액</td><td>10만 개 × 1만 원 × 130% × 100%</td><td>13억 원</td></tr>
<tr><td>한도 ①(생산 직접비용 50억 원 가정)</td><td>50억 × 50%</td><td>25억 원</td></tr>
<tr><td>한도 ②(투자누계액 30억 원 가정)</td><td>30억 × 50% − 0</td><td>15억 원</td></tr>
<tr><td>공제액</td><td>min(13억, 25억, 15억)</td><td><b>13억 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례이며, 1개당 공제액 1만 원은 설명을 위한 임의 가정입니다. 실제 공제액은 시행령에서 정하는 품목별 금액에 따릅니다. 최저한세·농어촌특별세 등은 별도입니다.</p>

<h2>4. 대표님이 지금 준비하실 것</h2>
<ul class="check">
<li>☐ 우리 제품이 7개 분야의 <b>적격품목</b>에 들어갈 가능성이 있는지 시행령 발표를 주시하세요.</li>
<li>☐ 생산설비에 대해 <b>통합투자세액공제와 국내생산세액공제 중 유리한 쪽</b>을 미리 비교하세요.</li>
<li>☐ 품목별 <b>생산비용·생산량·판매량</b>을 구분해 관리하는 원가 체계를 갖추세요(10년 보관).</li>
<li>☐ 공장 소재지의 <b>지방우대권역</b>에 따라 공제액이 최대 1.5배가 됩니다(<a href="/column/354-rnd-investment-credit-regional-weight-2027.html">칼럼 354</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>제품 목록·생산 공정 설명</td><td>적격품목·국내생산 요건</td></tr>
<tr><td>원가 명세서·판매 내역</td><td>생산비용·판매량</td></tr>
<tr><td>설비 투자 내역·투자세액공제 신청 내역</td><td>한도·중복 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sky">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#e0f0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">국내에서 만들어 국내에 팔면</div><div class="t">국내생산세액공제<br>2027년 신설</div><div class="series">법인세 절세 series 21편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">제조업 대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 대표님</div><div class="say">국내 공장 이차전지 부품,<br>새 공제<br><span class="mk">대상인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">적격품목이면<br><span class="hl">판매량</span>만큼 공제</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 분야 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">적격품목 7개 분야</div><div class="h1" style="margin-top:8px">대상 분야</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">태양광 · 풍력<br><span style="color:#1f8a57">재생에너지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">이차전지 · 반도체<br><span style="color:#1b5fa8">핵심소재</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">AI로봇부품<br><span style="color:#c0392b">전기자동차</span></div></div>
</div>
{FT(3, True, '조특법 제29조②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">투자세액공제 받은<br>설비로 만들어도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 투자공제 받은 설비는<br><b style="font-weight:900">제외</b>돼요.</div>
{FT(4, True, '조특법 제29조①1호다목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1개당 1만 원 임의 가정, 10만 개</div><div class="h1" style="font-size:62px;margin-top:6px">3권역 공장</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>기본</small><b style="color:#2fa36b;font-size:58px">10억</b></div><div class="op">×</div><div class="bx"><small>3권역</small><b style="color:#ff5c8a;font-size:58px">130%</b></div></div>
<div class="total" style="top:610px"><small>공제액(한도 안)</small><b>13억 원</b><span>실제 공제액은 시행령</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">한도: 생산비용·투자누계<br><b style="color:#e0463c">각 50% 중 적은 금액</b></div>
{FT(5, True, '조특법 제29조③④')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2034년부터 줄어요</div><div class="h1" style="margin-top:8px">연도별 비율</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2027~2033년<br><span style="color:#1f8a57">100%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2034년 · 2035년<br><span style="color:#1b5fa8">75% · 50%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2036년<br><span style="color:#c0392b">25% 후 종료</span></div></div>
</div>
{FT(6, True, '조특법 제29조③3호')}</div>""",
CTA('국내생산세액공제,', '<span class="hl">원가 관리</span>부터 준비하세요!', '2026.12.25'),
]
