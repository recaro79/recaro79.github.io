import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 289
SLUG = 'clan-land-sale-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '종중 땅을 파신다면 — 세무서 승인을 받은 종중은 법인세, 승인이 없으면 1거주자로 양도소득세, 2005년 12월 31일 이전에 취득한 종중 농지·임야는 비사업용 토지 중과(+10%p)에서 제외'
DESC = '종중(宗中)은 법인이 아닌 단체입니다. 세무서장의 승인을 받아 "법인으로 보는 단체"가 된 종중은 비영리법인으로 보아 토지 양도차익에 법인세를 내되, 양도소득세 방식으로 계산해 내는 신고 특례를 쓸 수 있고, 승인을 받지 않은 종중은 1거주자로 보아 양도소득세를 냅니다. 2005년 12월 31일 이전에 취득한 종중 소유 농지·임야는 비사업용 토지에서 제외되어 10%p 중과를 피할 수 있습니다. 국세기본법 제13조, 소득세법 제2조③·제104조, 시행령 제168조의8·제168조의9, 법인세법 제4조③·제62조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '국세기본법 제13조, 소득세법 제2조③·제104조, 시행령 제168조의8·9, 법인세법 제62조의2'
TAGS = ['종중토지', '종중양도세', '비사업용토지', '법인으로보는단체', '양도소득세', '부산세무사']
ALTS = ['종중 땅 양도 (표지)', '종중 땅 양도 (상담 질문)', '종중 땅 양도 (승인 여부)', '종중 땅 양도 (O·X 퀴즈)', '종중 땅 양도 (세액 비교)', '종중 땅 양도 (비사업용 제외)', '종중 땅 양도 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
선산이나 종중 논밭이 개발되거나 보상을 받게 되면 "종중 땅은 세금을 누가, 어떻게 내나요?"라는 질문을 많이 받습니다. 종중은 <b>세무서 승인을 받았는지</b>에 따라 내는 세금의 종류부터 달라지고, <b>언제 취득한 땅인지</b>에 따라 세율도 크게 달라집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>세무서장 <b>승인을 받아 법인으로 보는 단체</b>가 된 종중은 비영리법인으로서 <b>법인세</b>를 내고, 승인이 없는 종중은 <b>1거주자</b>로 보아 <b>양도소득세</b>를 냅니다.</li><li><b>2005년 12월 31일 이전에 취득한 종중 소유 농지·임야</b>는 비사업용 토지에서 제외되어 <b>+10%p 중과</b>가 적용되지 않습니다.</li><li>법인으로 보는 종중은 양도소득세 방식으로 계산해 법인세를 내는 <b>신고 특례</b>를 쓸 수 있고, 취득가액은 승인 전 <b>당초 취득가액</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(국세기본법 제13조, 소득세법 제2조③·제104조, 시행령 제168조의8·제168조의9, 법인세법 제4조③·제62조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"종중 회의에서 선산 일부를 팔기로 했는데, 세금은 종중이 내나요, 등기된 종원이 내나요?"</div>

<h2>1. 먼저, 종중이 세무서 승인을 받았나요?</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>세법상 취급</th><th>토지를 팔 때</th></tr>
<tr><td><b>승인받은 종중</b>(법인으로 보는 단체)</td><td>비영리내국법인</td><td><b>법인세</b>(신고 특례로 양도세 방식 계산 가능)</td></tr>
<tr><td><b>승인 없는 종중</b></td><td>1거주자(국내에 주사무소 등)</td><td><b>양도소득세</b></td></tr>
</table></div>
<p>국세기본법 제13조②에 따라 종중이 ① 규약을 갖추고 대표자를 선임하고, ② 자기 명의·계산으로 재산을 독립 관리하며, ③ 수익을 구성원에게 분배하지 않는 요건을 모두 갖춰 대표자가 세무서장의 <b>승인</b>을 받으면 법인으로 봅니다. 승인을 받지 않은 종중은 소득세법 제2조③에 따라 <b>1거주자</b>로 보아 소득세법을 적용합니다. 다만 구성원 간 이익 분배비율이 정해져 있거나 사실상 구성원별로 분배되는 것이 확인되면 각 구성원이 납세의무를 집니다.</p>
<p class="small">※ 승인을 받은 단체는 승인일이 속하는 과세기간부터 그 과세기간 종료일부터 3년이 되는 날이 속하는 과세기간까지는 거주자로 바꿀 수 없습니다(국세기본법 제13조③). 등기 명의가 종원으로 되어 있더라도 실제 소유자가 종중이라면 실질에 따라 판단될 수 있습니다(국세기본법 제14조).</p>

<h2>2. 2005년 이전 취득 종중 땅 — 비사업용 중과 제외</h2>
<p>농지·임야를 직접 경작하거나 근처에 살지 않고 보유하면 <b>비사업용 토지</b>가 되어 기본세율에 <b>10%p를 더한 세율</b>(16~55%)이 적용됩니다(소득세법 제104조①8호). 그런데 <b>종중이 소유한 농지·임야로서 2005년 12월 31일 이전에 취득한 것</b>은 비사업용 토지에서 제외됩니다(시행령 제168조의8③6호, 제168조의9③8호).</p>
<div class="tbl"><table>
<tr><th>가상 사례: 양도차익 3억 원, 20년 보유 임야</th><th>2005년 이전 취득(중과 제외)</th><th>2006년 이후 취득(비사업용)</th></tr>
<tr><td>장기보유특별공제 30%</td><td>9,000만 원</td><td>9,000만 원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>2억 750만 원</td><td>2억 750만 원</td></tr>
<tr><td>양도소득세</td><td>5,891만 원</td><td>7,966만 원</td></tr>
<tr><td>지방소득세 포함</td><td><b>6,480만 1천 원</b></td><td><b>8,762만 6천 원</b></td></tr>
</table></div>
<p class="small">※ 승인 없는 종중(1거주자)이 다른 양도 없이 1건만 양도한다고 가정했습니다. python으로 계산·검산했습니다. 차이는 약 <b>2,282만 원</b>입니다.</p>

<h2>3. 승인받은 종중(비영리법인)이라면</h2>
<ul class="check">
<li>☐ 토지 처분 수입은 원칙적으로 수익사업 소득이지만, 처분일 현재 <b>3년 이상 계속 고유목적사업에 직접 사용</b>한 자산의 처분 수입은 제외됩니다(법인세법 제4조③5호, 시행령 제3조②).</li>
<li>☐ 수익사업을 하지 않는 비영리법인은 토지 양도소득을 <b>양도소득세 방식(소득세법 계산 준용)으로 계산한 법인세</b>로 낼 수 있고, 양도소득 예정신고·납부도 준용합니다(법인세법 제62조의2).</li>
<li>☐ 이때 취득가액은 법인으로 승인받기 <b>전에 당초 취득한 가액</b>입니다(제62조의2④).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>종중 규약·대표자 선임 회의록</td><td>단체 요건</td></tr>
<tr><td>법인으로 보는 단체 승인서·고유번호증</td><td>법인세/양도세 구분</td></tr>
<tr><td>토지 등기부·토지대장(취득 원인과 날짜)</td><td>2005.12.31. 이전 취득 여부</td></tr>
<tr><td>종원 명의 신탁 관련 서류(판결문 등)</td><td>실질 소유자</td></tr>
</table></div>
<p>종중 땅은 등기 명의, 승인 여부, 취득 시기가 얽혀 있어 결론이 크게 달라집니다. 계약 전에 서류를 갖고 상담해 주시면 세금을 미리 계산해 드리겠습니다. 비사업용 토지 기본은 <a href="/column/29-non-business-land.html">칼럼 29</a>, 토지 수용 감면은 <a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>을 참고해 주세요.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">선산·종중 논밭을 파신다면</div><div class="t">종중 땅<br>세금은?</div><div class="series">양도세 절세 series 29편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">종중 총무님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 총무님</div><div class="say">종중 땅 세금,<br><span class="mk">누가 어떻게</span><br>내나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">세무서 승인부터<br><span class="hl">확인하세요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">구분 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">승인 여부에 따라</div><div class="h1" style="margin-top:8px">세금이 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">승인받은 종중<br><span style="color:#1b5fa8">비영리법인 → 법인세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">승인 없는 종중<br><span style="color:#c0392b">1거주자 → 양도세</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">분배비율 확인되면<br><span style="color:#1f8a57">종원별 납세의무</span></div></div>
</div>
{FT(3, True, '국세기본법 제13조②, 소득세법 제2조③')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">1990년에 산<br>종중 임야도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비사업용 중과?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 2005.12.31. 이전 취득<br><b style="font-weight:900">종중 농지·임야는 중과 제외</b>예요.</div>
{FT(4, True, '소득세법 시행령 제168조의8③6호·제168조의9③8호')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도차익 3억 · 20년 보유 임야 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2005년 이전 취득</small><b style="color:#2fa36b">6,480만</b></div><div class="op">vs</div><div class="bx"><small>비사업용(+10%p)</small><b style="color:#ff5c8a">8,763만</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함 차이</small><b>약 2,282만 원</b><span>승인 없는 종중 · 1건 양도 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">공통</b><br>· 장기보유특별공제 30%<br>· 기본공제 250만 원</div>
{FT(5, True, '소득세법 제95조②·제104조①8호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">승인받은 종중이라면</div><div class="h1" style="margin-top:8px">법인세 특례</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">고유목적 3년 이상 사용<br><span style="color:#1f8a57">처분 수입 과세 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">양도세 방식 계산<br><span style="color:#1b5fa8">법인세 신고 특례</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">취득가액은<br><span style="color:#c0392b">승인 전 당초 취득가</span></div></div>
</div>
{FT(6, True, '법인세법 제4조③5호·제62조의2, 시행령 제3조②')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '종중 땅 팔기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금</span> 미리 계산!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
