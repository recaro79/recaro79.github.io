import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 238
SLUG = 'tax-free-meal-car-allowance'
CAT = '종합소득세·법인세'
DATE = '2026-12-04'
TITLE = '직원 급여에서 세금이 안 붙는 돈 — 식대 월 20만 원(식사를 따로 안 주는 경우), 자가운전보조금 월 20만 원(본인 차·업무용·지급기준), 6세 이하 보육수당, 연구활동비 요건 정리'
DESC = '식사를 제공받지 않는 근로자가 받는 월 20만 원 이하의 식사대, 본인 소유·본인 명의 임차 차량을 직접 운전해 업무에 쓰고 회사 지급기준에 따라 받는 월 20만 원 이내의 자가운전보조금, 6세 이하 자녀 보육수당 1명당 월 20만 원, 중소·벤처기업 부설연구소 연구원의 연구활동비 월 20만 원 등은 근로소득 비과세입니다. 소득세법 제12조제3호, 같은 법 시행령 제12조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '소득세법 제12조제3호 자목·러목·머목, 같은 법 시행령 제12조제3호·제12호'
TAGS = ['비과세근로소득', '식대비과세', '자가운전보조금', '급여설계', '원천징수', '부산세무사']
ALTS = ['비과세 급여 (표지)', '비과세 급여 (상담 질문)', '비과세 급여 (항목 정리)', '비과세 급여 (O·X 퀴즈)', '비과세 급여 (절세 계산)', '비과세 급여 (확인할 점)', '비과세 급여 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연초 연봉 계약을 앞두고 사장님들께서 <b>"직원 월급을 같은 금액으로 주더라도 세금이 덜 붙게 짤 수는 없나요?"</b> 하고 자주 물으십니다. 근로소득 중에는 세법이 정한 요건을 갖추면 <b>소득세를 매기지 않는 급여(비과세)</b>가 있습니다. 다만 이름만 '식대', '차량유지비'라고 붙인다고 되는 것이 아니라 요건이 있습니다. 오늘은 가장 많이 쓰이는 비과세 급여를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>식대</b>: 회사가 식사를 따로 제공하지 않는 직원이 받는 <b>월 20만 원 이하</b>의 식사대는 비과세입니다. 식사를 제공받으면서 식대도 받으면 식대는 과세됩니다.</li><li><b>자가운전보조금</b>: 직원 <b>본인 소유(또는 본인 명의 임차) 차량</b>을 직접 운전해 업무에 쓰고, 실제 여비 대신 <b>회사 지급기준</b>에 따라 받는 <b>월 20만 원 이내</b>가 비과세입니다.</li><li>6세 이하 자녀 <b>보육수당</b>(1명당 월 20만 원), 중소·벤처기업 부설연구소 연구원의 <b>연구활동비</b>(월 20만 원) 등도 요건을 갖추면 비과세입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조제3호, 같은 법 시행령 제12조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"월급 300만 원 중에 식대 20만 원, 차량유지비 20만 원을 넣으면 정말 세금이 줄어드나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산에서 도소매업을 하는 박○○ 사장님(가칭)은 영업 직원에게 월 300만 원을 주고 있습니다. 회사에는 구내식당이 없고, 직원은 <b>본인 명의 차</b>로 거래처를 돌며 일합니다. 내년부터 급여 명세를 기본급 260만 원 + 식대 20만 원 + 자가운전보조금 20만 원으로 나누려고 하십니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 자주 쓰는 비과세 급여와 요건</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>비과세 한도·요건</th><th>근거</th></tr>
<tr><td>식사대</td><td><b>월 20만 원 이하</b>. 사내급식 등으로 식사를 제공받지 않는 근로자만 해당(식사 자체를 제공받는 것은 금액과 관계없이 비과세)</td><td>소득세법 제12조제3호러목</td></tr>
<tr><td>자가운전보조금</td><td>종업원 <b>소유 또는 본인 명의 임차</b> 차량을 <b>직접 운전</b>해 사용자 업무에 이용하고, 시내출장 등 실제 여비 대신 <b>사업체 규칙 등의 지급기준</b>에 따라 받는 금액 중 <b>월 20만 원 이내</b></td><td>시행령 제12조제3호</td></tr>
<tr><td>보육수당</td><td>과세기간 개시일 기준 <b>6세 이하 자녀</b> 1명당 <b>월 20만 원 이내</b></td><td>법 제12조제3호머목2)</td></tr>
<tr><td>출산지원금</td><td>출생일 이후 2년 이내 최대 두 차례, 금액 제한 없음(사용자의 친족 등 제외)</td><td>같은 목 1), <a href="/column/188-employee-childbirth-support-tax-free.html">칼럼 188</a></td></tr>
<tr><td>연구활동비</td><td>인정받은 <b>중소기업·벤처기업 부설연구소·연구개발전담부서</b>에서 연구활동에 직접 종사하는 사람의 연구보조비·연구활동비 중 <b>월 20만 원 이내</b></td><td>시행령 제12조제12호다목</td></tr>
<tr><td>사용자 부담 보험료</td><td>국민건강보험·고용보험·노인장기요양보험의 사용자 부담분</td><td>법 제12조제3호너목</td></tr>
</table></div>

