import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 273
SLUG = 'related-company-merger-gift'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '아버지 회사와 자녀 회사를 합병하신다면 — 합병 비율이 공정하지 않아 자녀가 이익을 보면 합병등기일에 증여세, 이익이 3억 원 이상이면 반드시 과세(상증법 제38조)'
DESC = '특수관계에 있는 법인끼리 합병(분할합병 포함)하면서 한쪽 주식이 과대평가되어 그 법인의 대주주등(지분 1% 이상 또는 액면 3억 원 이상)이 이익을 얻으면, 합병등기일을 증여일로 그 이익을 증여재산가액으로 봅니다. 주식으로 합병대가를 받은 경우 이익은 (합병 후 1주당 평가가액 − 과대평가 법인의 환산 1주당 평가가액) × 대주주등이 받은 주식수이며, 합병 후 주식 평가가액의 30%와 3억 원 중 적은 금액 이상이면 과세합니다. 상속세 및 증여세법 제38조, 시행령 제28조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제38조·시행령 제28조'
TAGS = ['합병증여', '가족법인합병', '합병비율', '대주주', '증여세', '부산세무사']
ALTS = ['합병 이익 증여 (표지)', '합병 이익 증여 (상담 질문)', '합병 이익 증여 (과세 요건)', '합병 이익 증여 (O·X 퀴즈)', '합병 이익 증여 (계산)', '합병 이익 증여 (점검 사항)', '합병 이익 증여 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버지가 운영하시는 회사와 자녀가 대주주인 회사를 하나로 합치는 <b>가족 법인 합병</b>을 검토하시는 경우가 늘고 있습니다. 이때 두 회사 주식 가치를 제대로 평가하지 않고 <b>1 대 1처럼 단순한 비율</b>로 합병하면, 가치가 낮은 회사 주주인 자녀가 이익을 얻어 <b>증여세</b>가 나올 수 있습니다. 오늘은 합병에 따른 이익의 증여를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>특수관계 법인끼리 합병</b>하면서 주식이 <b>과대평가된 법인의 대주주등</b>이 이익을 얻으면, <b>합병등기일</b>에 증여받은 것으로 봅니다.</li><li>이익 = (합병 후 1주당 평가가액 − 과대평가 법인의 환산 1주당 평가가액) × 대주주등이 합병으로 받은 주식수.</li><li>합병 후 주식 평가가액의 30%와 <b>3억 원 중 적은 금액</b> 이상이면 과세합니다. 즉 이익이 3억 원 이상이면 반드시 과세됩니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제38조, 시행령 제28조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 회사(가치 20억)와 아들 회사(가치 10억)를 합치면서 주식을 1 대 1로 바꾸면 안 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>존속법인 S(아드님 100%, 10만 주, 1주당 평가액 1만 원 → 10억 원)가 소멸법인 T(아버지 100%, 10만 주, 1주당 평가액 2만 원 → 20억 원)를 흡수합병하면서, T 주식 1주당 S 신주 1주(총 10만 주)를 교부하려고 합니다. 공정한 비율이라면 T 1주당 S 주식 2주를 주어야 합니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 과세 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>특수관계 법인 간 합병</td><td>합병등기일이 속하는 사업연도의 직전 사업연도 개시일부터 합병등기일까지 법인세법상 특수관계 법인 등. 상장법인이 자본시장법에 따라 하는 합병은 제외</td><td>법 제38조①, 영 제28조①</td></tr>
<tr><td>대주주등</td><td>본인과 특수관계인 지분 합계 1% 이상 또는 보유 주식 액면가액 3억 원 이상인 주주</td><td>영 제28조②</td></tr>
<tr><td>증여일</td><td><b>합병등기일</b></td><td>법 제38조①</td></tr>
<tr><td>기준금액</td><td>주식으로 받은 경우: 합병 후 주식 평가가액의 30%와 3억 원 중 적은 금액 / 현금 등으로 받은 경우: 3억 원</td><td>영 제28조④</td></tr>
</table></div>
<p>합병 후 1주당 평가가액은 비상장법인이면 [(과대평가 법인의 합병 직전 주식가액) + (과소평가 법인의 합병 직전 주식가액)] ÷ 합병 후 주식수로 계산하고, 합병 직전 주식가액은 상증법 제60조·제63조로 평가합니다(영 제28조⑤⑥).</p>

<h2>2. 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>합병 후 1주당 평가가액(가)</td><td>(10억 원 + 20억 원) ÷ 20만 주</td><td>15,000원</td></tr>
<tr><td>과대평가 법인(S) 환산 1주당 가액(나)</td><td>1만 원 × (S 합병 전 10만 주 ÷ S 주주가 받은 10만 주)</td><td>10,000원</td></tr>
<tr><td><b>아드님 증여 이익</b></td><td>(가 − 나) × 아드님 보유 주식 10만 주</td><td><b>5억 원</b></td></tr>
<tr><td>과세 여부</td><td colspan="2">이익이 3억 원 이상 → 기준금액과 관계없이 <b>과세</b></td></tr>
</table></div>
<p>아드님의 지분 가치가 합병 전 10억 원에서 합병 후 15억 원(30억 원의 50%)이 되어, 아버지 회사 주주로부터 <b>5억 원</b>을 넘겨받은 셈입니다. 공정 비율(T 1주당 S 2주, 총 20만 주 교부)로 합병하면 이 이익은 생기지 않습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 증여세는 증여재산공제·세율을 적용해 따로 계산합니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 두 법인의 <b>합병 직전 주식가액</b>을 상증법 평가 방법으로 각각 계산했다(<a href="/column/63-unlisted-stock-valuation.html">칼럼 63</a>).</li>
<li>☐ 합병 비율이 평가액 비율과 맞는지 확인했다.</li>
<li>☐ 법인세법상 <b>불공정합병 부당행위계산</b>(법인 쪽 과세)도 함께 검토했다(<a href="/column/74-corporate-unfair-transaction.html">칼럼 74</a>).</li>
<li>☐ 합병등기일이 속하는 달 말일부터 <b>3개월 안</b> 증여세 신고 여부를 판단했다.</li>
</ul>
<p>합병은 가업승계 수단으로 쓰이지만, 합병 비율 하나로 수억 원의 세금이 달라집니다. 실행 전에 꼭 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>두 법인의 최근 3년 재무제표</td><td>1주당 평가액</td></tr>
<tr><td>두 법인 주주명부</td><td>대주주·특수관계</td></tr>
<tr><td>합병계약서(안)·합병비율 산정 자료</td><td>합병비율·교부 주식수</td></tr>
<tr><td>합병 일정(이사회·주총·등기)</td><td>증여일·신고기한</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">아버지 회사 + 자녀 회사 합병</div><div class="t">합병 비율이<br>증여세를 부릅니다</div><div class="series">증여세 절세 series 13편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">대표님</div><div class="say">두 회사 주식을<br><span class="mk">1 대 1</span>로<br>바꾸면 안 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">가치가 다르면<br><span class="hl">증여 이익</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 요건
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 때 과세돼요</div><div class="h1" style="margin-top:8px">합병 이익 증여</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">특수관계 법인끼리<br><span style="color:#c0392b">합병·분할합병</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">과대평가 법인의<br><span style="color:#1b5fa8">대주주등이 이익</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">증여일<br><span style="color:#1f8a57">합병등기일</span></div></div>
</div>
{FT(3, True, '상증법 제38조①, 시행령 제28조①②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">비상장 가족 법인끼리<br>합병하면 증여세와<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">관계없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 합병 비율이 불공정하면<br><b style="font-weight:900">대주주등에게 증여세</b>가 나와요.</div>
{FT(4, True, '상증법 제38조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">아들 회사 10억 + 아버지 회사 20억 · 1:1 합병</div><div class="h1" style="font-size:62px;margin-top:6px">아들 이익</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>합병 후 1주</small><b style="color:#2fa36b">15,000</b></div><div class="op">−</div><div class="bx"><small>합병 전 1주</small><b style="color:#ff5c8a">10,000</b></div></div>
<div class="total" style="top:610px"><small>× 아들 보유 10만 주</small><b>5억 원 증여</b><span>공정 비율(1:2)이면 0원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">기준</b><br>· 이익 3억 원 이상이면<br>&nbsp;&nbsp;반드시 과세</div>
{FT(5, True, '시행령 제28조③1호·④1호')}</div>''',
# 6 점검
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">합병 전에</div><div class="h1" style="margin-top:8px">이렇게 점검</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">두 회사 주식<br><span style="color:#c0392b">세법으로 각각 평가</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">합병 비율<br><span style="color:#1b5fa8">평가액 비율과 일치</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">법인 쪽<br><span style="color:#1f8a57">부당행위계산도 검토</span></div></div>
</div>
{FT(6, True, '시행령 제28조⑤⑥')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '가족 법인 합병 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">합병 비율</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
