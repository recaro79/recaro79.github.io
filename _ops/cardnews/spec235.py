import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 235
SLUG = 'mid-year-resignation-may-tax-return'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '올해 중간에 퇴사하셨다면 — 퇴사 때 연말정산은 본인 공제만 들어가기 쉽습니다, 빠진 부양가족·의료비·카드 공제는 다음 해 5월 종합소득세 신고로 돌려받으세요'
DESC = '회사는 퇴직하는 달 급여를 줄 때 연말정산을 하지만, 소득공제신고서를 내지 않으면 본인 기본공제와 표준세액공제만 적용합니다. 그해 다시 취업하지 않았다면 다음 해 5월 종합소득세 확정신고로 부양가족·의료비·교육비·신용카드 등 공제를 추가해 환급받을 수 있고, 재취업했다면 새 회사에 전 직장 원천징수영수증을 내서 합산 정산해야 하며 그렇지 않으면 5월 신고 의무가 있습니다. 소득세법 제59조의4·제70조·제73조·제137조, 국세기본법 제45조의2 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제59조의4제9항·제70조·제73조·제137조, 국세기본법 제45조의2'
TAGS = ['중도퇴사', '연말정산', '5월종합소득세', '환급', '이직', '부산세무사']
ALTS = ['중도 퇴사자 세금 (표지)', '중도 퇴사자 세금 (상담 질문)', '중도 퇴사자 세금 (경우별 정리)', '중도 퇴사자 세금 (O·X 퀴즈)', '중도 퇴사자 세금 (절세 계산)', '중도 퇴사자 세금 (확인할 점)', '중도 퇴사자 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
올해 중간에 회사를 그만두신 분들께서 연말이 되면 <b>"저는 연말정산을 어떻게 하나요? 그냥 두면 되나요?"</b> 하고 많이 물으십니다. 퇴사하실 때 회사가 연말정산을 해 드리긴 하지만, 이때는 공제 서류 없이 <b>본인 공제만</b> 들어가는 경우가 많습니다. 그대로 두시면 받을 수 있는 환급을 놓치실 수 있습니다. 오늘은 중도 퇴사자의 세금 정리 방법을 쉽게 알려 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>회사는 <b>퇴직하는 달 급여</b>를 줄 때 연말정산을 합니다. 공제 신고서를 내지 않았다면 <b>본인 기본공제와 표준세액공제(13만 원)</b>만 적용됩니다.</li><li>그해 <b>재취업하지 않았다면</b> 다음 해 <b>5월 종합소득세 신고</b>로 부양가족·의료비·교육비·신용카드 등 빠진 공제를 넣어 환급받을 수 있습니다.</li><li>그해 <b>재취업했다면</b> 새 회사에 전 직장 <b>근로소득 원천징수영수증</b>을 내서 합산 연말정산을 받으세요. 합산하지 않으면 5월 신고 의무가 생깁니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제59조의4제9항·제70조·제73조·제137조, 국세기본법 제45조의2 / 2026-12-11 현행 법령 기준 · 2026-12-04 게시 후 자녀세액공제 나이 기준(2026.4.21. 개정) 반영해 수정)</div>
</div>

{{CARDNEWS}}
<div class="quote">"6월에 퇴사하고 아직 쉬고 있는데, 아내와 아이 공제는 어디서 받나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>강○○ 님(가칭)은 2026년 6월 말 회사를 그만두시고 올해는 쉬기로 하셨습니다. 퇴사할 때 회사에서 연말정산을 했지만 부양가족 서류는 내지 않으셨습니다. 소득이 없는 배우자와 초등학교 4학년(2016년생) 자녀 한 명이 있고, 상반기에 가족 병원비와 신용카드 사용액도 꽤 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 경우별로 이렇게 하시면 됩니다</h2>
<div class="tbl"><table>
<tr><th>경우</th><th>할 일</th><th>근거</th></tr>
<tr><td>퇴사할 때</td><td>회사가 퇴직하는 달 급여 지급 때 연말정산. 소득공제신고서를 안 내면 <b>본인 기본공제 + 표준세액공제</b>만 적용</td><td>소득세법 제137조제1항·제3항</td></tr>
<tr><td>그해 <b>재취업 안 함</b>(근로소득만 있음)</td><td>신고 의무는 없지만, 다음 해 <b>5월 1일~31일 종합소득세 확정신고</b>로 공제 추가 → 환급</td><td>제70조, 제73조제1항제1호</td></tr>
<tr><td>그해 <b>재취업함</b></td><td>새 회사에 전 직장 <b>원천징수영수증</b> 제출 → 두 회사 급여를 합쳐 연말정산</td><td>제73조제2항</td></tr>
<tr><td>재취업했는데 합산 정산을 안 함</td><td>두 곳 이상 근로소득 → <b>5월 확정신고 의무</b></td><td>제73조제2항</td></tr>
<tr><td>5월 신고도 놓침</td><td>법정신고기한부터 <b>5년 이내 경정청구</b>로 환급 가능</td><td>국세기본법 제45조의2</td></tr>
</table></div>
<p>사업소득·임대소득 등 다른 종합소득이 함께 있으면 원래대로 5월 확정신고를 하셔야 합니다. 경정청구 방법은 <a href="/column/109-income-tax-refund-claim.html">칼럼 109</a>에서 자세히 다뤘습니다. 퇴직금에 대한 세금은 근로소득과 따로 계산합니다(<a href="/column/232-retirement-income-tax-irp-pension.html">칼럼 232</a>).</p>

