import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 323
SLUG = 'land-contribution-to-joint-business-transfer'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '내 땅을 배우자·자녀와 함께하는 임대사업에 내놓으시면 — 공동사업 현물출자도 양도입니다, 등기와 관계없이 출자한 날(또는 등기접수일 중 빠른 날)에 출자한 땅 전체에 양도소득세'
DESC = '거주자가 공동사업(부동산임대업·주택신축판매업 등)을 하기로 약정하고 토지 등을 그 공동사업에 현물출자하면 등기와 관계없이 현물출자한 날 또는 등기접수일 중 빠른 날에 공동사업체에 유상으로 양도한 것으로 봅니다(소득세법 제88조1호, 소득세법 기본통칙 88-0…2, 국세청 서면4팀-2305·재산세과-613). 국세청은 출자한 자산 전체가 유상 이전된 것으로 보고(재일46014-707), 대법원도 조합에 대한 현물출자를 양도로 봅니다(대법원 2003두2137). 다만 해당 여부는 사실관계로 판단합니다. 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제88조1호, 기본통칙 88-0…2, 서면4팀-2305, 재산세과-613'
TAGS = ['양도소득세', '현물출자', '공동사업', '부부공동임대', '건물신축', '부산세무사']
ALTS = ['공동사업 현물출자 양도세 (표지)', '공동사업 현물출자 양도세 (상담 질문)', '공동사업 현물출자 양도세 (양도로 보는 이유)', '공동사업 현물출자 양도세 (O·X 퀴즈)', '공동사업 현물출자 양도세 (계산 예시)', '공동사업 현물출자 양도세 (미리 점검)', '공동사업 현물출자 양도세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"아버지 땅에 건물을 지어 아들과 같이 세를 놓자", "남편 명의 땅에 부부가 함께 상가를 지어 공동으로 임대하자" — 이런 계획을 많이 상담드립니다. 그런데 땅 주인이 그 땅을 <b>공동사업에 내놓는(현물출자) 약정</b>을 하면, 세법은 땅을 <b>공동사업체에 판 것(양도)</b>으로 봅니다. 돈을 한 푼 받지 않았는데도 <b>양도소득세</b>가 나올 수 있다는 뜻입니다. 건물을 짓기 전에 꼭 짚어 보셔야 할 내용을 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공동사업(부동산임대업·주택신축판매업 등)을 하기로 약정하고 땅·건물을 그 사업에 <b>현물출자</b>하면 <b>양도</b>로 봅니다.</li><li>양도 시기는 등기와 관계없이 <b>현물출자한 날 또는 등기접수일 중 빠른 날</b>이고, 국세청은 <b>출자한 자산 전체</b>를 유상 이전으로 봅니다.</li><li>현물출자에 해당하는지는 계약 내용 등 <b>사실관계로 판단</b>하므로, 동업계약서를 쓰거나 공동사업자등록을 하기 <b>전에</b> 검토하셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조1호, 소득세법 기본통칙 88-0…2, 국세청 서면인터넷방문상담4팀-2305(2005.11.23.)·재산세과-613(2009.3.24.) / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제 이름으로 된 땅에 아들이 돈을 보태 건물을 짓고, 둘이 공동사업자로 세를 놓으려 합니다. 땅은 제 명의 그대로인데 세금 문제가 있나요?"</div>

<h2>1. 왜 '판 것'으로 볼까요</h2>
<p>세법은 "양도"를 <b>등기·등록과 관계없이</b> 매도, 교환, 법인에 대한 현물출자 등으로 자산을 <b>유상으로 사실상 이전</b>하는 것이라고 정합니다(소득세법 제88조1호). 개인끼리 하는 공동사업은 법인이 아니지만, 공동사업(조합)에 내놓은 자산은 출자자 개인 재산과 구별되는 <b>조합원 모두의 재산(합유)</b>이 되고, 출자자는 그 대가로 <b>조합원 지위</b>를 얻습니다. 그래서 유상 이전, 곧 양도로 봅니다.</p>
<div class="tbl"><table>
<tr><th>근거</th><th>내용</th></tr>
<tr><td>소득세법 기본통칙 88-0…2</td><td>공동사업(주택신축판매업 등)을 경영할 것을 약정하는 계약에 따라 토지 등을 공동사업체에 현물출자하면 <b>등기에 관계없이 현물출자한 날 또는 등기접수일 중 빠른 날</b>에 유상 양도한 것으로 봅니다.</td></tr>
<tr><td>국세청 서면4팀-2305(2005.11.23.)</td><td>부동산<b>임대업</b> 공동사업에 토지를 현물출자하는 경우에도 같다고 회신했습니다. 해당 여부는 사실관계를 확인하여 판단합니다.</td></tr>
<tr><td>국세청 재산세과-613(2009.3.24.)</td><td>부부가 각자의 땅 위에 건물을 지어 공동으로 임대하려는 질의에도 같은 원칙으로 회신(해당 여부는 사실판단)했습니다.</td></tr>
<tr><td>국세청 재일46014-707(1996.3.15.)</td><td>두 사람이 각자의 토지를 공동사업에 현물출자한 경우 <b>출자 자산 전체</b>가 양도소득세 과세대상이라고 회신했습니다(위 서면4팀-2305에 인용).</td></tr>
<tr><td>대법원 2003두2137(2003.5.16.)</td><td>조합에 대한 자산의 현물출자는 자산의 유상 이전으로서 양도에 해당한다고 판단했습니다(위 서면4팀-2305에 인용).</td></tr>
</table></div>
<p class="small">※ 법인에 현물출자하는 경우의 양도세 이월과세는 <a href="/column/16-incorporation-conversion.html">칼럼 16</a>, 가족 공동사업의 소득 분배는 <a href="/column/70-joint-business-income-split.html">칼럼 70</a>을 참고하세요.</p>

<h2>2. 세금은 얼마나 나올까요 (가상 사례)</h2>
<p>아버지가 2010년에 1억 원에 산 땅(현물출자 당시 시가 5억 원)을 2026년에 아들과의 공동 임대사업에 출자했다고 가정합니다. 사업용 토지로 보고 계산했습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>양도차익</td><td>5억 − 1억</td><td>400,000,000</td></tr>
<tr><td>장기보유특별공제</td><td>4억 × 30%(15년 이상)</td><td>120,000,000</td></tr>
<tr><td>기본공제</td><td></td><td>2,500,000</td></tr>
<tr><td>과세표준</td><td></td><td>277,500,000</td></tr>
<tr><td><b>양도소득세</b></td><td>기본세율 6~45%</td><td><b>85,510,000</b></td></tr>
<tr><td>지방소득세(별도)</td><td>양도소득세의 10%</td><td>8,551,000</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 필요경비는 없다고 보았고, 나대지 등으로 <b>비사업용 토지</b>에 해당하면 세율이 10%p 더해져 양도소득세가 약 1억 1,326만 원이 됩니다(<a href="/column/29-non-business-land.html">칼럼 29</a>). 실제 양도가액은 출자 당시 시가 평가 등 사실관계에 따라 달라집니다. 양도세 계산 순서는 <a href="/column/282-capital-gains-tax-calculation-steps.html">칼럼 282</a>를 참고하세요.</p>

<h2>3. 건물을 짓기 전에 점검하세요</h2>
<ul class="check">
<li>☐ 동업계약서에 땅을 <b>"출자"</b>한다는 내용이 들어가는지, 땅 소유는 그대로 두고 <b>사용만 허락</b>하는 구조인지 계약 내용을 확인했다.</li>
<li>☐ 출자로 보면 양도 시기가 <b>출자일(또는 등기접수일 중 빠른 날)</b>이 되어, 그 달 말일부터 <b>2개월 안</b>에 예정신고해야 한다는 점을 알고 있다.</li>
<li>☐ 그 땅이 <b>비사업용 토지</b>인지, 감면 대상인지 미리 따져 보았다.</li>
<li>☐ 공동사업자등록·건물 지분등기 전에 세무사와 <b>구조를 먼저 검토</b>했다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지 등기사항증명서·취득 계약서</td><td>취득 시기·취득가액</td></tr>
<tr><td>동업(공동사업) 계약서 초안</td><td>출자 여부·지분·손익분배비율</td></tr>
<tr><td>건축 계획·자금 계획</td><td>건축비 부담자·건물 지분등기 계획</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족과 공동 임대사업, 땅을 내놓으면</div><div class="t">출자도<br>양도예요</div><div class="series">양도세 절세 series 38편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">제 땅에 아들과<br><span class="mk">공동으로</span> 건물을 지어<br>세 놓으려고요</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">땅을 출자하시면<br><span class="hl">양도세</span>가 나와요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">이유 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">세법의 시각</div><div class="h1" style="margin-top:8px">왜 판 것일까요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">출자한 땅은<br><span style="color:#1f8a57">조합원 모두의 재산</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">대가로 받는 것<br><span style="color:#1b5fa8">조합원 지위</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">그래서<br><span style="color:#c0392b">유상 이전 = 양도</span></div></div>
</div>
{FT(3, True, '소득세법 제88조1호, 통칙 88-0…2')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">땅 등기를 안 옮기면<br>양도가 아니다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">등기와 관계없이</b> 출자한 날<br>(또는 등기접수일 중 빠른 날)이 양도일이에요.</div>
{FT(4, True, '통칙 88-0…2, 서면4팀-2305')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1억에 산 땅, 출자 때 5억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세는</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도차익</small><b style="color:#ff5c8a;font-size:58px">4억</b></div><div class="op">→</div><div class="bx"><small>장특공 30% 후</small><b style="color:#2fa36b;font-size:50px">2.775억</b></div></div>
<div class="total" style="top:610px"><small>양도소득세 (사업용 토지)</small><b>8,551만 원</b><span>지방소득세 10% 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">돈을 안 받아도</b><br>세금은 나와요</div>
{FT(5, True, '소득세법 제55조·제95조')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">계약서 쓰기 전에</div><div class="h1" style="margin-top:8px">미리 점검</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">출자인지 사용 허락인지<br><span style="color:#1f8a57">계약 내용 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">출자라면<br><span style="color:#1b5fa8">2개월 안 예정신고</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">비사업용 토지면<br><span style="color:#c0392b">+10%p 확인</span></div></div>
</div>
{FT(6, True, '소득세법 제104조·제105조')}</div>''',
CTA('건물 짓기 전에', '<span class="hl">출자 구조</span> 먼저 검토!', '2026.12.25'),
]
