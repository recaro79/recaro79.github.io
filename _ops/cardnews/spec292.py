import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 292
SLUG = 'nominee-real-estate-tax'
CAT = '양도소득세·증여세'
DATE = '2026-12-11'
TITLE = '남의 이름으로 사 둔 땅·건물(명의신탁)이 있다면 — 토지·건물은 명의신탁 증여의제 대상이 아니지만, 양도세는 실제 소유자에게, 부동산실명법 과징금은 기준시가의 최대 30%(배우자·종중 특례)'
DESC = '다른 사람 이름으로 등기한 토지·건물은 주식과 달리 상증법 제45조의2 명의신탁 증여의제 대상에서 빠집니다. 하지만 국세기본법 제14조 실질과세에 따라 양도소득세 등은 실제 소유자에게 과세되고, 부동산실명법상 명의신탁약정은 무효이며 명의신탁자에게 부동산가액(기준시가)의 30% 범위에서 과징금, 형사처벌까지 있습니다. 배우자·종중 명의는 조세포탈 등 목적이 없으면 특례가 있습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '상증법 제45조의2, 국세기본법 제14조, 부동산실명법 제4·5·7·8조'
TAGS = ['명의신탁', '차명부동산', '부동산실명법', '과징금', '실질과세', '부산세무사']
ALTS = ['명의신탁 부동산과 세금 (표지)', '명의신탁 부동산과 세금 (상담 질문)', '명의신탁 부동산과 세금 (주식과 다른 점)', '명의신탁 부동산과 세금 (O·X 퀴즈)', '명의신탁 부동산과 세금 (과징금 계산)', '명의신탁 부동산과 세금 (배우자·종중 특례)', '명의신탁 부동산과 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
상담을 하다 보면 <b>"예전에 사정이 있어서 땅을 동생 이름으로 사 두었는데, 이제 팔려고 하니 세금이 걱정됩니다"</b>라는 말씀을 듣곤 합니다. 남의 이름으로 사 둔 부동산, 이른바 <b>명의신탁 부동산</b>은 세금 문제와 함께 부동산실명법 문제가 같이 따라옵니다. 오늘은 이 부분을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주식은 남의 이름으로 두면 증여세(명의신탁 증여의제)가 나오지만, <b>토지·건물은 이 규정에서 제외</b>됩니다.</li><li>그러나 세금은 <b>실제 소유자</b>를 기준으로 매깁니다(실질과세). 팔 때 양도소득세도 실제 소유자가 납세의무자입니다.</li><li>부동산실명법상 명의신탁약정은 <b>무효</b>이고, 명의신탁자에게 <b>부동산가액의 30% 범위 과징금</b>과 형사처벌이 있습니다. 배우자·종중은 조세포탈 등 목적이 없으면 특례가 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제45조의2, 국세기본법 제14조, 부동산 실권리자명의 등기에 관한 법률 제4조·제5조·제7조·제8조, 같은 법 시행령 제3조의2·별표 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 전 동생 이름으로 사 둔 땅을 이제 팔려고 합니다. 세금은 누가, 얼마나 내야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>박○○ 님(가칭)은 3년 전 본인 돈으로 산 토지를 동생 명의로 등기해 두었습니다. 이 토지의 현재 기준시가는 <b>3억 원</b>입니다. 이 경우 세금과 부동산실명법상 불이익을 나누어 보면 다음과 같습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 실제 과징금은 시장·군수·구청장이 위반 사정을 보고 부과합니다.</p>

<h2>1. 주식과 부동산, 명의신탁 세금이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>주식 등(명의개서 재산)</th><th>토지·건물</th></tr>
<tr><td>명의신탁 증여의제(증여세)</td><td>조세회피 목적이 있으면 실제 소유자가 명의자에게 <b>증여한 것으로 봄</b>(<a href="/column/67-nominee-stock-deemed-gift.html">칼럼 67</a>)</td><td><b>적용 제외</b>(제45조의2① 괄호)</td></tr>
<tr><td>양도·보유 세금</td><td colspan="2">명의가 아니라 <b>사실상 귀속되는 자(실제 소유자)</b>를 납세의무자로 세법 적용(국세기본법 제14조①)</td></tr>
<tr><td>부동산실명법</td><td>해당 없음</td><td>명의신탁약정 무효, 과징금·형사처벌</td></tr>
</table></div>
<p>즉 땅·건물은 "증여세가 없으니 괜찮다"가 아니라, <b>세금은 실제 소유자에게 그대로 나오고 여기에 부동산실명법 제재가 더해지는 구조</b>입니다. 실제 소유자가 다른 주택을 가지고 있다면, 남의 이름으로 된 집이 실제 소유자의 주택으로 다뤄질 수 있다는 점도 유의하셔야 합니다.</p>

<h2>2. 부동산실명법상 불이익</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>약정의 효력</td><td>명의신탁약정과 그에 따른 물권변동은 <b>무효</b>(상대방이 명의신탁 사실을 모른 채 명의수탁자와 계약한 경우 등은 예외), 무효를 제3자에게 대항하지 못함</td><td>법 제4조</td></tr>
<tr><td>과징금</td><td>명의신탁자에게 해당 부동산가액(소유권은 소득세법상 <b>기준시가</b>)의 <b>30% 범위</b>에서 부과</td><td>법 제5조①②</td></tr>
<tr><td>과징금 부과율</td><td>부동산평가액 기준(5억 원 이하 5%, 30억 원 이하 10%, 초과 15%) + 위반기간 기준(1년 이하 5%, 2년 이하 10%, 2년 초과 15%)</td><td>시행령 제3조의2·별표</td></tr>
<tr><td>감경</td><td>조세포탈이나 법령상 제한 회피 목적이 아니면 <b>50% 감경 가능</b></td><td>시행령 제3조의2 단서</td></tr>
<tr><td>형사처벌</td><td>명의신탁자 5년 이하 징역 또는 2억 원 이하 벌금, 명의수탁자 3년 이하 징역 또는 1억 원 이하 벌금</td><td>법 제7조</td></tr>
</table></div>

<h2>3. 사례의 과징금 계산</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>금액(원)</th></tr>
<tr><td>부동산평가액</td><td>기준시가</td><td>300,000,000</td></tr>
<tr><td>부과율 ①</td><td>5억 원 이하</td><td>5%</td></tr>
<tr><td>부과율 ②</td><td>위반기간 2년 초과(3년)</td><td>15%</td></tr>
<tr><td><b>과징금</b></td><td>3억 원 × (5% + 15%)</td><td><b>60,000,000</b></td></tr>
<tr><td>감경 시</td><td>조세포탈 등 목적이 아닌 경우 50% 감경 가능</td><td>30,000,000</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 이와 별도로 양도할 때에는 실제 소유자 기준으로 양도소득세를 계산합니다.</p>

<h2>4. 배우자·종중·종교단체 특례</h2>
<p>다음 경우로서 <b>조세포탈, 강제집행 면탈, 법령상 제한 회피 목적이 없으면</b> 무효·과징금·형사처벌 규정(법 제4조~제7조)이 적용되지 않습니다(법 제8조).</p>
<ul class="check">
<li>☐ <b>배우자</b> 명의로 부동산을 등기한 경우</li>
<li>☐ <b>종중</b>이 보유한 부동산을 종중 외의 사람 명의로 등기한 경우(<a href="/column/289-clan-land-sale-tax.html">칼럼 289</a>)</li>
<li>☐ <b>종교단체</b> 명의로 그 산하 조직이 보유한 부동산을 등기한 경우</li>
</ul>
<p>다만 이 특례는 부동산실명법상 제재에 관한 것이고, 세금은 여전히 실제 소유자 기준으로 판단합니다.</p>

<h2>5. 정리를 원하신다면</h2>
<ul class="check">
<li>☐ 누가 돈을 냈는지(매입 자금), 누가 관리·사용했는지 <b>객관적 자료</b>를 먼저 모았다.</li>
<li>☐ 명의를 정리하는 방법(실명등기, 매매, 증여 등)마다 <b>양도세·증여세·취득세</b>가 달라진다는 점을 확인했다.</li>
<li>☐ 과징금은 이미 명의신탁관계를 종료했거나 실명등기를 했다면 <b>그 시점의 가액</b>으로 계산된다는 점을 알았다(법 제5조② 단서).</li>
</ul>
<p>명의신탁 부동산은 세금과 민사·형사 문제가 얽혀 있어 정리 순서가 중요합니다. 혼자 결정하시기 전에 꼭 상담받아 보시길 권합니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본·매매계약서</td><td>취득 시기·명의</td></tr>
<tr><td>매입 대금 이체 내역·대출 서류</td><td>실제 자금 부담자</td></tr>
<tr><td>재산세 납부·임대료 수령 내역</td><td>실제 관리·사용자</td></tr>
<tr><td>실제 소유자의 다른 부동산 목록</td><td>주택 수·세율 판단</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">명의신탁 부동산</div><div class="t">남의 이름으로 산 땅,<br>세금은 누가?</div><div class="series">양도세 절세 series 30편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 님</div><div class="say">동생 이름으로 산 땅,<br>팔 때 세금은<br><span class="mk">누가</span> 내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">실제 소유자</span>가<br>내는 게 원칙이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 보기 →</div>
{FT(2, False)}</div>''',
# 3 주식과 다른 점
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">주식과 부동산은 달라요</div><div class="h1" style="margin-top:8px">명의신탁 세금</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">주</div><div class="tx">차명 주식<br><span style="color:#c0392b">증여세(증여의제)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">땅</div><div class="tx">차명 토지·건물<br><span style="color:#1b5fa8">증여의제 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">!</div><div class="tx">팔 때 양도세는<br><span style="color:#1f8a57">실제 소유자에게</span></div></div>
</div>
{FT(3, True, '상증법 제45조의2①, 국세기본법 제14조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">부동산은 증여세가<br>없으니 차명도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">괜찮다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 약정은 무효이고<br><b style="font-weight:900">과징금·형사처벌</b>이 있어요.</div>
{FT(4, True, '부동산실명법 제4조·제5조·제7조')}</div>''',
# 5 과징금 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">기준시가 3억 · 3년째 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">과징금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>가액 기준</small><b style="color:#2fa36b">5%</b></div><div class="op">+</div><div class="bx"><small>기간 기준</small><b style="color:#ff5c8a">15%</b></div></div>
<div class="total" style="top:610px"><small>3억 원 × 20%</small><b>6,000만 원</b><span>탈세 목적 아니면 50% 감경 가능</span></div>
<img class="ch" src="ch/wow-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">한도</b><br>부동산가액(기준시가)의<br>30% 범위</div>
{FT(5, True, '부동산실명법 제5조, 시행령 제3조의2·별표')}</div>''',
# 6 특례
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">탈세·면탈 목적이 없다면</div><div class="h1" style="margin-top:8px">제재 특례</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">배우자 명의<br><span style="color:#1f8a57">등기한 경우</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">종중 땅을<br><span style="color:#1b5fa8">종중 외 명의로</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">세금은 그래도<br><span style="color:#c0392b">실제 소유자 기준</span></div></div>
</div>
{FT(6, True, '부동산실명법 제8조, 국세기본법 제14조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '명의 정리 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">순서</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
