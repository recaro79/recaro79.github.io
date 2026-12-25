import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']


NUM = 416
SLUG = 'wage-increase-tax-credit-sme-20-percent'
CAT = '법인세'
DATE = '2026-12-25'
TITLE = '올해 직원 월급을 많이 올려 주셨다면 — 근로소득 증대 세액공제, 중소기업은 평균 임금증가율 3.2%를 넘긴 인상분의 20%를 법인세·소득세에서 빼 드립니다(직원 수 유지 요건, 2028년까지)'
DESC = '조세특례제한법 제29조의4에 따라 중소기업·중견기업이 상시근로자 평균임금을 직전 3년 평균 증가율보다 더 올리고 상시근로자 수를 유지하면 초과 임금증가분의 20%(중견기업 10%)를 2028년 12월 31일이 속하는 과세연도까지 법인세 또는 사업소득 소득세에서 공제합니다. 중소기업은 대신 전체 중소기업 임금증가율 기준(1천분의 32, 시행규칙 제14조의2③)을 넘는 인상분의 20%를 선택할 수 있고, 정규직 전환 근로자 임금증가분의 20%도 공제됩니다. 임원·총급여 8천만 원 이상·최대주주 친족 등은 상시근로자에서 제외됩니다(시행령 제26조의4). 2026-12-25 현행 법령(2027.1.1. 시행본도 같은 내용) 기준.'
OGDESC = '조세특례제한법 제29조의4, 시행령 제26조의4, 시행규칙 제14조의2'
TAGS = ['근로소득증대세액공제', '임금인상', '중소기업', '법인세', '세액공제', '부산세무사']
ALTS = ['근로소득 증대 세액공제 (표지)', '근로소득 증대 세액공제 (상담 질문)', '근로소득 증대 세액공제 요건', '근로소득 증대 세액공제 (O·X 퀴즈)', '근로소득 증대 세액공제 (계산 예시)', '근로소득 증대 세액공제 (제외 근로자)', '근로소득 증대 세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
직원을 새로 뽑으면 받는 <b>통합고용세액공제</b>는 많이 알려져 있는데, <b>직원 수는 그대로지만 월급을 많이 올려 준 경우</b>에도 세금을 깎아 주는 제도가 있다는 것은 잘 모르시는 경우가 많습니다. 바로 <b>근로소득 증대 세액공제</b>입니다. 올해 임금 인상률이 높았던 중소기업 대표님·개인사업자 사장님이라면 결산 전에 꼭 확인해 보세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>중소·중견기업이 상시근로자 <b>평균임금 증가율</b>을 직전 3년 평균보다 높이고 <b>상시근로자 수를 유지</b>하면, 초과 임금증가분의 <b>20%</b>(중견기업 10%)를 법인세·사업소득 소득세에서 공제합니다(2028년 12월 31일이 속하는 과세연도까지).</li><li><b>중소기업</b>은 대신 전체 중소기업 임금증가율 기준 <b>3.2%</b>를 넘는 인상분의 20%를 고를 수 있습니다(직전 연도 증가율이 음수가 아닐 것).</li><li><b>임원, 근로소득 8천만 원 이상, 최대주주와 그 친족, 1년 미만 계약직, 단시간근로자</b>는 계산에서 빠집니다. 비정규직을 정규직으로 전환한 임금증가분의 20%도 공제됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제29조의4, 같은 법 시행령 제26조의4, 시행규칙 제14조의2 / 2026-12-25 현행 법령 기준 — 2026.12.22. 공포된 2027.1.1. 시행본도 같은 내용입니다)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 직원은 더 뽑지 않았지만, 10명 월급을 평균 10% 올려 줬습니다. 이런 것도 세금 혜택이 있나요?"</div>

