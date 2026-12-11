import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 291
SLUG = 'wage-withholding-ratio-80-100-120'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '월급에서 떼는 세금, 80%·100%·120% 중 고를 수 있습니다 — 근로소득 간이세액표 원천징수 비율 선택, 1년 세금은 같고 연말정산 때 덜 내느냐 더 돌려받느냐의 차이, 신청한 달부터 그해 말까지 적용'
DESC = '직장인 월급에서 떼는 소득세는 근로소득 간이세액표 금액이 기본이지만, 근로자가 신청하면 그 금액의 80% 또는 120%로 원천징수할 수 있습니다. 1년 동안 낼 세금(결정세액)은 같고, 연말정산 때 추가 납부하느냐 환급받느냐만 달라집니다. 원천징수세액 조정신청서를 회사에 내면 그 뒤 지급하는 월급부터 그해 말까지 적용됩니다. 소득세법 제134조·제137조, 시행령 제194조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제134조·제137조, 시행령 제194조'
TAGS = ['원천징수비율', '간이세액표', '연말정산', '직장인세금', '13월의월급', '부산세무사']
ALTS = ['월급 원천징수 비율 선택 (표지)', '월급 원천징수 비율 선택 (상담 질문)', '월급 원천징수 비율 선택 (세 가지 비율)', '월급 원천징수 비율 선택 (O·X 퀴즈)', '월급 원천징수 비율 선택 (계산)', '월급 원천징수 비율 선택 (신청 방법)', '월급 원천징수 비율 선택 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말정산 철이 다가오면 <b>"작년엔 토해냈는데, 올해는 미리 더 떼 두면 안 되나요?"</b>, 반대로 <b>"매달 너무 많이 떼어 가서 월급이 빠듯해요"</b>라는 질문을 자주 받습니다. 월급에서 떼는 세금은 근로자가 <b>80%·100%·120%</b> 중에서 고를 수 있습니다. 오늘은 이 제도를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>회사는 매달 <b>근로소득 간이세액표</b> 금액으로 소득세를 떼는데, 근로자가 신청하면 그 금액의 <b>80% 또는 120%</b>로 뗄 수 있습니다.</li><li>비율을 바꿔도 <b>1년 동안 낼 세금(결정세액)은 같습니다.</b> 연말정산 때 더 내느냐, 더 돌려받느냐만 달라집니다.</li><li><b>원천징수세액 조정신청서</b>를 회사에 내면 그 뒤 지급하는 월급부터 <b>그해 말까지</b> 바뀐 비율이 적용됩니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제134조·제137조, 소득세법 시행령 제194조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년 연말정산 때 50만 원 가까이 더 냈어요. 올해는 미리 조금씩 더 떼 둘 수 없을까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>회사원 김○○ 님(가칭)은 간이세액표상 매달 떼는 소득세가 <b>20만 원</b>이고, 연말정산으로 확정되는 1년 세금(결정세액)이 <b>240만 원</b>이라고 해 보겠습니다. 1년 내내 같은 비율을 적용했다고 가정하고 세 가지 비율을 비교하면 다음과 같습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며, 매달 세액(20만 원)은 실제 간이세액표 금액이 아니라 설명용 숫자입니다. 지방소득세(소득세의 10%)는 제외했습니다.</p>

<h2>1. 비율별 비교</h2>
<div class="tbl"><table>
<tr><th>원천징수 비율</th><th>매달 떼는 소득세</th><th>1년 동안 뗀 세금</th><th>연말정산 결과</th></tr>
<tr><td>80%</td><td>160,000원</td><td>1,920,000원</td><td>480,000원 <b>추가 납부</b></td></tr>
<tr><td>100%(기본)</td><td>200,000원</td><td>2,400,000원</td><td>0원</td></tr>
<tr><td>120%</td><td>240,000원</td><td>2,880,000원</td><td>480,000원 <b>환급</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 어느 비율이든 1년 세금은 240만 원으로 같습니다.</p>
<p>즉 120%는 <b>"미리 더 내 두고 2월에 돌려받는"</b> 방식, 80%는 <b>"매달 덜 내고 2월에 몰아서 정산하는"</b> 방식입니다. 세금 자체가 줄거나 늘지는 않습니다.</p>

<h2>2. 법령은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>매달 원천징수</td><td>회사는 매월 근로소득을 지급할 때 근로소득 간이세액표에 따라 소득세를 원천징수</td><td>소득세법 제134조①</td></tr>
<tr><td>비율 선택</td><td>근로자가 간이세액표 해당란 세액의 <b>120% 또는 80%</b> 원천징수를 신청하면 그에 따라 원천징수 가능</td><td>시행령 제194조① 단서</td></tr>
<tr><td>신청 방법</td><td><b>소득세 원천징수세액 조정신청서</b>를 회사에 제출하거나, 근로소득자 소득·세액공제신고서에 비율을 적어 제출</td><td>시행령 제194조③</td></tr>
<tr><td>적용 시기</td><td>제출일 이후 지급하는 근로소득부터, 변경한 날부터 그 과세기간 종료일(12월 31일)까지</td><td>시행령 제194조③·④</td></tr>
<tr><td>연말정산</td><td>다음 해 2월분 월급 지급 때 1년 세금을 다시 계산해, 많이 뗐으면 환급·적게 뗐으면 추가 원천징수</td><td>소득세법 제137조①·②</td></tr>
<tr><td>추가 납부 나눠 내기</td><td>추가 납부세액이 <b>10만 원을 넘으면</b> 다음 해 2월분~4월분 월급에서 나누어 원천징수할 수 있음</td><td>소득세법 제137조④</td></tr>
</table></div>

<h2>3. 이런 분께 어울립니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>고려할 비율</th></tr>
<tr><td>매년 연말정산 때 추가 납부가 나와 부담스러운 분, 공제받을 항목이 적은 분</td><td><b>120%</b> — 미리 더 떼 두면 2월 추가 납부 부담이 줄어듭니다</td></tr>
<tr><td>지금 당장 매달 쓸 돈이 빠듯한 분, 매년 환급이 크게 나오는 분</td><td><b>80%</b> — 매달 손에 쥐는 돈이 늘지만 2월에 추가 납부가 생길 수 있습니다</td></tr>
<tr><td>잘 모르겠다면</td><td><b>100%</b>(기본) 유지</td></tr>
</table></div>
<p>참고로 간이세액표는 월급과 공제대상가족 수를 기준으로 한 <b>평균적인 금액</b>이라, 의료비·교육비·기부금·연금저축처럼 개인별로 차이가 큰 공제는 반영되어 있지 않습니다. 그래서 같은 월급이라도 사람마다 연말정산 결과가 다르게 나옵니다.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 비율을 바꿔도 <b>1년 세금은 같다</b>는 점을 알고 선택했다.</li>
<li>☐ 바꾼 비율은 <b>그해 12월 31일까지</b> 적용되므로, 다음 해에도 원하면 다시 확인했다.</li>
<li>☐ 80%를 골랐다면 2월 추가 납부에 대비했고, 10만 원을 넘으면 <b>2~4월 나눠 내기</b>를 회사에 요청할 수 있다는 점을 알았다.</li>
<li>☐ 연말정산 결과가 크게 바뀌는 해(결혼·출산·이직·큰 의료비)에는 비율도 다시 점검했다(<a href="/column/155-medical-expense-tax-credit.html">칼럼 155</a>, <a href="/column/152-pension-account-tax-credit.html">칼럼 152</a>).</li>
</ul>
<p>매달 떼는 세금 비율은 작은 선택이지만, 가계 현금 흐름에는 꽤 영향을 줍니다. 연말정산 전에 궁금한 점이 있으시면 편하게 문의해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>급여명세서(최근 몇 달)</td><td>매달 떼는 소득세 금액</td></tr>
<tr><td>작년 근로소득 원천징수영수증</td><td>결정세액·추가 납부/환급 규모</td></tr>
<tr><td>올해 의료비·교육비·연금저축 등 예상 내역</td><td>올해 연말정산 예상</td></tr>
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
<img class="ch" src="ch/wink-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">직장인 월급 세금</div><div class="t">80%·100%·120%<br>골라서 뗄 수 있어요</div><div class="series">종합소득세 절세 series 32편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 님</div><div class="say">연말정산 때마다<br><span class="mk">토해내요</span>.<br>미리 더 뗄 수 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">네, <span class="hl">120%</span>로<br>신청하시면 돼요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비율 보기 →</div>
{FT(2, False)}</div>''',
# 3 세 가지 비율
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">간이세액표 금액 기준</div><div class="h1" style="margin-top:8px">세 가지 비율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">80</div><div class="tx">매달 덜 떼기<br><span style="color:#1b5fa8">2월에 더 낼 수 있음</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">100</div><div class="tx">기본<br><span style="color:#1f8a57">신청 안 하면 이것</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">120</div><div class="tx">매달 더 떼기<br><span style="color:#c0392b">2월에 돌려받기</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제194조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">80%로 바꾸면<br>1년 세금이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">줄어든다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 1년 세금은 같고<br><b style="font-weight:900">연말정산 때 정산</b>될 뿐이에요.</div>
{FT(4, True, '소득세법 제137조①·②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">매달 20만 원 · 1년 세금 240만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">120%를 고르면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>매달</small><b style="color:#2fa36b">24만</b></div><div class="op">×12</div><div class="bx"><small>1년 뗀 세금</small><b style="color:#ff5c8a">288만</b></div></div>
<div class="total" style="top:610px"><small>2월 연말정산</small><b>48만 원 환급</b><span>80%면 48만 원 추가 납부</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">어느 비율이든</b><br>1년 세금은<br>240만 원으로 같아요</div>
{FT(5, True, '소득세법 시행령 제194조①, 제137조')}</div>''',
# 6 신청 방법
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">회사에 내면 끝</div><div class="h1" style="margin-top:8px">신청 방법</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">원천징수세액<br><span style="color:#1f8a57">조정신청서 제출</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">제출 뒤 월급부터<br><span style="color:#1b5fa8">그해 12월 31일까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">추가 납부 10만 원 초과<br><span style="color:#c0392b">2~4월 나눠 내기</span></div></div>
</div>
{FT(6, True, '소득세법 시행령 제194조③④, 소득세법 제137조④')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '연말정산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">비율</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
