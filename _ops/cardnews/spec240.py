import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 240
SLUG = 'daily-worker-withholding-tax'
CAT = '종합소득세·법인세'
DATE = '2026-12-04'
TITLE = '일용직 인건비, 세금은 어떻게 떼나요 — 하루 15만 원까지는 세금 없음, 넘는 금액의 6%에서 55%를 빼 실제로는 2.7%, 지급명세서는 다음 달 말일까지 매달 제출'
DESC = '일용근로자(같은 고용주에게 3개월 이상 계속 고용되지 않은 사람 등, 건설공사는 1년)의 근로소득은 하루 급여에서 15만 원을 빼고 6% 세율을 적용한 뒤 산출세액의 55%를 공제해 원천징수합니다. 원천징수세액이 1천 원 미만이면 징수하지 않고, 분리과세로 끝나 근로자는 종합소득세 신고를 하지 않습니다. 사업주는 지급일이 속하는 달의 다음 달 말일까지 일용근로소득 지급명세서를 제출해야 합니다. 소득세법 제14조·제47조·제59조·제86조·제129조·제164조, 같은 법 시행령 제20조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제47조제2항·제59조제3항·제86조·제129조·제164조, 시행령 제20조'
TAGS = ['일용근로자', '일용직원천징수', '지급명세서', '인건비', '원천세', '부산세무사']
ALTS = ['일용직 원천징수 (표지)', '일용직 원천징수 (상담 질문)', '일용직 원천징수 (계산 3단계)', '일용직 원천징수 (O·X 퀴즈)', '일용직 원천징수 (세금 계산)', '일용직 원천징수 (확인할 점)', '일용직 원천징수 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말 대청소, 행사, 공사 현장, 바쁜 시즌의 식당까지 — 며칠씩 일손을 구하는 사장님들이 많으십니다. 이때 <b>"일당에서 세금을 얼마나 떼야 하나요? 3.3% 떼면 되나요?"</b> 하는 질문을 자주 받습니다. 사장님 밑에서 지시를 받고 일한 일용직은 프리랜서(사업소득 3.3%)가 아니라 <b>일용근로소득</b>으로 처리하는 것이 원칙이고, 계산 방법도 다릅니다. 오늘은 일용직 원천징수를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>하루 급여에서 <b>15만 원</b>을 빼고 <b>6%</b>를 곱한 뒤, 그 세액의 <b>55%를 공제</b>합니다. 결국 15만 원 넘는 금액의 <b>2.7%</b>(지방소득세 포함 2.97%)입니다.</li><li>일당 <b>15만 원 이하</b>면 떼는 세금이 없고, 원천징수세액이 <b>1천 원 미만</b>이어도 징수하지 않습니다. 일용근로소득은 분리과세라 근로자는 5월 신고를 하지 않습니다.</li><li>사업주는 <b>지급일이 속하는 달의 다음 달 말일까지</b> 일용근로소득 지급명세서를 내야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제14조·제47조·제59조·제86조·제129조·제164조, 시행령 제20조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"연말 행사 준비로 하루 20만 원씩 열흘 일할 분을 구했는데, 세금은 얼마나 떼야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>행사 대행업을 하는 장○○ 사장님(가칭)은 12월 한 달 동안 단기 인력을 쓰기로 하셨습니다. 일당 <b>20만 원</b>으로 <b>10일</b> 일할 분이 계십니다. 같은 사장님 밑에서 3개월 넘게 계속 일하지는 않습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 일용근로자란</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>일용근로자 기준</th><th>근거</th></tr>
<tr><td>공통</td><td>일한 날·시간 또는 그날의 성과에 따라 급여를 계산해 받는 사람</td><td>시행령 제20조제1항</td></tr>
<tr><td>건설공사</td><td>같은 고용주에게 계속해 <b>1년 이상</b> 고용된 사람 등은 제외</td><td>같은 항 제1호</td></tr>
<tr><td>그 밖의 업무</td><td>같은 고용주에게 <b>3개월 이상</b> 계속 고용되어 있지 않은 사람</td><td>같은 항 제3호</td></tr>
</table></div>
<p>3개월 이상 계속 고용되면 일반 근로자(상용직)로 보아 매월 간이세액표로 원천징수하고 연말정산을 합니다.</p>

<h2>2. 원천징수 계산 3단계</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>계산</th><th>근거</th></tr>
<tr><td>① 근로소득공제</td><td>일 급여 − <b>15만 원</b></td><td>소득세법 제47조제2항, 시행령 제104조제3항</td></tr>
<tr><td>② 산출세액</td><td>① × <b>6%</b></td><td>법 제129조제1항제4호</td></tr>
<tr><td>③ 근로소득세액공제</td><td>② × <b>55%</b>를 공제 → 원천징수세액은 ②의 45%</td><td>법 제59조제3항</td></tr>
<tr><td>소액부징수</td><td>원천징수세액 <b>1천 원 미만</b>이면 징수하지 않음</td><td>법 제86조제1호</td></tr>
</table></div>

<h2>3. 장○○ 사장님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>1일(원)</th><th>10일(원)</th></tr>
<tr><td>일 급여</td><td>200,000</td><td>2,000,000</td></tr>
<tr><td>근로소득공제</td><td>△150,000</td><td>△1,500,000</td></tr>
<tr><td>과세 대상</td><td>50,000</td><td>500,000</td></tr>
<tr><td>산출세액(× 6%)</td><td>3,000</td><td>30,000</td></tr>
<tr><td>근로소득세액공제(× 55%)</td><td>△1,650</td><td>△16,500</td></tr>
<tr><td>원천징수 소득세</td><td><b>1,350</b></td><td><b>13,500</b></td></tr>
<tr><td>지방소득세(소득세의 10%)</td><td>135</td><td>1,350</td></tr>
</table></div>
<p>10일 동안 200만 원을 주시면서 소득세 13,500원과 지방소득세 1,350원을 떼어 다음 달 10일까지 원천세를 신고·납부하시면 됩니다(반기별 납부 승인 사업장은 반기 단위). 일당이 <b>15만 원 이하</b>였다면 뗄 세금이 없습니다. 원천징수한 일용근로소득은 분리과세되어 근로자는 따로 종합소득세 신고를 하지 않습니다(소득세법 제14조제3항제2호).</p>
<p class="small">※ python으로 계산·검산했습니다. 소액부징수(1천 원 미만)는 지급할 때마다 원천징수세액을 기준으로 판단합니다. 4대보험(고용·산재보험 등)은 별도로 확인하셔야 합니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 일한 분의 <b>신분증 사본·연락처·계좌</b>로 인적 사항과 지급 사실을 남겼다.</li>
<li>☐ 지시를 받고 일했다면 3.3% 사업소득이 아니라 <b>일용근로소득</b>으로 처리했다.</li>
<li>☐ 원천세를 <b>다음 달 10일</b>까지 신고·납부했다.</li>
<li>☐ <b>일용근로소득 지급명세서</b>를 지급일이 속하는 달의 다음 달 말일까지 냈다(소득세법 제164조제1항 단서).</li>
<li>☐ 같은 분을 3개월 이상 계속 쓰게 되면 상용직 전환을 검토했다.</li>
</ul>
<p>인건비는 신고를 제대로 해야 사장님 장부에 비용으로 인정받기 쉽습니다. 단기 인력을 쓰실 때 편하게 상담해 주세요. 3.3% 프리랜서 소득은 <a href="/column/124-freelancer-3-3-income-tax.html">칼럼 124</a>, 매달 내는 간이지급명세서는 <a href="/column/160-monthly-simplified-payment-statement-2027.html">칼럼 160</a>에서 다뤘습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>일용직 근무 기록(날짜·시간)</td><td>일용근로자 해당 여부</td></tr>
<tr><td>일당 지급 내역(계좌이체)</td><td>지급액·지급일</td></tr>
<tr><td>근로자 인적 사항</td><td>지급명세서 작성</td></tr>
<tr><td>원천세 신고 방식(매월·반기)</td><td>신고 기한</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">단기 일손 쓰시는 사장님</div><div class="t">일용직 세금,<br>이렇게 떼요</div><div class="series">종합소득세 절세 series 17편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">장○○ 사장님</div><div class="say">일당 20만 원,<br><span class="mk">3.3%</span> 떼면<br>되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">일용직은<br>하루 <span class="hl">1,350원</span>이에요!</div></div>
<img class="ch" src="ch/smile-calc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">계산법 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">일용직 원천징수</div><div class="h1" style="margin-top:8px">계산 3단계</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">하루 급여<br><span style="color:#1f8a57">− 15만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세율<br><span style="color:#1b5fa8">× 6%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">세액공제<br><span style="color:#c0392b">55% 빼고 45%만</span></div></div>
</div>
{FT(3, True, '소득세법 제47조②·제59조③·제129조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">일당 15만 원이면<br>떼야 할 소득세가<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">없다?</span></div>
<div class="ox o" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">O</b>! 하루 <b style="font-weight:900">15만 원</b>까지는<br>근로소득공제로 세금이 0원이에요.</div>
{FT(4, True, '소득세법 제47조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">일당 20만 원 × 10일 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">원천징수 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>하루 소득세</small><b style="color:#16213e">1,350원</b></div><div class="op">×</div><div class="bx"><small>근무일</small><b style="color:#2fa36b">10일</b></div></div>
<div class="total" style="top:610px"><small>10일 원천징수 소득세</small><b>13,500원</b><span>지방소득세 1,350원 별도</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 1천 원 미만은 징수 안 함<br>· 근로자는 5월 신고 없음</div>
{FT(5, True, '소득세법 제59조③·제86조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">일용직 쓰셨다면 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">다음 달 10일<br><span style="color:#1f8a57">원천세 신고·납부</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">다음 달 말일<br><span style="color:#1b5fa8">일용 지급명세서</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">3개월 넘게 고용<br><span style="color:#c0392b">상용직으로 전환</span></div></div>
</div>
{FT(6, True, '소득세법 제164조, 시행령 제20조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '단기 인력 쓰시기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">원천세</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