<h2>2. 5월 신고 때 추가로 넣을 수 있는 공제</h2>
<div class="tbl"><table>
<tr><th>공제</th><th>내용</th><th>관련 칼럼</th></tr>
<tr><td>부양가족 기본공제</td><td>1명당 150만 원(소득 요건 충족 배우자·자녀·부모님 등)</td><td><a href="/column/153-dual-income-dependent-deduction.html">칼럼 153</a></td></tr>
<tr><td>자녀세액공제</td><td>나이 기준(2026년 귀속 9세 이상·2017년생 제외) 자녀 1명 25만 원 등</td><td><a href="/column/226-child-birth-adoption-tax-credit.html">칼럼 226</a></td></tr>
<tr><td>의료비·교육비·보험료 세액공제</td><td>항목별 요건·한도에 따라</td><td><a href="/column/155-medical-expense-tax-credit.html">칼럼 155</a>, <a href="/column/200-education-expense-tax-credit-2026.html">200</a>, <a href="/column/216-insurance-premium-tax-credit.html">216</a></td></tr>
<tr><td>신용카드 등 소득공제</td><td>총급여 25% 초과 사용분</td><td><a href="/column/185-credit-card-deduction-2026-children.html">칼럼 185</a></td></tr>
</table></div>

<h2>3. 공제가 늘면 세금이 얼마나 줄까요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>배우자·자녀 기본공제 추가(150만 원 × 2명)</td><td>3,000,000</td></tr>
<tr><td>과세표준이 15% 구간이라면 줄어드는 세금(300만 원 × 15%)</td><td>450,000</td></tr>
<tr><td>자녀세액공제(2026년 9세 이상 자녀 1명)</td><td>250,000</td></tr>
<tr><td>합계(의료비·카드 공제 제외)</td><td><b>700,000</b></td></tr>
</table></div>
<p>이미 원천징수된 세금이 있다면 그 범위 안에서 돌려받으실 수 있습니다. 실제 환급액은 상반기 급여, 이미 낸 세금, 근로소득세액공제 한도 등에 따라 달라집니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 과세표준이 같은 세율 구간 안에서 줄어든다고 가정한 단순 예시이며, 지방소득세(10%)는 별도입니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 퇴사한 회사에서 <b>근로소득 원천징수영수증</b>을 받아 두었다(홈택스에서도 조회 가능).</li>
<li>☐ 올해 <b>재취업</b>했다면 새 회사에 전 직장 영수증을 냈다.</li>
<li>☐ 재취업하지 않았다면 다음 해 <b>5월 확정신고</b> 일정을 달력에 적어 두었다.</li>
<li>☐ 부양가족의 <b>소득 요건</b>과 다른 가족이 이미 공제받는지 확인했다.</li>
<li>☐ 병원비·교육비·카드 사용 내역을 간소화 자료로 확인했다.</li>
</ul>
<p>퇴사하신 해에는 챙길 서류가 많아 공제를 놓치기 쉽습니다. 5월 신고가 낯서시면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로소득 원천징수영수증(전 직장·현 직장)</td><td>총급여·이미 낸 세금</td></tr>
<tr><td>가족관계증명서, 부양가족 소득 자료</td><td>기본공제 대상</td></tr>
<tr><td>연말정산 간소화 자료(홈택스)</td><td>의료비·교육비·카드·보험료</td></tr>
<tr><td>퇴직소득 원천징수영수증</td><td>퇴직금 세금 확인</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">올해 중간에 퇴사하셨다면</div><div class="t">빠진 공제는<br>5월에 돌려받으세요</div><div class="series">종합소득세 절세 series 14편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">퇴사자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">강○○ 님</div><div class="say">6월에 퇴사했는데<br><span class="mk">가족 공제</span>는<br>어디서 받나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">다음 해<br><span class="hl">5월 신고</span>로 받아요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">경우별 정리 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">퇴사 후 이렇게 하세요</div><div class="h1" style="margin-top:8px">경우별 정리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">퇴사할 때<br><span style="color:#1b5fa8">회사가 본인 공제만</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">재취업 안 함<br><span style="color:#1f8a57">5월 신고로 환급</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">재취업함<br><span style="color:#c0392b">새 회사에서 합산</span></div></div>
</div>
{FT(3, True, '소득세법 제73조·제137조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">5월 신고를 놓치면<br>퇴사한 해 환급은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">영영 못 받는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 신고기한부터<br><b style="font-weight:900">5년 안에 경정청구</b>할 수 있어요.</div>
{FT(4, True, '국세기본법 제45조의2')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">배우자·자녀 공제 추가 (단순 예시)</div><div class="h1" style="font-size:62px;margin-top:6px">줄어드는 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>기본공제 300만×15%</small><b style="color:#2fa36b">45만</b></div><div class="op">+</div><div class="bx"><small>자녀세액공제</small><b style="color:#2fa36b">25만</b></div></div>
<div class="total" style="top:610px"><small>의료비·카드 공제 빼고도</small><b>약 70만 원</b><span>이미 낸 세금 범위에서 환급</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 15% 세율 구간 안에서 감소<br>· 지방소득세 별도</div>
{FT(5, True, '소득세법 제50조·제59조의2')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">챙겨 두세요!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">전 직장<br><span style="color:#1f8a57">원천징수영수증</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">부양가족<br><span style="color:#1b5fa8">소득 요건 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">다음 해<br><span style="color:#c0392b">5월 1일~31일</span></div></div>
</div>
{FT(6, True, '소득세법 제70조·제73조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '퇴사하셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">환급</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
