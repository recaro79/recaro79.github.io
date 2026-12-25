import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 338
SLUG = 'family-business-succession-gift-2027-reform'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '2027년 7월 1일 증여분부터 가업승계 증여세 과세특례도 바뀝니다 — 부모 경영 20년 이상·가업상속공제와 같은 업종·기술 요건, 한도는 경영 연수 × 20억 원(50년 이상 1,000억 원), 사후관리 10년, 10억 원 공제·10% 세율은 그대로'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제30조의6으로 2027년 7월 1일 이후 증여받는 경우 가업승계 증여세 과세특례는 부모가 20년 이상 경영하고 상속세 및 증여세법 제18조의2①1호의 가업 요건(별표 업종·전문기술 심사 등)을 갖춘 기업에만 적용되고, 한도는 경영 연수×20억 원(50년 이상 1,000억 원), 사후관리기간은 5년에서 10년으로 늘어납니다. 10억 원 공제 후 10%(120억 원 초과분 20%) 세율은 같습니다. 2027년 6월 30일까지 증여분은 종전 규정. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제30조의6(2027.7.1. 시행), 법률 제22152호 부칙 제1조·제49조'
TAGS = ['증여세', '가업승계', '증여세과세특례', '사후관리', '2027세법개정', '부산세무사']
ALTS = ['가업승계 증여 특례 2027 (표지)', '가업승계 증여 특례 2027 (상담 질문)', '가업승계 증여 특례 2027 (바뀌는 것)', '가업승계 증여 특례 2027 (O·X 퀴즈)', '가업승계 증여 특례 2027 (계산 예시)', '가업승계 증여 특례 2027 (챙길 것)', '가업승계 증여 특례 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님이 살아 계실 때 회사 주식을 자녀에게 넘기면, <b>10억 원을 공제하고 10% 세율</b>로 증여세를 매기는 <b>가업승계 증여세 과세특례</b>를 받을 수 있습니다(<a href="/column/22-family-business-succession-gift.html">칼럼 22</a>). <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년 7월 1일 이후 증여분</b>부터 이 특례의 요건이 <b>가업상속공제와 똑같이</b> 바뀝니다(<a href="/column/336-family-business-inheritance-deduction-2027-reform.html">칼럼 336</a>). 경영 기간이 20년에 못 미치는 회사라면 <b>2027년 6월 30일까지</b>가 지금 규정으로 증여할 수 있는 기간입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>대상</b>: 부모(60세 이상)가 <b>20년 이상</b> 경영(지금 10년)하고, 가업상속공제와 같은 <b>업종·기술 요건</b>을 갖춘 중소·중견기업의 주식을 18세 이상 자녀가 증여받아 승계하는 경우.</li><li><b>한도</b>: 과세가액 <b>경영 연수 × 20억 원</b>(50년 이상 <b>1,000억 원</b>). 지금은 10년 300억·20년 400억·30년 600억 원. <b>10억 원 공제, 10%(120억 원 초과분 20%)</b>는 그대로.</li><li><b>사후관리</b>: <b>5년 → 10년</b>. 2027년 6월 30일까지 증여분은 종전 규정(부칙 제49조).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제30조의6(2027. 7. 1. 시행), 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조제1호·제49조·제50조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"회사를 세운 지 17년 됐습니다. 아들에게 주식을 미리 넘기려는데, 내년에 법이 바뀐다면서요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2027.6.30. 증여분까지</th><th>2027.7.1. 증여분부터</th></tr>
<tr><td>부모 경영 기간</td><td>10년 이상</td><td><b>20년 이상</b></td></tr>
<tr><td>가업 요건</td><td>중소·중견기업(매출 5천억 원 이상 제외)</td><td>상증법 제18조의2①1호 요건 전부 — 중소·중견기업 + <b>별표 업종·백년소상공인·명문장수기업 또는 전문 기술 심사</b></td></tr>
<tr><td>과세가액 한도</td><td>300억 / 400억 / 600억 원</td><td><b>경영 연수 × 20억 원</b>(50년 이상 1,000억 원)</td></tr>
<tr><td>공제·세율</td><td colspan="2">10억 원 공제 후 10%, 과세표준 120억 원 초과분 20% — 같음</td></tr>
<tr><td>사후관리기간</td><td>증여일부터 5년</td><td>증여일부터 <b>10년</b></td></tr>
<tr><td>업종 2개 이상</td><td>—</td><td>업종별 매출액 비율 등으로 안분</td></tr>
</table></div>
<p class="small">※ 사후관리기간 안에 정당한 사유 없이 가업에 종사하지 않거나 휴·폐업하거나 증여받은 지분이 줄면 일반 증여세와 이자상당액을 냅니다. 가업승계 증여세 납부유예(조특법 제30조의7)도 2027년 7월 1일 증여분부터 바뀝니다(부칙 제50조). 세부 요건은 개정 시행령이 나오면 보완하겠습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>부모님이 <b>25년</b> 경영한 회사의 주식(가업자산상당액) <b>100억 원</b>을 자녀 1명에게 증여한다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>증여세 산출세액</th></tr>
<tr><td>가업승계 과세특례 (한도 25년 × 20억 = 500억 원 안)</td><td>(100억 − 10억) × 10%</td><td><b>9억 원</b></td></tr>
<tr><td>(참고) 일반 증여세 (성년 자녀 공제 5천만 원)</td><td>99억 5천만 × 50% − 누진공제 4억 6천만</td><td>45억 1,500만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(신고세액공제 등 제외). 특례로 증여한 주식은 나중에 상속 때 증여 시기와 관계없이 상속세 과세가액에 더해 정산합니다(조특법 제30조의6⑤·제30조의5 준용). 부모님 경영 기간이 <b>17년</b>이라면 2027년 6월 30일까지 증여는 지금 규정(한도 300억 원)으로 특례가 되지만, 7월 1일 이후에는 대상이 아닙니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 부모님의 <b>경영 기간</b>(대표이사 재직·최대주주 기간 등)이 20년 이상인지 확인하세요.</li>
<li>☐ 회사의 <b>주된 업종</b>이 새 요건(별표 업종 또는 전문 기술 인정)을 충족하는지 미리 점검하세요.</li>
<li>☐ 20년 미만이라면 <b>2027년 6월 30일까지</b> 증여할지, 상속 때까지 기다릴지 비교가 필요합니다.</li>
<li>☐ 사후관리 10년 동안 지분 유지·가업 종사 계획을 함께 세우세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>법인 등기부등본·주주명부</td><td>부모 경영 기간·지분</td></tr>
<tr><td>최근 3년 재무제표</td><td>주식 평가·업종별 매출</td></tr>
<tr><td>특허·인증 서류</td><td>전문 기술 요건</td></tr>
<tr><td>자녀 재직 증빙</td><td>가업 승계(종사) 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffffff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027.7.1. 증여분부터</div><div class="t">가업승계 증여 특례<br>요건이 바뀝니다</div><div class="series">세법 개정 series 10편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 대표님</div><div class="say">회사 17년째,<br>아들에게 주식을<br><span class="mk">미리 넘기려면?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027.6.30.까지가<br><span class="hl">지금 규정</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">새 가업승계 증여 특례</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">부모 경영<br><span style="color:#1f8a57">10년 → 20년 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">한도<br><span style="color:#1b5fa8">경영 연수 × 20억</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사후관리<br><span style="color:#c0392b">5년 → 10년</span></div></div>
</div>
{FT(3, True, '조특법 제30조의6(2027.7.1.)')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년 7월부터는<br>세율도 10%에서<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">20%로 오른다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">10억 원 공제·10%</b><br>(120억 원 초과분 20%)는 그대로예요.</div>
{FT(4, True, '조특법 제30조의6①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">주식 100억 원 증여 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>가업승계 특례</small><b style="color:#2fa36b;font-size:58px">9억</b></div><div class="op">vs</div><div class="bx"><small>일반 증여</small><b style="color:#ff5c8a;font-size:50px">45.15억</b></div></div>
<div class="total" style="top:610px"><small>특례로 줄어드는 세금</small><b>약 36억 원</b><span>(100억 − 10억) × 10%, 부모 경영 25년</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">상속 때는<br><b style="color:#e0463c">다시 합산해 정산</b></div>
{FT(5, True, '조특법 제30조의6, 상증법 제56조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">증여 전</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">경영 기간<br><span style="color:#1f8a57">20년 이상인지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">업종·기술<br><span style="color:#1b5fa8">새 요건 충족?</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">증여 시기<br><span style="color:#c0392b">2027.6.30. 전후 비교</span></div></div>
</div>
{FT(6, True, '조특법 부칙 제49조')}</div>""",
CTA('가업승계 증여,', '<span class="hl">시기</span>가 중요합니다!', '2026.12.25'),
]