<h2>1. 세 가지 공제 방법</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>요건</th><th>공제액</th></tr>
<tr><td>① 일반 (중소·중견)</td><td>평균임금 증가율 &gt; 직전 3년 평균임금 증가율의 평균<br>+ 상시근로자 수 유지(직전 연도 이상)</td><td>직전 3년 평균 초과 임금증가분 × <b>20%</b>(중견 10%)</td></tr>
<tr><td>② 중소기업 특례</td><td>평균임금 증가율 &gt; <b>3.2%</b>(1천분의 32)<br>+ 상시근로자 수 유지 + 직전 연도 평균임금 증가율이 음수가 아닐 것</td><td>3.2% 초과 임금증가분 × <b>20%</b> (①에 갈음해 선택)</td></tr>
<tr><td>③ 정규직 전환</td><td>그해 비정규직 → 정규직 전환 근로자가 있고 상시근로자 수 유지</td><td>전환 근로자 임금증가분 × <b>20%</b>(중견 10%)</td></tr>
</table></div>
<p class="small">※ ③을 받은 뒤 공제받은 과세연도 종료일부터 1년이 되는 날이 속하는 과세연도 종료일까지 전환 근로자와 근로관계가 끝나면 공제세액 일부를 다시 납부합니다(조특법 제29조의4④).</p>
<p>초과 임금증가분은 다음과 같이 계산합니다.</p>
<div class="tbl"><table>
<tr><th>① 일반</th><td>[올해 평균임금 − 작년 평균임금 × (1 + 직전 3년 평균임금 증가율의 평균)] × 작년 상시근로자 수</td></tr>
<tr><th>② 중소기업 특례</th><td>[올해 평균임금 − 작년 평균임금 × (1 + 3.2%)] × 작년 상시근로자 수</td></tr>
</table></div>
<p class="small">※ 평균임금 = 상시근로자 임금 합계 ÷ 상시근로자 수(매월 말 인원의 평균). 임금은 비과세소득을 뺀 근로소득(급여·상여 등)입니다(시행령 제26조의4③~⑤). 직전 연도 증가율이 음수이거나 아주 낮은 경우의 계산 방법, 5년 이내 퇴사·입사자 조정 방법은 따로 정해져 있습니다(같은 조 ⑧·⑩, 시행규칙 제14조의2②). 창업·휴업 등으로 직전 3년 평균을 계산할 수 없으면 ①·②는 적용되지 않습니다(같은 조 ⑫).</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>중소기업으로, 작년과 올해 상시근로자가 모두 <b>10명</b>, 평균임금이 작년 <b>4,000만 원</b> → 올해 <b>4,400만 원</b>(증가율 10%), 직전 3년 평균임금 증가율의 평균이 <b>4%</b>라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>① 일반(4% 기준)</th><th>② 중소기업 특례(3.2% 기준)</th></tr>
<tr><td>기준 평균임금</td><td>4,000만 × 1.04 = 4,160만 원</td><td>4,000만 × 1.032 = 4,128만 원</td></tr>
<tr><td>초과 임금증가분</td><td>(4,400만 − 4,160만) × 10명 = 2,400만 원</td><td>(4,400만 − 4,128만) × 10명 = 2,720만 원</td></tr>
<tr><td><b>세액공제(20%)</b></td><td><b>480만 원</b></td><td><b>544만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 이 경우 ②를 선택하시는 편이 64만 원 더 유리합니다. 실제 공제는 최저한세, 다른 세액공제와의 중복 적용 제한 등에 따라 달라질 수 있습니다.</p>

<h2>3. 상시근로자에서 빠지는 분</h2>
<ul>
<li>법인세법 시행령 제40조제1항에 따른 <b>임원</b></li>
<li>비과세를 뺀 근로소득이 <b>8천만 원 이상</b>인 근로자(1년 미만 근무자는 연으로 환산해 판단)</li>
<li>최대주주·최대출자자(개인사업자는 대표자)와 그 <b>친족</b>인 근로자</li>
<li>근로소득 원천징수 사실이 확인되지 않는 근로자</li>
<li>근로계약 기간 <b>1년 미만</b>인 근로자(갱신으로 총 1년 이상이면 포함), <b>단시간근로자</b></li>
</ul>
<p class="small">(조세특례제한법 시행령 제26조의4제2항·제9항)</p>

