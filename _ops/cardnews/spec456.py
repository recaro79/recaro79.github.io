import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 456
SLUG = 'private-school-staff-parental-leave-allowance-tax-free-limit-2026'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '사립학교 직원이 학교 규정으로 받는 육아휴직수당, 비과세 한도가 늘었습니다 — 2026년 지급분부터 월 150만 원에서 처음 3개월 250만 원·4~6개월 200만 원·7개월째부터 160만 원, 복직 후 한꺼번에 받아도 해당 월 기준'
DESC = '「사립학교법」 제70조의2에 따라 임명된 사무직원 등이 소속기관의 정관 또는 규칙에 따라 받는 육아휴직수당은 대통령령으로 정하는 금액 이하를 비과세합니다(소득세법 제12조3호마목). 2026.2.27. 개정된 소득세법 시행령 제10조의2로 그 금액이 육아휴직 시작일부터 3개월째까지 월 250만 원, 4~6개월째 월 200만 원, 7개월째 이후 월 160만 원으로 바뀌었고, 2026년 과세기간에 지급받는 육아휴직수당부터 적용합니다(부칙 제36129호 제2조). 복직 후 잔여분을 한꺼번에 받는 경우에도 귀속 월 기준으로 비과세를 적용합니다(국세청 서면-2025-원천-0297). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제12조3호마목, 시행령 제10조의2(2026.2.27. 개정), 부칙 제36129호 제2조, 국세청 서면-2025-원천-0297·서면-2024-법규소득-1498'
TAGS = ['종합소득세', '육아휴직수당', '비과세', '사립학교', '연말정산', '부산세무사']
ALTS = ['육아휴직수당 비과세 한도 (표지)', '육아휴직수당 (상담 질문)', '비과세 한도 구간 (목록)', '복직 후 일시 지급 O·X 퀴즈', '구간별 한도 (숫자 타일)', '한도 초과분 과세 예시', '육아휴직수당 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
고용보험 육아휴직급여와 공무원의 육아휴직수당은 세금이 없습니다(<a href="/column/396-unemployment-parental-leave-benefits-tax-free.html">칼럼 396</a>). 그런데 <b>사립학교 사무직원</b>처럼 학교 <b>정관이나 규칙</b>에 따라 육아휴직수당을 받는 분들은 <b>정해진 금액까지만</b> 비과세입니다. 이 한도가 2026년에 바뀌었습니다. 연말정산 전에 확인해 두시면 좋습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>사립학교 사무직원 등이 정관·규칙에 따라 받는 육아휴직수당은 <b>대통령령으로 정한 금액 이하</b>만 비과세입니다(소득세법 제12조3호마목).</li><li>2026.2.27. 시행령 개정으로 한도가 월 150만 원에서 <b>1~3개월째 월 250만 원, 4~6개월째 월 200만 원, 7개월째 이후 월 160만 원</b>으로 바뀌었고, <b>2026년에 지급받는 수당부터</b> 적용합니다(시행령 제10조의2, 부칙 제2조).</li><li>복직 후 남은 수당을 <b>한꺼번에</b> 받아도 <b>원래 해당하는 월(귀속 월)</b> 기준으로 한도를 적용합니다(서면-2025-원천-0297).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조3호마목, 시행령 제10조의2, 부칙 제36129호 제2조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"사립학교 행정실에서 일하는데, 학교 규정에 따라 육아휴직수당을 받고 일부는 복직 후에 한꺼번에 받기로 했습니다. 세금이 얼마나 나오나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제12조3호마목</td><td>고용보험 육아휴직급여, 공무원·사학연금 적용자 등이 관련 법령에 따라 받는 육아휴직수당은 비과세. 「사립학교법」 제70조의2에 따라 임명된 <b>사무직원</b> 및 「사립학교교직원 연금법」 제60조의4에 따라 교직원으로 보는 사람이 <b>소속기관의 정관 또는 규칙</b>에 따라 받는 육아휴직수당은 <b>대통령령으로 정하는 금액 이하</b>만 포함</td></tr>
<tr><td>시행령 제10조의2<br>(2026.2.27. 개정)</td><td>육아휴직 시작일부터 <b>3개월째까지 월 250만 원</b>, <b>4~6개월째 월 200만 원</b>, <b>7개월째 이후 월 160만 원</b></td></tr>
<tr><td>부칙(제36129호) 제2조</td><td>이 영 시행일(2026.2.27.)이 속하는 과세기간에 <b>지급받는 육아휴직수당부터</b> 적용 → 2026년 지급분부터</td></tr>
</table></div>
<p class="small">※ 개정 전에는 월 150만 원이었습니다. 2025년 이전에 지급받은 수당은 종전 한도가 적용됩니다.</p>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2024-법규소득-1498<br>(2024.6.13.)</td><td>사립학교 사무직원이 정관·규칙에 따른 한도 이하 육아휴직수당의 <b>일부를 복직 후 일정기간 근무한 뒤 합산</b>해 받는 경우에도 비과세</td></tr>
<tr><td>서면-2025-원천-0297<br>(2025.5.9.)</td><td>복직 후 잔여분을 일시에 받는 경우 <b>"귀속 월 기준"</b>으로 월 한도 이내 금액을 비과세(당시 한도 150만 원)</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>2026년 1월부터 12개월 육아휴직을 한 사무직원이 학교 규정에 따라 <b>매달 180만 원</b>을 받는 경우(일부는 복직 후 한꺼번에 지급)입니다.</p>
<div class="tbl"><table>
<tr><th>기간</th><th>월 수당</th><th>비과세 한도</th><th>과세되는 금액</th></tr>
<tr><td>1~3개월째</td><td>180만 원</td><td>250만 원</td><td>0원</td></tr>
<tr><td>4~6개월째</td><td>180만 원</td><td>200만 원</td><td>0원</td></tr>
<tr><td>7~12개월째</td><td>180만 원</td><td>160만 원</td><td>월 20만 원 × 6 = <b>120만 원</b></td></tr>
</table></div>
<p>복직 후 한꺼번에 받은 돈도 <b>원래 해당하는 달</b>로 나눠 위 표대로 판단합니다. 종전 한도(월 150만 원)였다면 매달 30만 원씩 12개월, 360만 원이 과세됐을 금액입니다.</p>
<p class="small">※ 가상 사례입니다. 과세되는 부분은 근로소득으로 연말정산에 포함됩니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>이 한도는 <b>정관·규칙에 따라</b> 수당을 받는 사립학교 사무직원 등에 관한 것입니다. 고용보험 육아휴직급여, 공무원이 법령에 따라 받는 육아휴직수당에는 이런 월 한도가 없습니다.</li>
<li>학교(원천징수의무자)가 2026년 지급분을 <b>종전 150만 원 기준</b>으로 처리했다면 연말정산 때 바로잡을 수 있는지 확인하세요.</li>
<li>육아휴직 <b>시작일</b>부터 몇 개월째인지로 구간을 나눕니다. 휴직을 나눠 쓰신 경우 구간 계산을 따로 확인하시는 것이 좋습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 학교 <b>정관·규칙</b>(육아휴직수당 규정)</li>
<li>☐ 육아휴직 <b>시작일·종료일</b>(인사발령)</li>
<li>☐ 월별 수당 <b>지급 내역</b>(복직 후 일시 지급분 포함)</li>
<li>☐ 근로소득 원천징수영수증</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>인사발령·휴직 기간</td><td>구간(1~3·4~6·7개월 이후)</td></tr>
<tr><td>수당 지급 내역</td><td>귀속 월별 금액</td></tr>
<tr><td>원천징수영수증</td><td>비과세 반영 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사립학교 직원 육아휴직수당</div><div class="t">비과세 한도<br>최대 월 250만</div><div class="series">종합소득세 절세 series 63편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 고객님</div><div class="say">학교 규정으로 받는<br>육아휴직수당, 복직 후 일시금.<br><span class="mk">세금 나오나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">해당 월 기준<br><span class="hl">한도까지 비과세</span>예요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀐 한도 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026년 지급분부터</div><div class="h1" style="margin-top:8px">월 비과세 한도</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1~3개월째<br><span style="color:#1f8a57">월 250만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">4~6개월째<br><span style="color:#1b5fa8">월 200만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">7개월째 이후<br><span style="color:#c0392b">월 160만 원</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제10조의2, 부칙 제36129호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">복직 후 한꺼번에 받은<br>육아휴직수당은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">전부 과세?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 원래 해당하는<br><b style="font-weight:900">귀속 월 기준</b>으로 비과세해요</div>
{FT(4, True, '국세청 서면-2025-원천-0297')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">월 한도 비교</div><div class="h1" style="margin-top:8px">얼마나 늘었나</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">종전(2025년까지)</div><div class="amt" style="font-size:54px">150만</div></div>
 <div class="tile t-green"><div class="who">1~3개월째</div><div class="amt" style="font-size:54px">250만</div></div>
 <div class="tile t-green"><div class="who">4~6개월째</div><div class="amt" style="font-size:54px">200만</div></div>
 <div class="tile t-green"><div class="who">7개월째 이후</div><div class="amt" style="font-size:54px">160만</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">정관·규칙에 따라 받는 사무직원 등</div>
{FT(5, True, '소득세법 제12조3호마목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">매달 180만 원 × 12개월 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">과세되는 금액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>7~12개월째 초과</small><b style="font-size:54px">20만</b></div><div class="op">×</div><div class="bx"><small>개월 수</small><b style="font-size:54px">6</b></div></div>
<div class="total" style="top:610px"><small>과세되는 수당</small><b>120만 원</b><span>종전 한도였다면 360만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">연말정산 때<br><b style="color:#e0463c">바뀐 한도 반영 확인</b></div>
{FT(6, True, '소득세법 시행령 제10조의2')}</div>""",
CTA('육아휴직수당을 받으셨다면,', '<span class="hl">비과세 한도</span>부터 확인하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
