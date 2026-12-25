import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 336
SLUG = 'family-business-inheritance-deduction-2027-reform'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '2027년 7월 1일 상속분부터 가업상속공제가 크게 바뀝니다 — 경영 20년 이상만 대상, 업종(별표) 또는 전문기술 심사 요건, 한도는 경영 연수 × 20억 원(50년 이상 1,000억 원), 사후관리는 5년에서 10년 이상으로'
DESC = '2026년 12월 22일 공포된 개정 상속세 및 증여세법(법률 제22150호) 제18조의2로 2027년 7월 1일 이후 상속이 개시되는 경우 가업상속공제는 피상속인이 20년 이상 경영한 중소·중견기업으로서 법률 별표의 업종 등을 주된 사업으로 하거나 백년소상공인·명문장수기업, 또는 특허·영업비밀 등 전문 기술을 가업상속공제심사위원회 심사로 인정받은 기업만 받을 수 있습니다. 공제한도는 경영 연수×20억 원(50년 이상 1,000억 원), 사후관리기간은 10년(경영 20~30년이면 더 김)입니다. 2027년 7월 1일 전 상속분은 종전 규정. 2026-12-25 공포 법령 기준.'
OGDESC = '상속세 및 증여세법 제18조의2(2027.7.1. 시행), 법률 제22150호 부칙 제1조·제2조'
TAGS = ['상속세', '가업상속공제', '가업승계', '사후관리', '2027세법개정', '부산세무사']
ALTS = ['가업상속공제 2027 개편 (표지)', '가업상속공제 2027 개편 (상담 질문)', '가업상속공제 2027 개편 (바뀌는 요건)', '가업상속공제 2027 개편 (O·X 퀴즈)', '가업상속공제 2027 개편 (한도 비교)', '가업상속공제 2027 개편 (챙길 것)', '가업상속공제 2027 개편 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사를 자녀에게 물려주실 때 상속세를 크게 줄여 주는 제도가 <b>가업상속공제</b>입니다(현행 제도는 <a href="/column/57-family-business-inheritance-deduction.html">칼럼 57</a>). <b>2026년 12월 22일 공포된 개정 상속세 및 증여세법</b>으로 <b>2027년 7월 1일 이후 상속이 개시되는 경우</b>부터 이 제도가 크게 바뀝니다. <b>경영 기간 요건이 10년에서 20년으로</b> 길어지고, <b>업종·기술 요건</b>이 새로 생기며, 공제한도와 사후관리기간도 달라집니다. 가업승계를 준비하시는 대표님이라면 꼭 확인하셔야 할 내용입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>대상</b>: 피상속인이 <b>20년 이상</b> 경영(지금 10년)한 중소·중견기업으로서 <b>별표 업종</b> 등을 주된 사업으로 하거나 <b>백년소상공인·명문장수기업</b>, 또는 <b>특허·영업비밀 등 전문 기술</b>을 심사위원회에서 인정받은 기업.</li><li><b>한도</b>: <b>경영 연수 × 20억 원</b>(50년 이상 <b>1,000억 원</b>). 지금은 10년 300억·20년 400억·30년 600억 원.</li><li><b>사후관리</b>: <b>5년 → 10년</b>(경영 20~30년이면 30년에서 경영 연수를 뺀 기간을 더함). 2027년 6월 30일까지 상속분은 종전 규정.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제18조의2(2027. 7. 1. 시행), 법률 제22150호(2026. 12. 22. 공포) 부칙 제1조제1호·제2조·제17조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지께서 15년째 운영하신 공장이 있습니다. 나중에 가업상속공제를 받을 수 있을까요?"</div>

<h2>1. 언제부터인가요</h2>
<ul class="check">
<li>☐ <b>2027년 7월 1일 이후 상속 개시</b>(사망)부터 새 규정을 적용합니다.</li>
<li>☐ <b>2027년 7월 1일 전 상속 개시</b>분은 지금 규정(경영 10년 이상, 300억~600억 원, 사후관리 5년)을 그대로 적용합니다(부칙 제2조②). 가업상속 납부유예도 같습니다(부칙 제17조).</li>
</ul>

<h2>2. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>지금(2027.6.30. 상속분까지)</th><th>2027.7.1. 상속분부터</th></tr>
<tr><td>경영 기간</td><td>10년 이상</td><td><b>20년 이상</b></td></tr>
<tr><td>기업 규모</td><td colspan="2">중소기업 또는 중견기업(직전 3년 평균 매출액 5천억 원 이상은 제외) — 같음</td></tr>
<tr><td>업종·기술</td><td>(시행령상 업종 요건)</td><td><b>법률 별표의 업종</b> 또는 전문 기술 등을 고려한 대통령령 업종을 주된 사업으로 하거나, <b>백년소상공인·명문장수기업</b>, 또는 <b>특허권·영업비밀·산업기술·무형유산·숙련기술</b> 등을 <b>가업상속공제심사위원회</b> 심사로 인정받은 기업</td></tr>
<tr><td>공제한도</td><td>10년 300억 / 20년 400억 / 30년 600억 원</td><td><b>경영 연수 × 20억 원</b>, 50년 이상 1,000억 원</td></tr>
<tr><td>사후관리기간</td><td>5년</td><td><b>10년</b>(경영 20~30년이면 + (30년 − 경영 연수))</td></tr>
<tr><td>고용 유지 기준</td><td>5년간 정규직 수·총급여 평균 90%</td><td>10년간 평균 90%</td></tr>
<tr><td>공시</td><td>없음</td><td>대통령령으로 정하는 규모 이상은 사후관리기간 동안 매년 국세청 홈페이지에 정규직 수 등 공시</td></tr>
</table></div>
<p class="small">※ 업종을 바꾼 기업은 심사위원회 심사를 거쳐 인정받아야 합니다. 2개 이상 업종을 하는 기업은 업종별 매출액 비율 등으로 공제액을 안분합니다. 별표 업종의 구체적인 목록은 법률 별표(국가법령정보센터)에서 확인하시고, 세부 요건은 개정 시행령이 나오면 보완하겠습니다.</p>

<h2>3. 공제한도·사후관리기간 비교 (경영 연수별)</h2>
<div class="tbl"><table>
<tr><th>피상속인 경영 연수</th><th>지금 한도</th><th>새 한도</th><th>새 사후관리기간</th></tr>
<tr><td>15년</td><td>300억 원</td><td><b>대상 아님</b></td><td>—</td></tr>
<tr><td>20년</td><td>400억 원</td><td>400억 원</td><td>20년</td></tr>
<tr><td>25년</td><td>400억 원</td><td>500억 원</td><td>15년</td></tr>
<tr><td>30년</td><td>600억 원</td><td>600억 원</td><td>10년</td></tr>
<tr><td>40년</td><td>600억 원</td><td>800억 원</td><td>10년</td></tr>
<tr><td>50년 이상</td><td>600억 원</td><td>1,000억 원</td><td>10년</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 공제액은 한도 안에서 가업상속 재산가액만큼입니다. 경영 연수의 1년 미만 기간은 버립니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 대표님의 <b>경영 기간</b>이 20년에 못 미치면 2027년 7월 이후에는 가업상속공제를 받을 수 없습니다. 생전 증여(가업승계 증여세 과세특례, <a href="/column/22-family-business-succession-gift.html">칼럼 22</a>) 등 다른 방법도 함께 검토하세요.</li>
<li>☐ 회사의 <b>주된 업종</b>이 별표 업종인지, 아니면 특허·영업비밀 등 <b>전문 기술</b>로 심사를 받아야 하는지 미리 확인하세요.</li>
<li>☐ 사후관리기간이 10년 이상으로 늘어나므로, 자산 처분·지분 감소·고용 유지 계획을 길게 세워야 합니다.</li>
<li>☐ 공제 신청은 상속세 신고기한(사망한 달의 말일부터 6개월)까지 합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록·법인 등기부등본</td><td>개업일·대표 재임 기간</td></tr>
<tr><td>최근 3년 재무제표·업종별 매출</td><td>규모·주된 업종</td></tr>
<tr><td>특허·인증 서류</td><td>전문 기술 요건</td></tr>
<tr><td>주주명부·근로자 명부</td><td>지분·고용 현황</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#b0d8ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027.7.1. 상속분부터</div><div class="t">가업상속공제<br>크게 바뀝니다</div><div class="series">세법 개정 series 8편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님 가족의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 님</div><div class="say">아버지 공장 15년,<br>가업상속공제<br><span class="mk">받을 수 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027.7.부터는<br><span class="hl">경영 20년</span> 필요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 요건 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">새 가업상속공제</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">경영 기간<br><span style="color:#1f8a57">10년 → 20년 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">업종·기술 요건<br><span style="color:#1b5fa8">별표 업종·기술 심사</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사후관리<br><span style="color:#c0392b">5년 → 10년 이상</span></div></div>
</div>
{FT(3, True, '상증법 제18조의2(2027.7.1.)')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년 5월에 상속이<br>개시되면 새 규정(20년)이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 7월 1일 전 상속은<br><b style="font-weight:900">종전 규정(10년 이상)</b>이에요.</div>
{FT(4, True, '상증법 부칙 제2조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">피상속인 경영 40년</div><div class="h1" style="font-size:62px;margin-top:6px">공제한도</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>지금</small><b style="color:#ff5c8a;font-size:58px">600억</b></div><div class="op">→</div><div class="bx"><small>2027.7.부터</small><b style="color:#2fa36b;font-size:58px">800억</b></div></div>
<div class="total" style="top:610px"><small>새 한도 계산</small><b>연수 × 20억</b><span>50년 이상은 1,000억 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">경영 <b style="color:#e0463c">15년</b>이면<br>새 규정상 대상 아님</div>
{FT(5, True, '상증법 제18조의2①2호')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">대표님이</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">경영 기간 확인<br><span style="color:#1f8a57">20년 이상인지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">주된 업종·기술<br><span style="color:#1b5fa8">별표·특허 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">생전 승계도 검토<br><span style="color:#c0392b">증여세 과세특례</span></div></div>
</div>
{FT(6, True, '상증법 제18조의2, 조특법 제30조의6')}</div>""",
CTA('가업승계 계획,', '<span class="hl">지금</span> 점검하세요!', '2026.12.25'),
]
