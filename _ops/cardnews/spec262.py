import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 262
SLUG = 'unequal-capital-reduction-gift'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '가족 법인이 아버지 주식만 싸게 사들여 없애면(불균등 유상감자) — 지분이 늘어난 자녀에게 증여세, 차액이 평가액의 30% 이상이면 금액과 관계없이 과세(2025.2.28. 기준 변경)'
DESC = '법인이 일부 주주의 주식만 시가보다 낮은 대가로 소각하면, 소각한 주주의 특수관계인인 대주주등(지분 1% 이상 또는 액면 3억 원 이상)이 얻은 이익을 감자 주주총회결의일에 증여받은 것으로 봅니다. 이익 = (1주당 평가액 − 1주당 지급액) × 총감자 주식수 × 감자 후 지분비율 × 특수관계인 감자 주식 비율. 3억 원 미만이면 제외하지만, 차액이 1주당 평가액의 30% 이상이면 기준금액은 0원입니다. 상속세 및 증여세법 제39조의2, 시행령 제28조·제29조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제39조의2·시행령 제29조의2'
TAGS = ['감자증여', '불균등감자', '유상감자', '가족법인', '증여세', '부산세무사']
ALTS = ['불균등 감자 증여세 (표지)', '불균등 감자 증여세 (상담 질문)', '불균등 감자 증여세 (과세 요건)', '불균등 감자 증여세 (O·X 퀴즈)', '불균등 감자 증여세 (계산)', '불균등 감자 증여세 (기준금액)', '불균등 감자 증여세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족 법인에서 대표님 지분을 정리하거나 가지급금을 상환할 목적으로 <b>회사가 대표님 주식 일부만 사들여 소각(유상감자)</b>하는 경우가 있습니다. 그런데 이때 지급하는 값이 세법상 주식 가치보다 낮으면, 남아 있는 자녀의 지분율이 올라가면서 <b>자녀에게 증여세</b>가 나올 수 있습니다. 오늘은 감자에 따른 이익의 증여를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>일부 주주 주식만 <b>시가보다 낮은 값으로 소각</b>하면, 그 주주의 특수관계인인 <b>대주주등</b>이 얻은 이익에 증여세를 매깁니다(증여일은 감자 주주총회결의일).</li><li>이익 = (1주당 평가액 − 1주당 지급액) × 총감자 주식수 × 대주주등의 감자 후 지분비율 × 특수관계인 감자 주식 비율.</li><li>이익이 <b>3억 원 미만</b>이면 제외하지만, <b>차액이 1주당 평가액의 30% 이상</b>이면 금액과 관계없이 과세합니다(2025.2.28. 개정).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제39조의2, 시행령 제28조제2항·제29조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 주식 일부를 회사가 사서 소각하려고 하는데, 아들 지분이 늘어나도 괜찮을까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>오○○ 대표님(가칭)의 가족 법인은 발행주식이 <b>10,000주</b>이고, 대표님이 6,000주(60%), 아드님이 4,000주(40%)를 가지고 있습니다. 세법으로 평가한 1주당 가치는 <b>50만 원</b>입니다. 회사가 대표님 주식 <b>2,000주</b>만 사서 소각하면, 감자 후 대표님 4,000주·아드님 4,000주로 <b>아드님 지분이 50%</b>가 됩니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 과세 요건</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>시가보다 낮은 값으로 소각</th><th>시가보다 높은 값으로 소각</th></tr>
<tr><td>이익을 얻는 사람</td><td>소각한 주주의 특수관계인인 <b>대주주등</b>(남은 주주)</td><td>대주주등의 특수관계인인 <b>소각한 주주</b></td></tr>
<tr><td>이익 계산</td><td>(평가액 − 지급액) × 총감자 주식수 × 감자 후 지분비율 × 특수관계인 감자 주식 비율</td><td>(지급액 − 평가액) × 해당 주주의 감자 주식수<br>(평가액이 액면가액에 못 미치는 경우만)</td></tr>
<tr><td>근거</td><td>법 제39조의2①1호, 영 제29조의2①1호</td><td>법 제39조의2①2호, 영 제29조의2①2호</td></tr>
</table></div>
<p><b>대주주등</b>은 본인과 특수관계인 지분을 합해 발행주식의 <b>1% 이상</b>이거나 보유 주식 <b>액면가액이 3억 원 이상</b>인 주주를 말합니다(시행령 제28조제2항). 1주당 평가액은 상증법 제60조·제63조(비상장주식은 순손익가치·순자산가치, <a href="/column/63-unlisted-stock-valuation.html">칼럼 63</a>)로 계산합니다.</p>

<h2>2. 오○○ 대표님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>1주당 30만 원에 소각</th><th>1주당 40만 원에 소각</th></tr>
<tr><td>1주당 차액(평가액 50만 원 기준)</td><td>200,000 (40%)</td><td>100,000 (20%)</td></tr>
<tr><td>× 총감자 주식수 2,000주 × 아드님 감자 후 지분 50%</td><td>200,000,000</td><td>100,000,000</td></tr>
<tr><td>기준금액</td><td>차액 30% 이상 → <b>0원</b></td><td>3억 원</td></tr>
<tr><td><b>아드님 증여재산가액</b></td><td><b>200,000,000</b></td><td><b>과세 제외</b>(3억 원 미만)</td></tr>
</table></div>
<p>같은 감자라도 소각 대가를 얼마로 정하느냐에 따라 결과가 크게 달라집니다. 2025년 2월 28일 시행령 개정 전에는 기준금액이 "감자 주식 평가액의 30%와 3억 원 중 적은 금액"이었으나, 지금은 <b>3억 원, 다만 1주당 차액이 평가액의 30% 이상이면 0원</b>으로 바뀌었습니다(시행령 제29조의2제2항).</p>
<p class="small">※ python으로 계산·검산했습니다. 이 사례는 감자한 주식이 모두 대표님(아드님의 특수관계인) 주식이라 특수관계인 감자 주식 비율이 100%입니다. 증여세는 증여재산공제·세율을 적용해 따로 계산합니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 감자 전에 <b>1주당 세법상 평가액</b>을 먼저 계산했다.</li>
<li>☐ 소각 대가와 평가액의 차이가 <b>30% 이상</b>인지, 남은 주주의 이익이 <b>3억 원 이상</b>인지 확인했다.</li>
<li>☐ 증여일은 <b>감자 주주총회결의일</b>이고, 신고기한은 그 달 말일부터 3개월입니다(<a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>).</li>
<li>☐ 주식을 소각한 주주 쪽에서는 받은 대가와 취득가액의 차이에 따른 <b>의제배당(소득세)</b> 문제도 함께 검토했다.</li>
</ul>
<p>유상감자는 가지급금 정리·지분 정리에 쓰이지만, 대가를 잘못 정하면 증여세와 소득세가 함께 문제 됩니다. 실행 전에 꼭 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부·주식변동상황명세서</td><td>감자 전후 지분비율</td></tr>
<tr><td>최근 3년 재무제표·법인세 신고서</td><td>1주당 평가액</td></tr>
<tr><td>감자 주주총회 의사록(안)</td><td>증여일·소각 대가</td></tr>
<tr><td>주식 취득 내역</td><td>의제배당 검토</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족 법인 유상감자</div><div class="t">아버지 주식만 소각,<br>자녀 증여세?</div><div class="series">증여세 절세 series 10편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">오○○ 대표님</div><div class="say">제 주식만 회사가<br>사서 없애면<br><span class="mk">아들 지분</span>이 늘죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">값이 낮으면<br><span class="hl">아드님 증여세</span>예요</div></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 때 과세돼요</div><div class="h1" style="margin-top:8px">감자 이익 증여</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">일부 주주 주식만<br><span style="color:#c0392b">시가보다 싸게 소각</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">남은 주주가<br><span style="color:#1b5fa8">특수관계 대주주등</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">증여일은<br><span style="color:#1f8a57">감자 주총결의일</span></div></div>
</div>
{FT(3, True, '상증법 제39조의2①, 시행령 제28조②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">자녀 이익이<br>3억 원 미만이면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 괜찮다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 1주당 차액이<br><b style="font-weight:900">평가액의 30% 이상</b>이면 과세돼요.</div>
{FT(4, True, '시행령 제29조의2②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">평가액 50만 원 주식 2,000주를 30만 원에 소각</div><div class="h1" style="font-size:62px;margin-top:6px">자녀 증여 이익</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1주당 차액</small><b style="color:#2fa36b">20만</b></div><div class="op">×</div><div class="bx"><small>2,000주 × 50%</small><b style="color:#ff5c8a">1,000</b></div></div>
<div class="total" style="top:610px"><small>차액 40% ≥ 30% → 기준금액 0원</small><b>2억 원 증여</b><span>40만 원에 소각하면 1억 원 → 과세 제외</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 10,000주, 아버지 60%·아들 40%<br>· 감자 후 아들 지분 50%</div>
{FT(5, True, '시행령 제29조의2①1호')}</div>''',
# 6 기준금액
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2025.2.28.부터</div><div class="h1" style="margin-top:8px">기준금액</div></div>
<div class="tiles" style="top:400px">
 <div class="tile wide t-red"><div class="who" style="font-size:36px">1주당 차액 30% 이상</div><div class="amt">0원</div></div>
 <div class="tile t-blue"><div class="who">그 밖의 경우</div><div class="amt">3억<small>원</small></div></div>
 <div class="tile t-green"><div class="who">미만이면</div><div class="amt">제외</div></div>
</div>
<div class="abs small" style="left:60px;right:60px;top:930px;font-size:30px;font-weight:600;color:#fff">· 개정 전: 평가액 30%와 3억 원 중 적은 금액<br>· 소각 주주 쪽은 의제배당도 함께 검토</div>
{FT(6, True, '시행령 제29조의2②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '유상감자 실행 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">소각 대가</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
