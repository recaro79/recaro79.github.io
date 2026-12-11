import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 294
SLUG = 'corporate-tax-calculation-steps'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '법인세는 이렇게 계산합니다, 한눈에 — 장부상 이익에 세무조정을 더하고 빼서 소득금액, 이월결손금 공제(중소기업 100%), 과세표준 × 세율 10·20·22·25%(2026년 개시 사업연도), 세액공제·최저한세, 중간예납 차감'
DESC = '법인세는 ① 결산서 당기순이익 ② 세무조정(익금·손금 산입·불산입) ③ 각 사업연도 소득금액 ④ 15년 내 이월결손금 공제(중소기업은 소득의 100%, 그 밖은 80% 한도) ⑤ 과세표준 × 세율(2026.1.1. 이후 개시 사업연도 2억 원 이하 10%, 200억 원 이하 20% 등) ⑥ 세액공제·감면(최저한세 중소기업 7%) ⑦ 중간예납 등 차감 순서로 계산합니다. 중소기업 사례로 단계별 계산했습니다. 법인세법 제13조·제55조, 조특법 제132조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제13조·제55조, 조세특례제한법 제132조'
TAGS = ['법인세계산', '세무조정', '이월결손금', '최저한세', '법인세율', '부산세무사']
ALTS = ['법인세 계산 한눈에 (표지)', '법인세 계산 한눈에 (상담 질문)', '법인세 계산 한눈에 (순서)', '법인세 계산 한눈에 (O·X 퀴즈)', '법인세 계산 한눈에 (계산)', '법인세 계산 한눈에 (세율표)', '법인세 계산 한눈에 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
12월 결산 법인 대표님들께서 결산을 앞두고 가장 많이 물으시는 것이 <b>"올해 이익이 3억 원쯤 되는데 법인세가 얼마나 나올까요?"</b>입니다. 법인세는 장부상 이익에 그대로 세율을 곱하는 것이 아니라, 세법 기준으로 다시 맞추는 과정을 거칩니다. 오늘은 그 순서를 한눈에 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인세는 <b>장부상 이익 → 세무조정 → 이월결손금 공제 → 과세표준 × 세율 → 세액공제·감면 → 미리 낸 세금 차감</b> 순서로 계산합니다.</li><li>2026년 1월 1일 이후 시작하는 사업연도부터 세율은 <b>2억 원 이하 10%, 200억 원 이하 20%, 3천억 원 이하 22%, 초과 25%</b>입니다.</li><li>세액공제·감면을 받아도 <b>최저한세</b>(중소기업은 과세표준의 7%)보다 적게 낼 수는 없습니다(일부 100% 감면 연도 제외).</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제13조·제55조, 조세특례제한법 제132조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 장부상 이익이 3억 원인데, 내년 3월에 법인세를 얼마나 준비해야 할까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>제조업을 하는 중소기업 ㈜○○(가칭, 12월 결산)의 2026년 사업연도 결산서상 <b>당기순이익이 3억 원</b>입니다. 세무조정으로 비용 인정이 안 되는 금액(기업업무추진비 한도 초과 등)이 <b>2천만 원</b> 있고, 예전 사업연도에서 넘어온 이월결손금이 <b>2천만 원</b> 있습니다. 통합고용세액공제 <b>500만 원</b>을 받을 수 있고, 8월에 중간예납으로 <b>1,500만 원</b>을 냈습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 세액공제 금액은 요건에 따라 달라집니다.</p>

<h2>1. 단계별 계산</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>① 결산서상 당기순이익</td><td>회계 기준 이익</td><td>300,000,000</td></tr>
<tr><td>② 세무조정</td><td>손금불산입 등(기업업무추진비 한도 초과 등)</td><td>+20,000,000</td></tr>
<tr><td>③ 각 사업연도 소득금액</td><td></td><td>320,000,000</td></tr>
<tr><td>④ 이월결손금</td><td>15년 이내 발생분, 중소기업은 소득의 100% 한도</td><td>△20,000,000</td></tr>
<tr><td>⑤ 과세표준</td><td></td><td>300,000,000</td></tr>
<tr><td>⑥ 산출세액</td><td>2천만 원 + 2억 원 초과분 1억 원 × 20%</td><td>40,000,000</td></tr>
<tr><td>⑦ 세액공제</td><td>통합고용세액공제(최저한세 대상)</td><td>△5,000,000</td></tr>
<tr><td>⑧ 최저한세 확인</td><td>과세표준 3억 원 × 7% = 2,100만 원 → 공제 후 세액(3,500만 원)이 더 크므로 그대로 공제</td><td>—</td></tr>
<tr><td>⑨ 총부담세액</td><td></td><td>35,000,000</td></tr>
<tr><td>⑩ 기납부세액</td><td>8월 중간예납</td><td>△15,000,000</td></tr>
<tr><td>⑪ <b>3월에 낼 법인세</b></td><td></td><td><b>20,000,000</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 법인지방소득세는 지방세법에 따라 별도로 신고·납부합니다. 납부할 세액이 1천만 원을 넘으면 분납할 수 있습니다(<a href="/column/266-corporate-tax-return-deadline-installment.html">칼럼 266</a>).</p>

<h2>2. 법인세율(2026년 1월 1일 이후 개시 사업연도)</h2>
<div class="tbl"><table>
<tr><th>과세표준</th><th>세율</th></tr>
<tr><td>2억 원 이하</td><td>10%</td></tr>
<tr><td>2억~200억 원</td><td>2천만 원 + 초과분 20%</td></tr>
<tr><td>200억~3천억 원</td><td>39억 8천만 원 + 초과분 22%</td></tr>
<tr><td>3천억 원 초과</td><td>655억 8천만 원 + 초과분 25%</td></tr>
</table></div>
<p>성실신고확인 대상인 소규모 부동산임대 법인 등(법인세법 제60조의2제1항제1호)은 200억 원 이하 구간이 20%로 시작합니다(<a href="/column/97-small-rental-corporation.html">칼럼 97</a>). 세율 개정 내용은 <a href="/column/144-corporate-tax-rate-2026.html">칼럼 144</a>에 정리했습니다.</p>

<h2>3. 단계별로 꼭 아실 점</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>핵심</th><th>근거</th></tr>
<tr><td>세무조정</td><td>회계상 비용이라도 세법 한도를 넘거나 업무와 관련 없으면 손금 불인정(기업업무추진비·업무용승용차·가지급금 인정이자 등)</td><td>법인세법</td></tr>
<tr><td>이월결손금</td><td>15년 이내 개시 사업연도 발생분, 신고·결정된 결손금만. 중소기업은 소득의 100%, 그 밖의 법인은 80% 한도</td><td>법인세법 제13조①</td></tr>
<tr><td>최저한세</td><td>감면 등을 적용한 뒤 세액이 과세표준 × 7%(중소기업)보다 적으면 그 부분 감면 배제. 일반 법인은 100억 원 이하 10%·1천억 원 이하 12%·초과 17%. 일부 100% 감면(창업중소기업 감면 등을 100% 받는 연도)은 최저한세 적용 제외</td><td>조특법 제132조①</td></tr>
</table></div>

<h2>4. 결산 전에 점검하세요</h2>
<ul class="check">
<li>☐ <b>12월 31일 전</b>에 할 수 있는 점검(가지급금·업무용승용차·기업업무추진비·임원 상여 규정)을 마쳤다(<a href="/column/286-year-end-corporate-closing-checklist.html">칼럼 286</a>).</li>
<li>☐ 남아 있는 <b>이월결손금</b>과 발생 연도를 확인했다(<a href="/column/43-corporate-loss-carryforward.html">칼럼 43</a>).</li>
<li>☐ 고용 증가·연구개발 등 <b>세액공제 요건</b>을 확인하고 최저한세에 걸리는지 미리 계산했다(<a href="/column/112-integrated-employment-credit-2026.html">칼럼 112</a>).</li>
<li>☐ 3월 납부 자금과 <b>분납</b> 계획을 세웠다.</li>
</ul>
<p>법인세는 결산을 마친 뒤에는 바꿀 수 있는 것이 많지 않습니다. 12월에 미리 예상 세액을 뽑아 보시길 권합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가결산 재무제표(손익계산서·재무상태표)</td><td>당기순이익·가지급금</td></tr>
<tr><td>전기 법인세 신고서(세무조정계산서)</td><td>이월결손금·유보 잔액</td></tr>
<tr><td>직원 수 변동·연구개발 자료</td><td>세액공제 요건</td></tr>
<tr><td>중간예납 납부 영수증</td><td>기납부세액</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">법인세 계산 한눈에</div><div class="t">이익 3억 원이면<br>법인세는?</div><div class="series">법인세 절세 series 16편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">㈜○○ 대표님</div><div class="say">장부상 이익 <span class="mk">3억 원</span>,<br>3월에 법인세<br>얼마 준비할까요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">중간예납 빼고<br><span class="hl">약 2,000만 원</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이 순서로 계산해요</div><div class="h1" style="margin-top:8px">법인세 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">장부상 이익 ± 세무조정<br><span style="color:#c0392b">각 사업연도 소득</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">− 이월결손금<br><span style="color:#1b5fa8">과세표준 × 세율</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">− 세액공제 − 중간예납<br><span style="color:#1f8a57">3월 납부세액</span></div></div>
</div>
{FT(3, True, '법인세법 제13조·제55조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">세액공제가 크면<br>법인세를 0원까지<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">줄일 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 고용 등 세액공제는<br><b style="font-weight:900">최저한세(중소기업 7%)</b>까지만 돼요.</div>
{FT(4, True, '조세특례제한법 제132조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">중소기업 · 이익 3억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">3월 법인세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세표준</small><b style="color:#2fa36b">3억</b></div><div class="op">→</div><div class="bx"><small>산출세액</small><b style="color:#ff5c8a">4,000만</b></div></div>
<div class="total" style="top:610px"><small>세액공제 500만·중간예납 1,500만 차감</small><b>2,000만 원</b><span>법인지방소득세 별도</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">세무조정</b><br>+2천만 원<br><b style="color:#e0463c">이월결손금</b> −2천만 원</div>
{FT(5, True, '법인세법 제13조·제55조, 조특법 제132조')}</div>''',
# 6 세율
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2026.1.1. 이후 개시 사업연도</div><div class="h1" style="margin-top:8px">법인세율</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2억 원 이하<br><span style="color:#1f8a57">10%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">200억 원 이하<br><span style="color:#1b5fa8">20%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">3천억 원 이하 22%<br><span style="color:#c0392b">초과 25%</span></div></div>
</div>
{FT(6, True, '법인세법 제55조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '결산 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">예상 세액</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
