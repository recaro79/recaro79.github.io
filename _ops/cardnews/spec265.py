import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 265
SLUG = 'convertible-bond-conversion-gift'
CAT = '증여세'
DATE = '2026-12-11'
TITLE = '가족 법인 전환사채(CB)를 자녀가 인수해 주식으로 바꾸면 — 전환가액보다 주식 가치가 높으면 그 차익은 증여세, 이익 1억 원 이상이면 과세(상증법 제40조)'
DESC = '최대주주의 특수관계인인 자녀(주주가 아닌 경우 포함)가 법인으로부터 전환사채·신주인수권부사채 등을 인수한 뒤 주식으로 전환하면, 교부받은 주식가액이 전환가액을 넘는 이익(이자손실분 등 차감)을 증여재산가액으로 봅니다. 주식전환 이익은 1억 원 이상이면 과세하고, 인수 단계에서 시가보다 싸게 산 이익은 시가 30%와 1억 원 중 적은 금액 이상이면 과세합니다. 상속세 및 증여세법 제40조, 시행령 제30조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제40조·시행령 제30조'
TAGS = ['전환사채증여', 'CB증여', '신주인수권부사채', '가족법인', '증여세', '부산세무사']
ALTS = ['전환사채 주식전환 증여세 (표지)', '전환사채 주식전환 증여세 (상담 질문)', '전환사채 주식전환 증여세 (과세 단계)', '전환사채 주식전환 증여세 (O·X 퀴즈)', '전환사채 주식전환 증여세 (계산)', '전환사채 주식전환 증여세 (기준금액)', '전환사채 주식전환 증여세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족 법인에서 자금을 조달하면서 <b>전환사채(CB)나 신주인수권부사채(BW)를 자녀가 인수하게 하고, 나중에 낮은 전환가액으로 주식을 받는</b> 방법을 문의하시는 경우가 있습니다. 자녀 지분을 늘리는 방법처럼 보이지만, 세법은 이 과정에서 생긴 이익을 <b>증여</b>로 봅니다. 오늘은 전환사채 등의 주식전환에 따른 이익의 증여를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>최대주주의 <b>특수관계인</b>이 법인에서 전환사채 등을 받아 <b>주식으로 전환</b>할 때, 받은 주식 가치가 <b>전환가액보다 높으면</b> 그 차익이 증여재산가액입니다(증여일은 전환일).</li><li>이익 = (교부받은 주식 1주당 가액 − 전환가액) × 교부받은 주식수 − 이자손실분 − 인수 단계 과세 이익. <b>1억 원 이상</b>이면 과세합니다.</li><li>사채를 <b>시가보다 싸게 인수</b>한 단계에서도 시가의 30%와 1억 원 중 적은 금액 이상 이익이면 과세합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제40조, 시행령 제30조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"회사에 필요한 2억 원을 아들이 전환사채로 넣고, 나중에 주식으로 바꾸면 괜찮을까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>신○○ 대표님(가칭)의 비상장 가족 법인은 발행주식 <b>10만 주</b>, 세법상 1주당 평가액은 <b>2만 원</b>입니다. 대표님이 최대주주이고, 주주가 아닌 아드님이 회사가 발행한 전환사채 <b>2억 원</b>(전환가액 1주당 <b>1만 원</b>)을 인수한 뒤 <b>2만 주</b>로 전환하려고 합니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 인수 단계의 사채 가격은 시가와 같다고 가정합니다.</p>

<h2>1. 언제 과세되나요</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>과세되는 이익</th><th>기준금액</th><th>근거</th></tr>
<tr><td>① 사채 인수·취득</td><td>특수관계인에게서 싸게 사거나, 최대주주 측이 지분율보다 많이 또는 최대주주의 특수관계인(비주주)이 싸게 인수한 이익</td><td>시가 30%와 1억 원 중 적은 금액</td><td>법 제40조①1호, 영 제30조②1호</td></tr>
<tr><td>② 주식 전환·인수</td><td>교부받은 주식가액이 전환가액을 넘는 이익</td><td><b>1억 원</b></td><td>법 제40조①2호가~다목, 영 제30조②2호</td></tr>
<tr><td>③ 전환가액이 더 높은 경우</td><td>주식가액이 전환가액보다 낮아 그 주식을 받은 사람의 특수관계인(기존 주주)이 얻은 이익</td><td><b>0원</b>(금액과 관계없이)</td><td>법 제40조①2호라목, 영 제30조②3호</td></tr>
<tr><td>④ 사채 고가 양도</td><td>특수관계인에게 시가보다 비싸게 넘긴 이익</td><td>시가 30%와 1억 원 중 적은 금액</td><td>법 제40조①3호</td></tr>
</table></div>
<p>주권상장법인이 공모(유가증권 모집) 방식으로 발행한 경우는 인수 단계의 일부 규정(제1호나목 등)에서 제외됩니다. 여기서 "최대주주"는 최대주주등 중 주식을 가장 많이 가진 1명을 말합니다(시행령 제30조제3항).</p>

<h2>2. 신○○ 대표님 사례 계산(② 주식 전환)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>교부받은 주식 1주당 가액</td><td>(2만 원 × 10만 주 + 1만 원 × 2만 주) ÷ 12만 주</td><td>약 18,333원</td></tr>
<tr><td>1주당 차익</td><td>18,333원 − 전환가액 10,000원</td><td>약 8,333원</td></tr>
<tr><td>× 교부받은 주식수</td><td>2만 주</td><td><b>약 1억 6,667만 원</b></td></tr>
<tr><td>기준금액</td><td>1억 원 이상</td><td>과세</td></tr>
</table></div>
<p>여기서 <b>이자손실분</b>(사채 이자율이 낮아 손해 본 몫)과 인수 단계에서 이미 과세된 이익을 빼면 증여재산가액이 정해집니다(시행령 제30조제1항제2호). 비상장주식의 1주당 평가액은 순손익가치·순자산가치로 계산합니다(<a href="/column/63-unlisted-stock-valuation.html">칼럼 63</a>).</p>
<p class="small">※ python으로 계산·검산했습니다. 이자손실분 차감 전 금액입니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 전환사채 발행 전 <b>1주당 세법상 평가액</b>과 전환가액 차이를 계산했다.</li>
<li>☐ 인수자가 최대주주의 <b>특수관계인</b>인지, 지분율보다 <b>초과 인수</b>하는지 확인했다.</li>
<li>☐ 인수 단계와 전환 단계 <b>두 번</b> 증여 여부를 따로 검토했다.</li>
<li>☐ 증여일(전환일)이 속하는 달 말일부터 <b>3개월 안 신고</b>를 준비했다.</li>
<li>☐ 비슷한 구조인 유상증자 실권주 증여(<a href="/column/150-capital-increase-forfeited-shares-gift.html">칼럼 150</a>), 불균등 감자 증여(<a href="/column/262-unequal-capital-reduction-gift.html">칼럼 262</a>)도 함께 살펴보았다.</li>
</ul>
<p>전환사채는 자금 조달 수단이지만, 가족 간에는 세금 문제가 함께 따라옵니다. 발행 조건을 정하기 전에 꼭 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사채 발행 이사회 의사록·발행 조건</td><td>전환가액·이자율</td></tr>
<tr><td>주주명부·주식변동상황명세서</td><td>최대주주·특수관계</td></tr>
<tr><td>최근 3년 재무제표</td><td>1주당 평가액</td></tr>
<tr><td>사채 인수 자금 출처</td><td>자금출처 검토</td></tr>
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
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족 법인 전환사채(CB)</div><div class="t">자녀가 주식으로<br>바꾸면 증여세</div><div class="series">증여세 절세 series 11편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-lilac">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#5b3fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">신○○ 대표님</div><div class="say">아들이 <span class="mk">CB</span>로 2억 넣고<br>주식으로 바꾸면<br>괜찮을까요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">전환 차익은<br><span class="hl">증여세 대상</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#5b3fa8">단계 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">두 번 확인하세요</div><div class="h1" style="margin-top:8px">과세 단계</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">사채 인수할 때<br><span style="color:#c0392b">시가보다 싸게 사면</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">주식으로 전환할 때<br><span style="color:#1b5fa8">주식가액 &gt; 전환가액</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">사채를 넘길 때<br><span style="color:#1f8a57">시가보다 비싸면</span></div></div>
</div>
{FT(3, True, '상증법 제40조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">자녀가 주주가 아니면<br>CB를 인수해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">증여세가 없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 최대주주의 특수관계인이면<br><b style="font-weight:900">주주가 아니어도 과세</b>돼요.</div>
{FT(4, True, '상증법 제40조①1호다목·2호다목')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10만 주 · 평가액 2만 원 · 전환가 1만 원 2만 주</div><div class="h1" style="font-size:62px;margin-top:6px">전환 이익</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>전환 후 1주</small><b style="color:#2fa36b">18,333</b></div><div class="op">−</div><div class="bx"><small>전환가액</small><b style="color:#ff5c8a">10,000</b></div></div>
<div class="total" style="top:610px"><small>× 2만 주 (이자손실분 차감 전)</small><b>약 1.67억 원</b><span>1억 원 이상 → 과세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 아들은 주주 아님<br>· 인수가 = 사채 시가</div>
{FT(5, True, '시행령 제30조①2호·⑤1호')}</div>''',
# 6 기준금액
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이 금액 이상이면 과세</div><div class="h1" style="margin-top:8px">기준금액</div></div>
<div class="tiles" style="top:400px">
 <div class="tile wide t-blue"><div class="who" style="font-size:36px">주식 전환 이익</div><div class="amt">1억<small>원</small></div></div>
 <div class="tile t-green"><div class="who">싸게 인수</div><div class="amt" style="font-size:52px">30%·1억</div></div>
 <div class="tile t-red"><div class="who">비싸게 양도</div><div class="amt" style="font-size:52px">30%·1억</div></div>
</div>
<div class="abs small" style="left:60px;right:60px;top:930px;font-size:30px;font-weight:600;color:#fff">· 30%·1억: 사채 시가 30%와 1억 원 중 적은 금액<br>· 증여일은 인수일·전환일·양도일</div>
{FT(6, True, '시행령 제30조②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '전환사채 발행 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">전환가액</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
