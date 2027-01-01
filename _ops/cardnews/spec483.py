import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 483
SERIES = '36'
SLUG = 'employment-credit-youth-age-over-34-deemed-period'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '통합고용세액공제, 입사 때 34세 이하였던 직원은 나이를 넘겨도 청년으로 봐 줍니다 — 2026년 이후 입사자는 4년, 2025년 입사자는 3년, 2024년 이전 입사자는 해당하지 않습니다'
DESC = '2026.2.27. 개정 조세특례제한법 시행령은 근로계약 체결 당시 34세(병역기간 최대 6년 차감) 이하인 사람은 근로기간 중 34세를 넘더라도 근로계약 체결일부터 4년간(중소·중견기업이 아니면 3년간) 청년등상시근로자로 보도록 했습니다(제26조의8④1호 후단). 2025년에 근로계약을 맺은 사람은 3년간(그 외 기업 2년간)만 적용되고(부칙 제36127호 제11조②), 2024년에 근로계약을 맺은 직원에게는 이 규정이 적용되지 않습니다(국세청 사전-2026-법규법인-0729, 2026.7.30.). 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 제29조의8, 시행령 제26조의8④1호, 시행령 부칙 제36127호 제11조, 국세청 사전-2026-법규법인-0729'
TAGS = ['법인세', '통합고용세액공제', '청년', '세액공제', '중소기업', '부산세무사']
ALTS = ['청년 간주 기간 (표지)', '청년 직원 나이 문의 (상담 질문)', '2024년 입사자도 4년 O·X 퀴즈', '입사 연도별 정리 (목록)', '핵심 숫자 (숫자 타일)', '판정 예시 (계산 예시)', '고용세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
통합고용세액공제는 <b>청년등상시근로자</b>가 늘면 일반 직원보다 1인당 공제액이 큽니다. 그런데 청년으로 뽑은 직원이 몇 년 지나 <b>34세를 넘기면</b> 어떻게 될까요? 2026년 2월 시행령이 바뀌어 일정 기간은 계속 청년으로 봐 주는데, <b>입사 연도</b>에 따라 적용 여부와 기간이 다릅니다. 2026 사업연도 법인세 신고(2027년 3월) 전에 꼭 확인하세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>근로계약 체결 당시 <b>34세 이하</b>(병역기간 최대 6년 빼고 계산)였다면, 34세를 넘어도 계약일부터 <b>4년간</b>(중소·중견기업이 아니면 3년간) 청년으로 봅니다(조특령 제26조의8④1호).</li><li><b>2025년에 계약</b>한 직원은 <b>3년간</b>(중소·중견 외 2년간)만 적용됩니다(시행령 부칙 제36127호 제11조②).</li><li><b>2024년에 계약</b>한 직원은 2026 과세연도를 최초 공제연도로 신청하더라도 이 규정이 <b>적용되지 않습니다</b>(국세청 사전-2026-법규법인-0729).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제29조의8, 시행령 제26조의8, 부칙 제36127호 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2024년 2월에 33세로 입사한 직원이 작년 말에 35세가 됐습니다. 2026년 고용세액공제를 처음 신청하는데, 이 직원도 청년으로 넣을 수 있나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>조특법 제29조의8①</td><td>상시근로자 수가 늘면 <b>청년등상시근로자</b> 증가 인원과 그 밖의 상시근로자 증가 인원에 대해 각각 정한 금액을 세액공제(청년등이 1인당 더 큼)</td></tr>
<tr><td>조특령 제26조의8④1호</td><td>15세 이상 34세 이하(병역 이행기간 최대 6년 차감) 정규직 등. <b>근로계약 체결 당시 34세 이하인 사람은 34세를 넘어도 체결일부터 4년간(중소·중견 외 3년간) 청년등상시근로자로 봄</b></td></tr>
<tr><td>시행령 부칙 제36127호 제11조①</td><td>위 개정규정은 <b>2025.1.1. 이후 개시하는 과세연도를 최초 공제연도</b>로 신청하는 경우부터 적용</td></tr>
<tr><td>같은 부칙 제11조②</td><td><b>2025.1.1.~12.31.</b>에 근로계약을 체결한 34세 이하 근로자는 체결일부터 <b>3년간</b>(중소·중견 외 2년간) 청년으로 봄</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2026-법규법인-0729<br>(2026.7.30.)</td><td>제조업 법인이 2026 과세연도를 최초 공제연도로 통합고용세액공제를 신청하는 경우, <b>2024.2.19.에 입사</b>(당시 34세 이하)해 2025년 12월 이후 34세를 넘은 직원에게는 개정 시행령 제26조의8④1호 후단을 <b>적용하지 않음</b> → 34세 초과 후에는 청년이 아님</td></tr>
</table></div>

<h2>3. 입사 연도별로 정리하면</h2>
<div class="tbl"><table>
<tr><th>근로계약 체결 시기(당시 34세 이하)</th><th>34세를 넘은 뒤 청년으로 보는 기간</th></tr>
<tr><td>2024년 이전</td><td><b>적용 안 됨</b>(판정 시점 나이로 판단)</td></tr>
<tr><td>2025년</td><td>계약일부터 <b>3년</b>(중소·중견 외 2년)</td></tr>
<tr><td>2026년 이후</td><td>계약일부터 <b>4년</b>(중소·중견 외 3년)</td></tr>
</table></div>
<p class="small">※ 예: 중소기업에 2026년 3월 33세로 입사한 직원은 2028년에 35세가 되어도 2030년 2월까지는 청년등상시근로자로 봅니다. 상시근로자 수는 매월 말 인원을 평균해 계산하므로 월별로 따집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>직원 명부에 <b>근로계약 체결일과 그날의 나이</b>(병역기간 포함)를 정리해 두세요.</li>
<li>2024년 이전 입사자는 34세를 넘는 달부터 청년이 아니므로 청년 수가 줄어 <b>공제액이 줄 수 있습니다</b>.</li>
<li>기간제·단시간·파견근로자 등은 청년에서 제외됩니다.</li>
<li>2026년부터 바뀐 계산 구조는 <a href="/column/112-integrated-employment-credit-2026.html">칼럼 112</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 직원별 근로계약서(체결일, 계약 형태)</li>
<li>☐ 주민등록번호로 본 생년월일, 병역 이행 기간 증명</li>
<li>☐ 최근 3년 월별 상시근로자 명부</li>
<li>☐ 4대보험 가입자 명부</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로계약서</td><td>체결일·정규직 여부</td></tr>
<tr><td>병적증명서</td><td>병역기간 차감</td></tr>
<tr><td>월별 인원 명세</td><td>청년·청년 외 증가 인원</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">고용세액공제 청년 직원</div><div class="t">34세 넘어도<br>청년으로 봐요</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 대표님</div><div class="say">2024년에 33세로 입사,<br>지금은 35세인 직원도<br><span class="mk">청년으로 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2024년 입사자는<br><span class="hl">적용 안 돼요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">2024년 입사 청년도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">4년간</span> 청년으로<br>봐 준다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2024년 계약자는<br><b style="font-weight:900">적용되지 않아요</b></div>
{FT(3, True, '사전-2026-법규법인-0729')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">입사 연도별 청년 간주</div><div class="h1" style="margin-top:8px">중소·중견 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">2024년 이전 입사<br><span style="color:#c0392b">적용 X</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">2025년 입사<br><span style="color:#b36b12">계약일부터 3년</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2026년 이후 입사<br><span style="color:#1f8a57">계약일부터 4년</span></div></div>
</div>
{FT(4, True, '조특령 제26조의8④1호, 부칙 제36127호 제11조')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">청년 판정</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">나이 기준</div><div class="amt" style="font-size:50px">34세 이하</div></div>
 <div class="tile t-green"><div class="who">병역 차감</div><div class="amt" style="font-size:50px">최대 6년</div></div>
 <div class="tile t-orange"><div class="who">중소·중견</div><div class="amt" style="font-size:50px">4년 간주</div></div>
 <div class="tile t-violet"><div class="who">그 외 기업</div><div class="amt" style="font-size:50px">3년 간주</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">근로계약 체결 당시 나이로 판단</div>
{FT(5, True, '조특령 제26조의8④1호')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">중소기업 예시</div><div class="h1" style="font-size:62px;margin-top:6px">언제까지 청년?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026.3. 입사</small><b style="font-size:50px">33세</b></div><div class="op">→</div><div class="bx"><small>청년 인정</small><b style="font-size:50px">2030.2.</b></div></div>
<div class="total" style="top:610px"><small>35세가 되어도</small><b>계약일부터 4년</b><span>2024년 입사자는 34세 넘는 달부터 제외</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">직원 명부에<br><b style="color:#e0463c">계약일·나이 기록!</b></div>
{FT(6, True, '조특법 제29조의8')}</div>""",
CTA('고용세액공제를 신청하신다면,', '<span class="hl">청년 직원 명부</span>부터 정리해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
