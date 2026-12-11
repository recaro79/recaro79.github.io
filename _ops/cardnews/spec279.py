import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 279
SLUG = 'government-subsidy-asset-deferral'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '정부 보조금으로 설비를 사셨다면 — 보조금은 법인 수익이지만 일시상각충당금으로 손금산입해 받은 해 법인세를 미룰 수 있습니다, 다음 해 1년 안에 살 계획이면 미리 손금산입도'
DESC = '법인이 보조금 관리에 관한 법률·지방재정법 등에 따라 받은 국고보조금으로 그 사업연도 말까지 사업용 유형·무형자산을 취득·개량하면, 보조금 상당액을 손금에 산입할 수 있습니다. 감가상각자산은 일시상각충당금으로 계상해 이후 감가상각비와 상계하고, 그 밖의 자산은 압축기장충당금으로 계상해 처분할 때 익금에 산입합니다. 다음 사업연도 개시일부터 1년 안에 취득할 계획이면 미리 손금산입할 수 있으나 기한 내 사용하지 않으면 익금에 산입합니다. 법인세법 제36조, 시행령 제64조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제36조·시행령 제64조'
TAGS = ['국고보조금', '일시상각충당금', '스마트공장', '법인세', '정부지원금', '부산세무사']
ALTS = ['국고보조금 손금산입 (표지)', '국고보조금 손금산입 (상담 질문)', '국고보조금 손금산입 (요건)', '국고보조금 손금산입 (O·X 퀴즈)', '국고보조금 손금산입 (계산)', '국고보조금 손금산입 (주의할 점)', '국고보조금 손금산입 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
스마트공장 구축, 설비 지원 사업 등으로 <b>정부·지자체 보조금</b>을 받아 기계를 들여오는 중소기업이 많습니다. 그런데 보조금은 회계상 수익이라 그대로 두면 <b>받은 해에 법인세가 크게 늘어납니다</b>. 세법은 보조금으로 산 설비라면 그 세금을 나눠 낼 수 있도록 <b>손금산입 제도</b>를 두고 있습니다. 오늘은 그 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>보조금 관리에 관한 법률·지방재정법 등에 따른 보조금으로 <b>그 사업연도 말까지</b> 사업용 유형·무형자산을 취득·개량하면, 보조금만큼 <b>손금에 산입</b>할 수 있습니다.</li><li>기계·건물 같은 감가상각자산은 <b>일시상각충당금</b>으로 계상하고, 이후 그 자산의 감가상각비와 상계해 몇 년에 걸쳐 익금에 들어갑니다. 땅 등은 압축기장충당금으로 처분할 때 익금에 넣습니다.</li><li>보조금을 받은 해에 못 샀다면 <b>다음 사업연도 개시일부터 1년 안</b> 취득 계획으로 미리 손금산입할 수 있지만, 기한 안에 쓰지 않으면 익금에 다시 들어갑니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제36조, 시행령 제64조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"스마트공장 보조금 1억 원을 받아 2억 원짜리 설비를 들였는데, 보조금 1억 원에 법인세를 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>제조업 법인을 운영하시는 강○○ 대표님(가칭)은 2026년에 보조금 <b>1억 원</b>을 받고 자부담 1억 원을 더해 <b>2억 원</b>짜리 설비를 취득했습니다. 설비는 5년 정액법으로 해마다 4,000만 원씩 감가상각한다고 가정합니다(첫해도 1년 치로 단순화).</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 손금산입 요건과 방법</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상 보조금</td><td>보조금 관리에 관한 법률, 지방재정법(지방자치단체 보조금 관리에 관한 법률), 전기사업법·산업기술혁신 촉진법 등 시행령에 열거된 법률에 따른 보조금</td><td>법 제36조①, 영 제64조②⑥</td></tr>
<tr><td>대상 자산</td><td>사업용 <b>유형자산·무형자산</b>과 석유류</td><td>영 제64조①</td></tr>
<tr><td>사용 시기</td><td>받은 사업연도 말까지 취득·개량(먼저 사고 나중에 받아도 가능)</td><td>법 제36조①</td></tr>
<tr><td>계상 방법</td><td>감가상각자산 → <b>일시상각충당금</b>(감가상각비와 상계), 그 밖 → 압축기장충당금(처분 시 익금)</td><td>영 제64조③④</td></tr>
<tr><td>제출 서류</td><td>법인세 신고 때 국고보조금등상당액 손금산입조정명세서(사용계획서)</td><td>법 제36조⑤, 영 제64조⑧</td></tr>
</table></div>
<p>인건비·운영비 지원금처럼 <b>자산 취득과 관계없는 보조금</b>은 이 제도 대상이 아니어서 받은 해 익금이 됩니다.</p>

<h2>2. 강○○ 대표님 사례 — 손금산입 여부 비교</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>손금산입 안 함</th><th>일시상각충당금 손금산입</th></tr>
<tr><td>2026년 보조금 익금</td><td>+100,000,000</td><td>+100,000,000</td></tr>
<tr><td>일시상각충당금 손금</td><td>-</td><td>△100,000,000</td></tr>
<tr><td>감가상각비</td><td>△40,000,000</td><td>△40,000,000</td></tr>
<tr><td>충당금 상계(익금)</td><td>-</td><td>+20,000,000</td></tr>
<tr><td><b>2026년 소득 영향</b></td><td><b>+60,000,000</b></td><td><b>△20,000,000</b></td></tr>
<tr><td>2027~2030년 해마다</td><td>△40,000,000</td><td>△20,000,000</td></tr>
<tr><td>5년 합계</td><td>△100,000,000</td><td>△100,000,000</td></tr>
</table></div>
<p>5년 합계는 같지만, 손금산입을 하면 <b>보조금을 받은 해의 소득이 8,000만 원 줄어</b> 법인세(10% 구간 가정 시 약 800만 원)를 뒤로 미룰 수 있습니다. 설비를 중간에 팔면 남은 충당금은 처분한 해에 한꺼번에 익금에 들어갑니다(영 제64조④1호).</p>
<p class="small">※ python으로 계산·검산했습니다. 법인세율은 2026년 사업연도 기준 과세표준 2억 원 이하 10%로 가정했습니다(<a href="/column/144-corporate-tax-rate-2026.html">칼럼 144</a>).</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 받은 지원금이 <b>자산 취득용 보조금</b>인지, 근거 법률이 대상인지 확인했다.</li>
<li>☐ 보조금으로 산 자산별로 <b>일시상각충당금</b>을 계상하고 명세서를 냈다.</li>
<li>☐ 아직 설비를 못 샀다면 <b>다음 사업연도 개시일부터 1년 안</b> 취득 계획을 세웠다(허가 지연 등은 연장 사유).</li>
<li>☐ 보조금으로 산 설비 부분은 <b>통합투자세액공제</b> 계산에서 어떻게 되는지 함께 검토했다(<a href="/column/194-integrated-investment-tax-credit-2026.html">칼럼 194</a>).</li>
</ul>
<p>보조금 회계처리와 세무조정은 해마다 이어집니다. 보조금을 받으셨다면 결산 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보조금 교부결정서·협약서</td><td>근거 법률·용도</td></tr>
<tr><td>설비 구입 계약서·세금계산서</td><td>취득가액·취득일</td></tr>
<tr><td>고정자산 대장·감가상각 내역</td><td>충당금 상계액</td></tr>
<tr><td>보조금 정산 서류</td><td>사용액·반환액</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">정부 보조금으로 설비 구입</div><div class="t">보조금 법인세,<br>나눠 낼 수 있어요</div><div class="series">법인세 절세 series 14편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">강○○ 대표님</div><div class="say">보조금 <span class="mk">1억 원</span>에<br>올해 법인세가<br>나오나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">일시상각충당금으로<br><span class="hl">미룰 수 있어요</span></div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 요건
f'''<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이렇게 쓰면 손금산입</div><div class="h1" style="margin-top:8px">세 가지 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">보조금법 등에 따른<br><span style="color:#c0392b">국고·지방 보조금</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">사업용 유형·무형자산<br><span style="color:#1b5fa8">취득·개량에 사용</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">받은 사업연도 말까지<br><span style="color:#1f8a57">(다음 해 1년 계획도)</span></div></div>
</div>
{FT(3, True, '법인세법 제36조①②, 시행령 제64조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">직원 인건비 지원금도<br>일시상각충당금으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">미룰 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 자산 취득에 쓴<br><b style="font-weight:900">보조금만 대상</b>이에요.</div>
{FT(4, True, '법인세법 제36조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보조금 1억 + 자부담 1억 → 설비 2억 (5년 상각)</div><div class="h1" style="font-size:62px;margin-top:6px">첫해 소득 영향</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>그대로 두면</small><b style="color:#ff5c8a">+6,000만</b></div><div class="op">→</div><div class="bx"><small>손금산입</small><b style="color:#2fa36b">△2,000만</b></div></div>
<div class="total" style="top:610px"><small>첫해 소득 8,000만 원 감소</small><b>약 800만 원 이연</b><span>법인세 10% 구간 가정 · 5년 합계는 같음</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">상계</b><br>· 해마다 2,000만 원<br>&nbsp;&nbsp;감가상각비와 상계</div>
{FT(5, True, '법인세법 시행령 제64조③④')}</div>''',
# 6 주의
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이것만은 꼭</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">설비를 팔면<br><span style="color:#c0392b">남은 충당금 익금</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1년 안에 못 사면<br><span style="color:#1b5fa8">미사용액 익금</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">신고 때<br><span style="color:#1f8a57">조정명세서 제출</span></div></div>
</div>
{FT(6, True, '법인세법 제36조③⑤, 시행령 제64조④⑧')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '보조금을 받으셨다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">손금산입</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
