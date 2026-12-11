import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 309
SLUG = 'diligent-business-owner-medical-education-credit'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '사장님도 의료비·교육비 세액공제를 받을 수 있습니다 — 성실사업자·성실신고확인서 제출자는 의료비·교육비 15%, 월세 15~17%, 현행 법률상 2026년 지출분까지, 의료비 문턱은 사업소득금액의 3%'
DESC = '원래 의료비·교육비 세액공제는 근로소득자 몫이지만, 일정 요건을 갖춘 성실사업자나 성실신고확인서를 제출한 사업자는 조세특례제한법 제122조의3에 따라 의료비·교육비의 15%(미숙아 등 20%, 난임시술 30%)와 월세의 15~17%를 사업소득 소득세에서 공제받습니다. 현행 법률상 2026년 12월 31일이 속하는 과세연도 지출분까지이고, 의료비 문턱은 총급여 대신 사업소득금액의 3%입니다. 2026-12-11 현행 법령 기준.'
OGDESC = '조특법 제122조의3, 시행령 제117조의3, 소득세법 제59조의4'
TAGS = ['성실사업자', '성실신고확인', '의료비세액공제', '교육비세액공제', '사업자월세공제', '부산세무사']
ALTS = ['성실사업자 의료비·교육비 공제 (표지)', '성실사업자 의료비·교육비 공제 (상담 질문)', '성실사업자 의료비·교육비 공제 (대상)', '성실사업자 의료비·교육비 공제 (O·X 퀴즈)', '성실사업자 의료비·교육비 공제 (계산)', '성실사업자 의료비·교육비 공제 (주의)', '성실사업자 의료비·교육비 공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>"직장인은 의료비·교육비를 돌려받는데, 사업자는 왜 못 받나요?"</b>라는 질문을 자주 받습니다. 원칙적으로 이 공제는 근로소득자 몫이지만, <b>성실사업자</b>나 <b>성실신고확인서를 제출한 사업자</b>는 조세특례제한법에 따라 의료비·교육비·월세 세액공제를 받을 수 있습니다. 현행 법률상 <b>2026년 지출분까지</b>이니 올해 영수증을 꼭 챙기세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>성실사업자</b>(요건 충족) 또는 <b>성실신고확인서 제출 사업자</b>는 의료비·교육비의 <b>15%</b>(미숙아 등 의료비 20%, 난임시술 30%)를 공제받습니다.</li><li>의료비 문턱은 총급여 대신 <b>사업소득금액의 3%</b>이고, 월세는 종합소득금액 7천만 원 이하일 때 <b>15%(4,500만 원 이하 17%)</b>, 연 1천만 원 한도입니다.</li><li>현행 법률상 <b>2026년 12월 31일이 속하는 과세연도</b> 지출분까지 적용되고, 이 공제를 받으면 표준세액공제는 받지 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제122조의3, 같은 법 시행령 제117조의3, 소득세법 제59조의4 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 아버지 병원비가 800만 원, 대학생 딸 등록금이 900만 원 나갔습니다. 사업자라서 공제가 안 되나요?"</div>

<h2>1. 누가 받을 수 있나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>요건</th></tr>
<tr><td>성실신고확인 대상 사업자</td><td><b>성실신고확인서를 제출</b>한 경우(<a href="/column/06-faithful-return-confirmation.html">칼럼 06</a>)</td></tr>
<tr><td>성실사업자</td><td>소득세법상 성실사업자(사업용계좌 신고 등 요건)로서 다음을 모두 충족<br>① 해당 연도 신고 수입금액이 직전 3개 과세기간 연평균 수입금액의 <b>50% 초과</b><br>② 과세기간 개시일 현재 <b>2년 이상 계속 사업</b><br>③ 체납·최근 3년 조세범 처벌·세금계산서 위반·세무조사 과소신고 10% 이상 경정 등 결격 사유가 없을 것</td></tr>
</table></div>
<p class="small">※ 조특법 제122조의3①, 시행령 제117조의3④.</p>

<h2>2. 공제 내용</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>공제율·한도</th></tr>
<tr><td>의료비</td><td>15%(미숙아·선천성이상아 20%, 난임시술 30%). 소득세법 의료비 공제를 준용하되 "총급여" 대신 <b>사업소득금액의 3%</b>를 넘는 부분, 일반 가족 연 700만 원 한도(본인·65세 이상·장애인 등은 한도 없음)</td></tr>
<tr><td>교육비</td><td>15%. 대학생 1명당 연 900만 원, 취학 전·초중고 1명당 연 300만 원 한도 등</td></tr>
<tr><td>월세</td><td>종합소득금액 7천만 원 이하 15%, 4,500만 원 이하 17%, 월세 연 1천만 원 한도</td></tr>
<tr><td>전체 한도</td><td>사업소득에 대한 소득세를 넘는 부분은 없는 것으로 봄</td></tr>
</table></div>

<h2>3. 계산 예시</h2>
<p>성실신고확인서를 제출하는 이○○ 사장님(가칭)의 사업소득금액이 <b>1억 원</b>이고, 올해 72세 아버지(기본공제대상자) 병원비 <b>800만 원</b>, 대학생 딸 등록금 <b>900만 원</b>을 냈습니다.</p>
<div class="tbl"><table>
<tr><th>항목</th><th>계산</th><th>세액공제</th></tr>
<tr><td>의료비</td><td>(800만 − 1억 × 3%) × 15% = 500만 × 15%</td><td>750,000원</td></tr>
<tr><td>교육비</td><td>900만 × 15%</td><td>1,350,000원</td></tr>
<tr><td><b>합계</b></td><td></td><td><b>2,100,000원</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 65세 이상 부모님 의료비는 700만 원 한도가 없습니다. 이 공제를 신청하면 표준세액공제(연 7만 원, 성실사업자 12만 원)는 받지 않습니다(소득세법 제59조의4⑨2호).</p>

<h2>4. 주의하실 점</h2>
<ul class="check">
<li>☐ 현행 법률상 <b>2026년 지출분까지</b>입니다. 연장 여부는 국회 세법 개정을 확인해야 합니다.</li>
<li>☐ 공제를 받은 뒤 사업소득을 <b>20%(성실신고확인 사업자는 10%) 이상 적게 신고</b>한 것으로 경정되면 공제세액을 전액 추징하고, 그 뒤 3년간 공제를 받지 못합니다(제122조의3⑤⑥).</li>
<li>☐ 병원비·학비는 <b>사업 경비가 아니라</b> 이 세액공제로 처리합니다(<a href="/column/47-household-expense-disallowance.html">칼럼 47</a>).</li>
<li>☐ 연말정산 의료비 규정도 함께 확인했다(<a href="/column/155-medical-expense-tax-credit.html">칼럼 155</a>).</li>
</ul>
<p>사장님도 받을 수 있는 공제를 놓치지 않도록, 올해 영수증을 함께 정리해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>의료비·교육비 영수증(홈택스 간소화 자료)</td><td>공제 대상 금액</td></tr>
<tr><td>최근 3년 종합소득세 신고서</td><td>수입금액 50% 요건·성실신고 여부</td></tr>
<tr><td>가족관계증명서·월세 계약서</td><td>기본공제대상자·월세</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">성실사업자 세액공제</div><div class="t">사장님도 의료비·<br>교육비 공제 받아요</div><div class="series">종합소득세 절세 series 35편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">이○○ 사장님</div><div class="say">병원비·등록금,<br>사업자는 <span class="mk">공제가</span><br>안 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">성실신고확인이면<br><span class="hl">15% 공제</span>돼요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>''',
# 3 대상
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 사장님</div><div class="h1" style="margin-top:8px">공제 대상</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">성실신고확인서<br><span style="color:#1f8a57">제출한 사업자</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">성실사업자<br><span style="color:#1b5fa8">수입 50%↑·2년 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">체납·조세범 등<br><span style="color:#c0392b">결격 사유 없음</span></div></div>
</div>
{FT(3, True, '조특법 제122조의3①, 시행령 제117조의3④')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">이 공제는<br>앞으로도 계속<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">확정돼 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 현행 법률상<br><b style="font-weight:900">2026년 지출분까지</b>예요.</div>
{FT(4, True, '조세특례제한법 제122조의3①③')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">사업소득금액 1억 · 성실신고확인 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">돌려받는 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>부모님 병원비</small><b style="color:#2fa36b;font-size:60px">75만</b></div><div class="op">+</div><div class="bx"><small>대학 등록금</small><b style="color:#ff5c8a;font-size:60px">135만</b></div></div>
<div class="total" style="top:610px"><small>세액공제 합계</small><b>210만 원</b><span>의료비는 사업소득금액 3% 초과분</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">병원비</b><br>(800만 − 300만)<br>× 15% = 75만</div>
{FT(5, True, '조특법 제122조의3①②, 소득세법 제59조의4')}</div>''',
# 6 주의
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">받은 뒤에도</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">소득 과소신고 경정<br><span style="color:#c0392b">공제액 전액 추징</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">추징되면<br><span style="color:#1b5fa8">3년간 공제 불가</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">표준세액공제와<br><span style="color:#1f8a57">중복 안 됨</span></div></div>
</div>
{FT(6, True, '조특법 제122조의3⑤⑥, 소득세법 제59조의4⑨')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '올해 영수증').replace('<span class="hl">기한</span> 확인!', '<span class="hl">꼭</span> 챙기세요!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