<h2>2. 자주 묻는 함정</h2>
<ul class="check">
<li>✔ <b>배우자 명의 차</b>나 회사 차로 다니면서 받는 자가운전보조금은 비과세 요건(본인 소유·본인 명의 임차)에 맞지 않습니다.</li>
<li>✔ 자가운전보조금을 받으면서 <b>출장 실비(유류비 등)를 따로</b> 정산받으면, 실제 여비 대신 받는 금액이라는 요건과 맞지 않을 수 있습니다.</li>
<li>✔ 식대는 구내식당·식권 등으로 <b>식사를 제공받는 직원</b>에게 따로 현금으로 주면 그 식대는 과세입니다.</li>
<li>✔ 지급기준은 <b>사내 규정·급여규정</b>으로 미리 정해 두시는 것이 좋습니다.</li>
</ul>

<h2>3. 박○○ 사장님 직원 사례 — 얼마나 줄어들까요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>월 비과세 급여(식대 20만 + 자가운전보조금 20만)</td><td>400,000</td></tr>
<tr><td>1년 비과세 급여(× 12개월)</td><td>4,800,000</td></tr>
<tr><td>직원 소득세 감소(과세표준이 15% 구간이라면, × 15%)</td><td><b>720,000</b></td></tr>
<tr><td>지방소득세 감소(소득세의 10%)</td><td>72,000</td></tr>
</table></div>
<p>회사가 주는 총액(월 300만 원)은 같아도, 요건을 갖춘 비과세 급여만큼 직원의 과세 급여가 줄어 <b>연 79만 원 정도</b> 세금이 줄어듭니다. 회사 입장에서는 비과세 급여도 똑같이 인건비(필요경비·손금)로 처리됩니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 과세표준이 같은 세율 구간 안에서 줄어든다고 가정한 단순 예시이며, 실제 감소액은 근로소득공제·세액공제 등에 따라 달라집니다. 4대보험료 영향은 반영하지 않았습니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 회사가 식사를 제공하는지 확인하고, 제공하지 않는 직원에게만 식대를 비과세로 처리했다.</li>
<li>☐ 자가운전보조금을 받는 직원의 <b>차량 등록증(본인 명의)</b>과 업무 사용 사실을 확인했다.</li>
<li>☐ <b>급여규정·지급기준</b>을 문서로 마련했다.</li>
<li>☐ 원천징수와 지급명세서(간이지급명세서 포함)에 비과세 항목을 바르게 구분해 신고했다(<a href="/column/160-monthly-simplified-payment-statement-2027.html">칼럼 160</a>).</li>
</ul>
<p>비과세 급여는 요건만 맞추면 직원과 회사 모두에게 도움이 됩니다. 내년 급여 체계를 정하시기 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>급여대장·근로계약서</td><td>급여 구성</td></tr>
<tr><td>급여규정(식대·차량 지급기준)</td><td>비과세 요건</td></tr>
<tr><td>직원 차량 등록증</td><td>본인 소유 여부</td></tr>
<tr><td>연구소·전담부서 인정서(해당 시)</td><td>연구활동비</td></tr>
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
<img class="ch" src="ch/wow-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사장님, 내년 급여 짜기 전에</div><div class="t">세금 안 붙는<br>급여가 있어요</div><div class="series">종합소득세 절세 series 15편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 사장님</div><div class="say">식대·차량유지비로<br>나누면 <span class="mk">세금</span>이<br>줄어드나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건만 맞으면<br><span class="hl">월 20만 원씩</span> 비과세!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">항목 보기 →</div>
{FT(2, False)}</div>''',
# 3 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">대표 비과세 급여</div><div class="h1" style="margin-top:8px">월 20만 원씩</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">식대<br><span style="color:#1f8a57">식사 제공 안 받을 때</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">자가운전보조금<br><span style="color:#1b5fa8">본인 차 · 업무 · 지급기준</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">보육수당<br><span style="color:#c0392b">6세 이하 자녀 1명당</span></div></div>
</div>
{FT(3, True, '소득세법 제12조③, 시행령 제12조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">배우자 명의 차로<br>출근·영업해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">자가운전보조금 비과세?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">본인 소유 또는 본인 명의</b><br><b style="font-weight:900">임차 차량</b>이어야 해요.</div>
{FT(4, True, '소득세법 시행령 제12조제3호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">월급 300만 원 직원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>식대</small><b style="color:#2fa36b">20만</b></div><div class="op">+</div><div class="bx"><small>자가운전</small><b style="color:#2fa36b">20만</b></div></div>
<div class="total" style="top:610px"><small>1년 비과세 480만 원 × 15%</small><b>소득세 72만 원↓</b><span>지방소득세 7.2만 원도 함께 줄어요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 15% 세율 구간 안에서 감소<br>· 요건 모두 충족</div>
{FT(5, True, '소득세법 제12조제3호')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">급여 설계 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">식사 제공 여부<br><span style="color:#1f8a57">제공하면 식대 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">차량 명의<br><span style="color:#1b5fa8">직원 본인 명의</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">급여규정<br><span style="color:#c0392b">지급기준 문서화</span></div></div>
</div>
{FT(6, True, '소득세법 제12조, 시행령 제12조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '내년 급여 정하기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">비과세</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