<h2>4. 결산 전 체크리스트</h2>
<ul class="check">
<li>☐ 최근 4년치 <b>상시근로자별 급여 자료</b>(원천징수부)를 준비하세요.</li>
<li>☐ 올해 상시근로자 수가 <b>작년보다 줄지 않았는지</b> 확인하세요.</li>
<li>☐ 중소기업이라면 ①과 ② 중 <b>큰 금액</b>을 비교하세요.</li>
<li>☐ 법인세·종합소득세 신고 때 <b>세액공제신청서</b>를 함께 내야 합니다(시행령 제26조의4⑰).</li>
<li>☐ 직원을 늘리셨다면 <a href="/column/112-integrated-employment-credit-2026.html">통합고용세액공제(칼럼 112)</a>, 법인 결산 전 점검은 <a href="/column/286-year-end-corporate-closing-checklist.html">칼럼 286</a>을 함께 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>최근 4년 근로소득 원천징수부·지급명세서</td><td>평균임금·증가율</td></tr>
<tr><td>직원 명부(입사·퇴사일, 계약 형태)</td><td>상시근로자 수·제외 대상</td></tr>
<tr><td>주주명부·임원 명단</td><td>임원·최대주주 친족 제외</td></tr>
<tr><td>정규직 전환 내역</td><td>정규직 전환 공제</td></tr>
</table></div>
""" + _CTA
BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">직원 월급, 많이 올려 주셨다면</div><div class="t">근로소득 증대<br>세액공제 20%</div><div class="series">법인세 절세 series 29편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 대표님</div><div class="say">직원은 그대로 10명인데<br>월급을 평균 10% 올렸어요.<br><span class="mk">세금 혜택이 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">인상분 일부를<br><span class="hl">세액공제</span> 받아요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">중소·중견기업이라면</div><div class="h1" style="margin-top:8px">세 가지 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">평균임금 증가율이<br><span style="color:#1b5fa8">직전 3년 평균보다 높게</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">상시근로자 수<br><span style="color:#c0392b">작년 이상 유지</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">초과분 × 20%<br><span style="color:#1f8a57">(중견 10%, 2028년까지)</span></div></div>
</div>
{FT(3, True, '조특법 제29조의4①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">대표님 자녀인<br>직원 월급도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">계산에 넣는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 최대주주·대표자의<br><b style="font-weight:900">친족 근로자는 빠져요</b>.</div>
{FT(4, True, '조특법 시행령 제26조의4②3호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10명, 평균임금 4,000만 → 4,400만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세액공제</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>① 3년 평균 4%</small><b style="font-size:54px">480만</b></div><div class="op">vs</div><div class="bx"><small>② 중소 3.2%</small><b style="color:#e0463c;font-size:54px">544만</b></div></div>
<div class="total" style="top:610px"><small>(4,400만 − 4,128만) × 10명 × 20%</small><b>544만 원</b><span>중소기업은 유리한 쪽 선택</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">직전 연도 증가율이<br><b style="color:#2fa36b">음수가 아니어야 ②</b></div>
{FT(5, True, '조특법 제29조의4⑤⑥ · 시행규칙 제14조의2③')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">상시근로자에서</div><div class="h1" style="margin-top:8px">빠지는 분</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">임원,<br><span style="color:#1b5fa8">근로소득 8천만 원 이상</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">최대주주·대표자와<br><span style="color:#1f8a57">그 친족</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">1년 미만 계약직,<br><span style="color:#c0392b">단시간근로자</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">신고 때 세액공제신청서 함께!</div>
{FT(6, True, '조특법 시행령 제26조의4②⑰')}</div>""",
CTA('올해 임금을 많이 올리셨다면,', '<span class="hl">근로소득 증대</span> 공제 확인!', '2026.12.25'),
]
