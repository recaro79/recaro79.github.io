import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 261
SLUG = 'public-pension-income-tax'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '국민연금·공무원연금 받으시는 부모님, 세금은 얼마일까요 — 2002년 이후 납입분만 과세, 연금소득공제 최대 900만 원, 매년 1월 연금 지급 때 연말정산, 유족·장애연금은 비과세'
DESC = '국민연금·공무원연금 등 공적연금은 2002년 1월 1일 이후 납입한 기여금(국민연금은 환산소득) 비율만큼만 과세하고, 총연금액에서 연금소득공제(최대 900만 원)를 뺀 금액에 인적공제를 적용해 다음 해 1월분 연금을 지급할 때 연말정산합니다. 공적연금소득만 있으면 5월 확정신고를 하지 않아도 되고, 유족연금·장애연금은 비과세입니다. 과세 연금이 연 약 516만 원 이하이면 자녀의 부양가족 공제도 가능합니다. 소득세법 제12조·제20조의3·제47조의2·제73조·제143조의4, 시행령 제40조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제20조의3·제47조의2·제143조의4, 시행령 제40조'
TAGS = ['국민연금세금', '공적연금', '연금소득공제', '연금연말정산', '부양가족공제', '부산세무사']
ALTS = ['공적연금 세금 (표지)', '공적연금 세금 (상담 질문)', '공적연금 세금 (과세되는 부분)', '공적연금 세금 (O·X 퀴즈)', '공적연금 세금 (계산)', '공적연금 세금 (부양가족 공제)', '공적연금 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
국민연금이나 공무원연금을 받으시는 부모님들께서 <b>"연금에서 세금을 떼던데, 따로 신고해야 하나요?"</b>, 자녀분들은 <b>"연금 받으시는 부모님도 부양가족 공제가 되나요?"</b>라고 자주 물으십니다. 공적연금은 받은 금액 전부가 아니라 <b>2002년 이후 낸 몫만</b> 과세하고, 공제도 넉넉해서 실제 세금은 생각보다 적은 경우가 많습니다. 오늘은 계산 방법과 신고 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공적연금은 <b>2002년 1월 1일 이후 납입분(국민연금은 환산소득 비율)</b>에 해당하는 연금만 과세합니다. 유족연금·장애연금은 비과세입니다.</li><li>과세 연금에서 <b>연금소득공제(최대 900만 원)</b>를 빼고 인적공제를 적용해, <b>다음 해 1월분 연금을 줄 때 공단이 연말정산</b>합니다.</li><li>공적연금소득만 있으면 5월 확정신고는 하지 않아도 됩니다. 과세 연금이 연 <b>약 516만 원 이하</b>면 자녀가 부양가족으로 공제받을 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조·제20조의3·제47조의2·제73조·제143조의4, 시행령 제40조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 국민연금을 한 해 1,800만 원 받으시는데, 세금이 얼마나 나오나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>박○○ 님(가칭, 72세)은 2026년에 국민연금을 <b>1,800만 원</b> 받으셨습니다. 1990년대부터 가입하셔서, 공단이 계산한 2002년 이후 납입분 비율(환산소득 기준)은 <b>60%</b>라고 가정합니다. 함께 사시는 배우자(69세)는 소득이 없습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 실제 과세 비율은 연금공단이 가입 이력으로 계산합니다.</p>

<h2>1. 과세되는 연금은 어디까지인가요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>과세 대상</td><td>2002.1.1. 이후 납입한 기여금·사용자 부담금 또는 2002.1.1. 이후 근로를 기초로 받는 연금</td><td>소득세법 제20조의3②</td></tr>
<tr><td>국민연금 계산</td><td>연금액 × (2002년 이후 납입기간 환산소득 누계 ÷ 총 납입기간 환산소득 누계)</td><td>시행령 제40조①1호</td></tr>
<tr><td>공무원연금 등</td><td>연금액 × (2002년 이후 기여금 납입월수 ÷ 총 기여금 납입월수)</td><td>시행령 제40조①2호</td></tr>
<tr><td>비과세</td><td>유족연금, 장애(장해)연금, 상이연금 등</td><td>소득세법 제12조제4호</td></tr>
</table></div>
<p>2002년 이후 납입한 연금보험료 중 소득공제를 받지 않고 낸 금액이 확인되면 그만큼은 과세 연금에서 다시 뺍니다(시행령 제40조③).</p>

<h2>2. 연금소득공제</h2>
<div class="tbl"><table>
<tr><th>총연금액(과세분)</th><th>공제액</th></tr>
<tr><td>350만 원 이하</td><td>전액</td></tr>
<tr><td>350만 원 초과 700만 원 이하</td><td>350만 원 + 350만 원 초과분의 40%</td></tr>
<tr><td>700만 원 초과 1,400만 원 이하</td><td>490만 원 + 700만 원 초과분의 20%</td></tr>
<tr><td>1,400만 원 초과</td><td>630만 원 + 1,400만 원 초과분의 10% (최대 900만 원)</td></tr>
</table></div>

<h2>3. 박○○ 님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>배우자 공제 있음</th><th>본인만(참고)</th></tr>
<tr><td>수령 연금</td><td>18,000,000</td><td>18,000,000</td></tr>
<tr><td>과세 연금(60%)</td><td>10,800,000</td><td>10,800,000</td></tr>
<tr><td>연금소득공제</td><td>△5,660,000</td><td>△5,660,000</td></tr>
<tr><td>연금소득금액</td><td>5,140,000</td><td>5,140,000</td></tr>
<tr><td>인적공제(본인·배우자 각 150만 + 70세 이상 경로우대 100만)</td><td>△4,000,000</td><td>△2,500,000</td></tr>
<tr><td>과세표준 × 6%</td><td>68,400</td><td>158,400</td></tr>
<tr><td>표준세액공제</td><td>△70,000(한도)</td><td>△70,000</td></tr>
<tr><td><b>결정세액</b></td><td><b>0</b></td><td><b>88,400</b></td></tr>
</table></div>
<p>연금 1,800만 원을 받으셔도 소득세는 <b>0원~8만 원대</b>입니다(지방소득세 별도). 매달 연금에서 떼던 세금은 다음 해 <b>1월분 연금을 줄 때 연말정산</b>으로 정산되어 더 냈으면 돌려받고, 덜 냈으면 더 냅니다(소득세법 제143조의4). 배우자·경로우대 공제를 받으려면 공단에 <b>연금소득자 소득·세액 공제신고서</b>를 내야 하며, 내지 않으면 본인 기본공제와 표준세액공제만 적용됩니다(같은 조 제3항).</p>
<p class="small">※ python으로 계산·검산했습니다. 인적공제·표준세액공제는 소득세법 제50조·제51조·제59조의4제9항 기준입니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 공적연금소득만 있다면 1월 연말정산으로 끝나고 <b>5월 확정신고는 하지 않아도 됩니다</b>(제73조①3호).</li>
<li>☐ 임대소득·사업소득 등 <b>다른 종합소득이 있으면 5월에 합산 신고</b>합니다. 두 곳 이상에서 공적연금을 받는 경우도 확인이 필요합니다(제73조②).</li>
<li>☐ 연금 받으시는 부모님의 <b>과세 연금이 연 약 516만 원 이하</b>(연금소득금액 100만 원 이하)면 자녀가 부양가족 공제를 받을 수 있습니다(<a href="/column/153-dual-income-dependent-deduction.html">칼럼 153</a>).</li>
<li>☐ 연금저축·IRP 등 <b>사적연금</b>은 과세 방식이 다릅니다(<a href="/column/56-private-pension-tax.html">칼럼 56</a>).</li>
</ul>
<p>연금과 다른 소득이 함께 있거나 부양가족 공제를 누가 받을지 애매하시면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>연금 지급내역·원천징수영수증(공단 발급)</td><td>과세 연금·기납부세액</td></tr>
<tr><td>연금소득자 소득·세액 공제신고서</td><td>인적공제 반영 여부</td></tr>
<tr><td>다른 소득 자료(임대·사업·금융)</td><td>5월 합산 신고 여부</td></tr>
<tr><td>가족관계증명서</td><td>부양가족 공제</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">국민연금·공무원연금</div><div class="t">연금 세금,<br>생각보다 적어요</div><div class="series">종합소득세 절세 series 23편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">자녀분의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 님 자녀</div><div class="say">아버지 <span class="mk">국민연금</span><br>1,800만 원,<br>세금 많이 나오나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2002년 이후 몫만<br><span class="hl">과세해요</span></div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">계산 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">공적연금 과세 3단계</div><div class="h1" style="margin-top:8px">이렇게 계산해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">2002년 이후 납입분<br><span style="color:#c0392b">비율만큼만 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">연금소득공제<br><span style="color:#1b5fa8">최대 900만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">인적공제 후<br><span style="color:#1f8a57">1월 연말정산</span></div></div>
</div>
{FT(3, True, '소득세법 제20조의3②·제47조의2·제143조의4')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">국민연금만 받으셔도<br>5월에 종합소득세를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">꼭 신고해야 한다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 공적연금만 있으면<br><b style="font-weight:900">1월 연말정산으로 끝</b>이에요.</div>
{FT(4, True, '소득세법 제73조①3호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">연금 1,800만 · 과세 비율 60% (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세 연금</small><b style="color:#2fa36b">1,080만</b></div><div class="op">−</div><div class="bx"><small>연금소득공제</small><b style="color:#ff5c8a">566만</b></div></div>
<div class="total" style="top:610px"><small>배우자·경로우대 공제 후</small><b>소득세 0원</b><span>본인 공제만이면 8만 8,400원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 본인 72세, 배우자 소득 없음<br>· 지방소득세 별도</div>
{FT(5, True, '소득세법 제47조의2·제50조·제51조')}</div>''',
# 6 부양가족
f'''<div class="c dk bg-lilac">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#5b3fa8;font-size:34px">자녀분이 꼭 확인</div><div class="h1" style="margin-top:8px">부양가족 공제</div></div>
<div class="tiles" style="top:400px">
 <div class="tile wide t-green"><div class="who" style="font-size:36px">과세 연금 연 약 516만 원 이하</div><div class="amt">공제 가능</div></div>
 <div class="tile t-blue"><div class="who">기본공제</div><div class="amt">150만<small>원</small></div></div>
 <div class="tile t-red"><div class="who">70세 이상</div><div class="amt">+100만<small>원</small></div></div>
</div>
<div class="abs small" style="left:60px;right:60px;top:930px;font-size:30px;font-weight:600;color:#16213e">· 연금소득금액 100만 원 이하 기준<br>· 유족연금 등 비과세 연금은 계산에서 제외</div>
{FT(6, True, '소득세법 제50조①·제51조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '연금 받으신다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">공제신고서</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
