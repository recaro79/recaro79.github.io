import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 269
SLUG = 'in-kind-contribution-gift'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '자녀가 땅을 가족 법인에 현물출자하고 신주를 싸게 받으면 — 현물출자 이익의 증여(납입일 기준), 싸게 받은 쪽은 금액 기준 없이 과세, 비싸게 받아 기존 주주가 이익이면 30%·3억 원 기준'
DESC = '부동산·주식 등을 법인에 현물출자하고 신주를 시가보다 낮은 가액으로 인수하면 현물출자자가 얻은 이익을, 시가보다 높은 가액으로 인수하면 현물출자자의 특수관계인인 기존 주주가 얻은 이익을 현물출자 납입일에 증여받은 것으로 봅니다. 이익 = (현물출자 후 1주당 가액 − 1주당 인수가액) × 배정받은 신주수. 고가 인수 쪽은 차액이 30% 이상이거나 이익이 3억 원 이상일 때만 과세합니다. 상속세 및 증여세법 제39조의3, 시행령 제29조·제29조의3 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제39조의3·시행령 제29조의3'
TAGS = ['현물출자', '현물출자증여', '가족법인', '신주인수', '증여세', '부산세무사']
ALTS = ['현물출자 이익 증여 (표지)', '현물출자 이익 증여 (상담 질문)', '현물출자 이익 증여 (두 가지 경우)', '현물출자 이익 증여 (O·X 퀴즈)', '현물출자 이익 증여 (계산)', '현물출자 이익 증여 (함께 볼 세금)', '현물출자 이익 증여 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족 법인에 개인 명의 땅이나 건물, 다른 회사 주식을 <b>현물출자</b>하고 그 대가로 신주를 받는 경우가 있습니다. 이때 신주 1주를 얼마로 받느냐에 따라 <b>출자한 사람이나 기존 주주에게 증여세</b>가 생길 수 있습니다. 오늘은 현물출자에 따른 이익의 증여를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>현물출자하고 신주를 <b>시가보다 싸게</b> 받으면 <b>현물출자자</b>가 얻은 이익에 증여세를 매깁니다(금액 기준 없음).</li><li>신주를 <b>시가보다 비싸게</b> 받으면 현물출자자의 <b>특수관계인인 기존 주주</b>가 얻은 이익에 과세하되, 차액이 30% 이상이거나 이익이 3억 원 이상일 때만 과세합니다.</li><li>증여일은 <b>현물출자 납입일</b>입니다. 현물출자는 세법상 <b>양도</b>이기도 해서 출자한 부동산은 양도세도 따로 검토해야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제39조의3, 시행령 제29조·제29조의3, 소득세법 제88조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아들 명의 땅을 가족 법인에 넣고 주식으로 받으려는데, 신주 가격은 액면가로 해도 될까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>한○○ 대표님(가칭)의 가족 법인은 발행주식 <b>10만 주</b>, 세법상 1주당 평가액은 <b>3만 원</b>입니다. 아드님이 시가 <b>3억 원</b>인 땅을 현물출자하면서 신주를 1주당 <b>1만 원</b>(액면가)으로 계산해 <b>3만 주</b>를 받으려고 합니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 두 가지 경우</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>신주를 싸게 인수(제1호)</th><th>신주를 비싸게 인수(제2호)</th></tr>
<tr><td>이익을 얻는 사람</td><td><b>현물출자자</b></td><td>현물출자자의 특수관계인인 <b>기존 주주</b></td></tr>
<tr><td>이익 계산</td><td>(현물출자 후 1주당 가액 − 1주당 인수가액) × 배정받은 신주수</td><td>(1주당 인수가액 − 현물출자 후 1주당 가액) × 현물출자자가 인수한 신주수 × 기존 특수관계 주주의 지분비율</td></tr>
<tr><td>과세 기준</td><td>금액 기준 없음</td><td>차액이 30% 이상이거나 이익 3억 원 이상</td></tr>
<tr><td>근거</td><td>법 제39조의3①1호, 영 제29조의3①1호</td><td>법 제39조의3①2호, 영 제29조의3①2호·②</td></tr>
</table></div>
<p>현물출자 후 1주당 가액은 [(출자 전 1주당 평가액 × 출자 전 주식수) + (1주당 인수가액 × 새로 늘어난 주식수)] ÷ 출자 후 총주식수로 계산합니다(시행령 제29조제2항제1호가목 준용). 출자 전후 1주당 가액이 모두 0 이하이면 이익이 없는 것으로 봅니다.</p>

<h2>2. 한○○ 대표님 사례 계산(제1호)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>현물출자 후 1주당 가액</td><td>(3만 원 × 10만 주 + 1만 원 × 3만 주) ÷ 13만 주</td><td>약 25,385원</td></tr>
<tr><td>1주당 이익</td><td>25,385원 − 인수가액 10,000원</td><td>약 15,385원</td></tr>
<tr><td><b>아드님 증여재산가액</b></td><td>× 배정받은 신주 3만 주</td><td><b>약 4억 6,154만 원</b></td></tr>
</table></div>
<p>땅의 시가(3억 원)에 맞춰 신주를 1주당 3만 원(시가)으로 계산해 <b>1만 주</b>만 받았다면 이 증여 이익은 생기지 않습니다. 신주 발행가액을 액면가로 정하는 것이 오히려 큰 증여세를 부를 수 있다는 점을 꼭 기억하셔야 합니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 증여세는 증여재산공제·세율을 적용해 따로 계산합니다.</p>

<h2>3. 함께 보셔야 할 세금</h2>
<ul class="check">
<li>☐ 법인에 대한 현물출자는 세법상 <b>양도</b>입니다(소득세법 제88조제1호). 출자한 땅·건물은 양도소득세 신고 대상입니다.</li>
<li>☐ 개인사업자가 사업용 자산을 현물출자해 법인으로 전환하면 <b>양도세 이월과세</b>를 받을 수 있는 경우가 있습니다(<a href="/column/16-incorporation-conversion.html">칼럼 16</a>).</li>
<li>☐ 부동산을 받은 법인은 <b>취득세</b>를 냅니다.</li>
<li>☐ 비슷한 구조의 실권주·감자·전환사채 증여(<a href="/column/150-capital-increase-forfeited-shares-gift.html">칼럼 150</a>·<a href="/column/262-unequal-capital-reduction-gift.html">262</a>·<a href="/column/265-convertible-bond-conversion-gift.html">265</a>)도 함께 확인했다.</li>
</ul>
<p>현물출자는 출자 재산의 시가와 법인 주식 평가가 함께 맞아야 세금 문제가 없습니다. 계획 단계에서 꼭 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>출자 재산 감정평가서·등기부</td><td>출자 재산 시가</td></tr>
<tr><td>법인 최근 3년 재무제표·주주명부</td><td>1주당 평가액·특수관계</td></tr>
<tr><td>현물출자 계약서(안)·이사회 의사록</td><td>신주 발행가액·납입일</td></tr>
<tr><td>출자 재산 취득 자료</td><td>양도세 검토</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족 법인 현물출자</div><div class="t">신주를 싸게 받으면<br>증여세</div><div class="series">증여세 절세 series 12편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">한○○ 대표님</div><div class="say">아들 땅을 넣고<br>신주는 <span class="mk">액면가</span>로<br>받아도 되죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">싸게 받으면<br><span class="hl">증여세</span>가 나와요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기준 보기 →</div>
{FT(2, False)}</div>''',
# 3 두 경우
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">신주 가격에 따라</div><div class="h1" style="margin-top:8px">누가 증여받나</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">싸게 받으면<br><span style="color:#c0392b">현물출자자 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">비싸게 받으면<br><span style="color:#1b5fa8">특수관계 기존 주주</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">증여일<br><span style="color:#1f8a57">현물출자 납입일</span></div></div>
</div>
{FT(3, True, '상증법 제39조의3①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">신주를 싸게 받아도<br>이익이 3억 원 미만이면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">괜찮다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 싸게 받은 현물출자자는<br><b style="font-weight:900">금액 기준 없이 과세</b>돼요.</div>
{FT(4, True, '시행령 제29조의3①1호·②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10만 주 · 평가 3만 원 · 땅 3억 → 1만 원에 3만 주</div><div class="h1" style="font-size:62px;margin-top:6px">출자자 이익</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>출자 후 1주</small><b style="color:#2fa36b">25,385</b></div><div class="op">−</div><div class="bx"><small>인수가액</small><b style="color:#ff5c8a">10,000</b></div></div>
<div class="total" style="top:610px"><small>× 신주 3만 주</small><b>약 4.6억 원</b><span>시가(3만 원)로 1만 주 받으면 0원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">포인트</b><br>· 액면가 발행이 오히려 위험<br>· 출자 재산 감정 필요</div>
{FT(5, True, '시행령 제29조②1호가목·제29조의3①1호')}</div>''',
# 6 함께 볼 세금
f'''<div class="c dk bg-lilac">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#5b3fa8;font-size:34px">증여세만이 아니에요</div><div class="h1" style="margin-top:8px">함께 볼 세금</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">현물출자도 양도<br><span style="color:#c0392b">양도소득세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">법인전환이면<br><span style="color:#1b5fa8">이월과세 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">법인은<br><span style="color:#1f8a57">취득세</span></div></div>
</div>
{FT(6, True, '소득세법 제88조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '현물출자 계획이라면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">신주 가격</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
