import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 254
SLUG = 'jeonse-loan-repayment-deduction'
CAT = '종합소득세'
DATE = '2026-12-04'
TITLE = '전세대출 원금·이자를 갚고 계신 직장인이라면 — 상환액의 40%를 소득공제(청약저축 공제와 합쳐 연 400만 원), 무주택 세대주·국민주택규모, 입주·전입 전후 3개월 안 대출과 임대인 계좌 직접 입금'
DESC = '과세기간 종료일 현재 무주택 세대의 세대주(세대주가 공제받지 않으면 세대원)인 근로자가 국민주택규모 이하 주택(주거용 오피스텔 포함)을 빌리려고 받은 주택임차자금 대출의 원리금을 갚으면 상환액의 40%를 근로소득금액에서 공제합니다. 주택청약종합저축 공제와 합쳐 연 400만 원이 한도입니다. 금융기관 대출은 임대차계약서 입주일과 전입일 중 빠른 날부터 전후 3개월 안에 받아 임대인 계좌로 직접 입금되어야 하고, 개인에게 빌린 돈은 총급여 5천만 원 이하 등 요건이 있습니다. 소득세법 제52조, 같은 법 시행령 제112조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제52조제4항, 같은 법 시행령 제112조제1항·제2항·제4항'
TAGS = ['전세대출', '주택임차차입금', '소득공제', '연말정산', '무주택세대주', '부산세무사']
ALTS = ['전세대출 소득공제 (표지)', '전세대출 소득공제 (상담 질문)', '전세대출 소득공제 (요건)', '전세대출 소득공제 (O·X 퀴즈)', '전세대출 소득공제 (세금 계산)', '전세대출 소득공제 (대출 요건)', '전세대출 소득공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말정산 시즌이 다가오면 전세 사는 직장인분들이 <b>"전세대출 이자도 공제가 되나요?"</b> 하고 많이 물으십니다. 네, 됩니다. 정확히는 <b>이자뿐 아니라 원금까지 포함한 원리금 상환액의 40%</b>를 소득공제합니다. 다만 대출을 받은 시기와 돈이 들어간 계좌 같은 <b>요건</b>이 까다로워 놓치는 분이 많습니다. 오늘은 요건을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>무주택 세대의 세대주</b>(세대주가 공제받지 않으면 세대원)인 근로자가 <b>국민주택규모 이하</b> 주택(주거용 오피스텔 포함)을 빌리려고 받은 대출의 <b>원리금 상환액 40%</b>를 소득공제합니다.</li><li>주택청약종합저축 소득공제와 합쳐 <b>연 400만 원</b>이 한도입니다.</li><li>금융기관 대출은 <b>입주일·전입일 중 빠른 날 전후 3개월 이내</b>에 받고 <b>임대인 계좌로 직접 입금</b>되어야 합니다. 개인에게 빌린 돈은 총급여 5천만 원 이하 등 요건이 따로 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제52조제4항, 시행령 제112조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"전세대출을 받아 매달 원금이랑 이자를 같이 갚고 있는데, 연말정산 때 얼마나 공제되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>회사원 노○○ 님(가칭)은 무주택 세대주로, 부산의 전용 59㎡ 아파트에 전세로 살고 있습니다. 입주하면서 은행 전세대출을 받아 은행이 집주인 계좌로 바로 보증금을 보냈고, 올해 원금과 이자를 합쳐 <b>600만 원</b>을 갚으셨습니다. 주택청약종합저축에도 연 300만 원을 넣고 계십니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 누가 받을 수 있나요</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>사람</td><td>근로소득이 있는 거주자, 과세기간 종료일 현재 <b>무주택 세대의 세대주</b>(세대주가 주택자금·청약저축 공제를 받지 않으면 세대원도 가능)</td><td>소득세법 제52조제4항</td></tr>
<tr><td>세대 범위</td><td>본인·배우자(따로 살아도 같은 세대), 같은 주소에서 생계를 같이하는 직계존비속·형제자매 등</td><td>시행령 제112조제1항</td></tr>
<tr><td>주택</td><td><b>국민주택규모</b> 이하(주거용 오피스텔 포함, 다가구는 가구당 전용면적)</td><td>시행령 제112조제2항</td></tr>
<tr><td>공제액</td><td>원리금 상환액 × <b>40%</b>, 청약저축 공제와 합쳐 <b>연 400만 원</b> 한도</td><td>법 제52조제4항</td></tr>
</table></div>

<h2>2. 대출 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금융기관 대출</th><th>개인에게 빌린 돈</th></tr>
<tr><td>차입 시기</td><td>임대차계약서 입주일과 전입일 중 빠른 날부터 <b>전후 3개월</b> 이내(계약 연장·갱신 시 그날부터 전후 3개월)</td><td>같은 기준 <b>전후 1개월</b> 이내</td></tr>
<tr><td>입금 방법</td><td>대출기관에서 <b>임대인 계좌로 직접 입금</b></td><td>-</td></tr>
<tr><td>그 밖</td><td>대환대출은 최초 차입금 기준</td><td>대부업자가 아닌 거주자, 법정 이자율 이상, <b>총급여 5천만 원 이하</b>인 사람만</td></tr>
</table></div>
<p class="small">근거: 소득세법 시행령 제112조제4항</p>

<h2>3. 노○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>전세대출 원리금 상환액</td><td>6,000,000</td></tr>
<tr><td>주택임차차입금 공제(× 40%)</td><td>2,400,000</td></tr>
<tr><td>주택청약종합저축 공제(300만 원 × 40%)</td><td>1,200,000</td></tr>
<tr><td>합계(한도 400만 원 이내)</td><td><b>3,600,000</b></td></tr>
<tr><td>줄어드는 세금(15% 구간 가정)</td><td><b>540,000</b></td></tr>
</table></div>
<p>원리금 공제만으로도 15% 세율 구간이라면 36만 원, 청약저축 공제까지 합하면 <b>54만 원</b>(지방소득세 별도)의 세금이 줄어듭니다. 청약저축 공제 요건은 <a href="/column/208-housing-subscription-savings-deduction.html">칼럼 208</a>, 월세라면 <a href="/column/166-monthly-rent-tax-credit-2026.html">칼럼 166</a>을 참고해 주세요.</p>
<p class="small">※ python으로 계산·검산했습니다. 과세표준이 같은 세율 구간 안에서 줄어든다고 가정한 단순 예시입니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 12월 31일 현재 세대 전원이 <b>무주택</b>인지 확인했다.</li>
<li>☐ 내가 <b>세대주</b>인지(아니라면 세대주가 공제를 받지 않는지) 확인했다.</li>
<li>☐ 대출일이 입주·전입일 <b>전후 3개월</b> 안인지, 대출금이 <b>집주인 계좌로 직접</b> 들어갔는지 확인했다.</li>
<li>☐ 은행에서 <b>주택자금 상환증명서</b>를 받았다(간소화 자료에 없으면 직접 발급).</li>
</ul>
<p>요건 하나만 틀려도 공제가 안 되니 연말정산 전에 한 번 확인해 보세요. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대차계약서(확정일자)</td><td>입주일·면적</td></tr>
<tr><td>주민등록표 등본</td><td>전입일·세대주</td></tr>
<tr><td>대출 약정서·입금 내역</td><td>차입일·임대인 계좌 입금</td></tr>
<tr><td>주택자금 상환증명서</td><td>원리금 상환액</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">전세 사는 직장인이라면</div><div class="t">전세대출 원리금<br>40% 소득공제</div><div class="series">종합소득세 절세 series 21편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">직장인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">노○○ 님</div><div class="say">전세대출 갚은 돈도<br><span class="mk">공제</span>되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">원금+이자의<br><span class="hl">40%</span>가 공제돼요!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 세 가지면 공제</div><div class="h1" style="margin-top:8px">기본 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">무주택 세대주<br><span style="color:#1b5fa8">12월 31일 기준</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">국민주택규모<br><span style="color:#1f8a57">주거용 오피스텔 포함</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">청약저축과 합쳐<br><span style="color:#c0392b">연 400만 원 한도</span></div></div>
</div>
{FT(3, True, '소득세법 제52조④, 시행령 제112조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">대출금을 내 통장으로<br>받아 집주인께 보내도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 금융기관 대출은<br><b style="font-weight:900">임대인 계좌로 직접</b> 입금돼야 해요.</div>
{FT(4, True, '소득세법 시행령 제112조④1호나목')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">원리금 600만 · 청약 300만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>전세대출 40%</small><b style="color:#2fa36b">240만</b></div><div class="op">+</div><div class="bx"><small>청약저축 40%</small><b style="color:#2fa36b">120만</b></div></div>
<div class="total" style="top:610px"><small>소득공제 360만 원 × 15%</small><b>세금 54만 원↓</b><span>한도 연 400만 원 이내</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 15% 구간 가정<br>· 지방소득세 별도</div>
{FT(5, True, '소득세법 제52조④')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">대출 받을 때 확인!</div><div class="h1" style="margin-top:8px">대출 요건</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">입주·전입일 기준<br><span style="color:#1f8a57">전후 3개월 안 대출</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">대출금<br><span style="color:#1b5fa8">임대인 계좌로 직접</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">개인 차입<br><span style="color:#c0392b">총급여 5천만 이하만</span></div></div>
</div>
{FT(6, True, '소득세법 시행령 제112조④')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '연말정산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">주택자금</span> 공제 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
