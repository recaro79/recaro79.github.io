import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 267
SLUG = 'trust-beneficial-right-transfer-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '부동산 신탁의 수익권을 파셨다면 — 신탁 수익권 양도소득세 20%(3억 원 초과분 25%), 기본공제 250만 원 따로, 2개월 안 예정신고, 신탁재산 지배권이 넘어가면 부동산 양도로 과세'
DESC = '2021년 1월 1일 이후 신탁의 이익을 받을 권리(신탁 수익권)를 양도하면 양도소득세 과세 대상입니다. 세율은 과세표준 3억 원 이하 20%, 초과분 25%이고, 부동산·주식·파생상품과 별도 그룹으로 손익을 계산하고 기본공제 250만 원을 받습니다. 양도일이 속하는 달 말일부터 2개월 안에 예정신고합니다. 자본시장법상 수익증권·배당소득으로 과세되는 수익권, 채권 담보용 선순위 수익권 등은 제외되고, 수익권 양도로 신탁재산 지배·통제권이 사실상 넘어가면 신탁재산 자체의 양도로 봅니다. 소득세법 제94조·제102조·제103조·제104조·제105조, 시행령 제159조의3 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제94조①6호·제104조①14호, 시행령 제159조의3'
TAGS = ['신탁수익권', '부동산신탁', '양도소득세', '예정신고', '수익권양도', '부산세무사']
ALTS = ['신탁 수익권 양도세 (표지)', '신탁 수익권 양도세 (상담 질문)', '신탁 수익권 양도세 (과세 대상)', '신탁 수익권 양도세 (O·X 퀴즈)', '신탁 수익권 양도세 (계산)', '신탁 수익권 양도세 (주의할 점)', '신탁 수익권 양도세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부동산을 신탁회사에 맡겨 두고(신탁), 그 신탁에서 이익을 받을 권리인 <b>신탁 수익권</b>을 다른 사람에게 넘기는 경우가 있습니다. 부동산 자체를 판 것이 아니니 세금이 없다고 생각하기 쉽지만, <b>2021년부터 신탁 수익권 양도도 양도소득세 과세 대상</b>입니다. 오늘은 과세 대상과 세율, 신고 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2021년 1월 1일 이후</b> 신탁 수익권을 양도하면 양도소득세를 냅니다. 세율은 과세표준 <b>3억 원 이하 20%, 초과분 25%</b>입니다.</li><li>부동산·주식·파생상품과 <b>별도 그룹</b>으로 손익을 계산하고 <b>기본공제 250만 원</b>을 따로 받습니다. 양도한 달 말일부터 <b>2개월 안 예정신고</b>합니다.</li><li>수익권 양도로 신탁재산의 <b>지배·통제권이 사실상 넘어가면</b> 신탁재산(부동산) 자체를 판 것으로 보아 부동산 양도세 규정을 적용합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제94조·제102조·제103조·제104조·제105조, 시행령 제159조의3 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"토지를 신탁해 두었는데, 그 수익권 일부를 1억 원 이익을 보고 넘겼습니다. 세금이 있나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>임○○ 님(가칭)은 부동산 신탁의 수익권 일부를 다른 투자자에게 넘기면서 <b>양도차익 1억 원</b>(양도가액 − 취득가액 − 필요경비)이 생겼습니다. 이 양도로 신탁재산 전체의 지배권이 넘어가지는 않았습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 과세 대상과 제외 대상</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>과세 대상</td><td>신탁의 이익을 받을 권리(신탁 수익권)의 양도로 생긴 소득</td><td>소득세법 제94조①6호</td></tr>
<tr><td>제외 ①</td><td>자본시장법 제110조에 따른 수익권·수익증권(금전신탁 수익증권 등)</td><td>시행령 제159조의3 1호</td></tr>
<tr><td>제외 ②</td><td>투자신탁 수익권 등 양도소득이 <b>배당소득</b>으로 과세되는 수익권</td><td>같은 조 2호·3호</td></tr>
<tr><td>제외 ③</td><td>위탁자의 채권자가 채권 담보로 원리금 범위에서 참여한 <b>선순위 수익권</b>(수익자명부 변동상황명세서 제출 필요)</td><td>같은 조 4호</td></tr>
<tr><td>신탁재산 양도로 보는 경우</td><td>수익권 양도로 신탁재산 지배·통제권이 사실상 이전되는 경우</td><td>제94조①6호 단서</td></tr>
</table></div>
<p>이 규정은 <b>2021년 1월 1일 이후 양도하는 분</b>부터 적용됩니다(소득세법 부칙 2020.12.29. 제17조).</p>

<h2>2. 임○○ 님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>양도차익 1억 원</th><th>참고: 양도차익 4억 원</th></tr>
<tr><td>양도소득금액</td><td>100,000,000</td><td>400,000,000</td></tr>
<tr><td>기본공제(신탁 수익권 그룹)</td><td>△2,500,000</td><td>△2,500,000</td></tr>
<tr><td>과세표준</td><td>97,500,000</td><td>397,500,000</td></tr>
<tr><td>세율</td><td>20%</td><td>3억 원까지 20%, 초과분 25%</td></tr>
<tr><td><b>양도소득세</b></td><td><b>19,500,000</b></td><td><b>84,375,000</b></td></tr>
</table></div>
<p>여기에 지방소득세(양도소득분)가 따로 붙습니다(<a href="/column/174-capital-gains-local-income-tax.html">칼럼 174</a>). 신탁 수익권은 토지·건물이 아니어서 <b>장기보유특별공제가 적용되지 않으며</b>, 같은 해 부동산에서 난 손실과도 <b>통산할 수 없습니다</b>(제102조①).</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 넘긴 권리가 과세 대상 <b>신탁 수익권</b>인지, 제외되는 수익증권·담보용 선순위 수익권인지 확인했다.</li>
<li>☐ 수익권 양도로 <b>신탁재산 지배권이 넘어가는지</b> 검토했다(넘어가면 부동산 양도로 과세 — 1세대1주택 비과세·중과 등 부동산 규정 적용).</li>
<li>☐ 양도일이 속하는 달 말일부터 <b>2개월 안 예정신고</b>를 준비했다(제105조①1호).</li>
<li>☐ 수익권을 <b>가족에게 싸게</b> 넘기는 경우 증여세·부당행위계산 문제도 함께 검토했다(신탁이익 증여는 <a href="/column/134-trust-benefit-gift-tax.html">칼럼 134</a>).</li>
</ul>
<p>신탁 구조는 계약 내용에 따라 세금이 크게 달라집니다. 수익권을 넘기기 전에 신탁계약서를 들고 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>신탁계약서·수익권 증서</td><td>수익권 종류·순위</td></tr>
<tr><td>수익권 양도계약서</td><td>양도가액·양도일</td></tr>
<tr><td>수익권 취득 자료</td><td>취득가액·필요경비</td></tr>
<tr><td>신탁 수익자명부 변동 자료</td><td>지배권 이전 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부동산 신탁 수익권 양도</div><div class="t">수익권도<br>양도세 20%</div><div class="series">양도세 절세 series 24편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">임○○ 님</div><div class="say">땅이 아니라<br><span class="mk">신탁 수익권</span>을<br>팔았는데요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2021년부터<br><span class="hl">양도세 대상</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이건 빠져요</div><div class="h1" style="margin-top:8px">과세 제외 수익권</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">자본시장법 수익증권<br><span style="color:#c0392b">금전신탁 등</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">배당소득 과세 수익권<br><span style="color:#1b5fa8">투자신탁 등</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">채권 담보용<br><span style="color:#1f8a57">선순위 수익권</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제159조의3')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">신탁 수익권도<br>장기보유특별공제를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">받을 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 토지·건물이 아니라<br><b style="font-weight:900">장기보유특별공제가 없어요.</b></div>
{FT(4, True, '소득세법 제95조②·제104조①14호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">수익권 양도차익 1억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1억 − 250만</small><b style="color:#2fa36b">9,750만</b></div><div class="op">×</div><div class="bx"><small>3억 이하</small><b style="color:#ff5c8a">20%</b></div></div>
<div class="total" style="top:610px"><small>신탁 수익권 양도소득세</small><b>1,950만 원</b><span>3억 원 초과분은 25% · 지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 기본공제는 그룹별 따로<br>· 부동산 손실과 통산 불가</div>
{FT(5, True, '소득세법 제102조①·제103조①·제104조①14호')}</div>''',
# 6 주의
f'''<div class="c bg-pink">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이것만은 꼭</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">지배권이 넘어가면<br><span style="color:#c0392b">부동산 양도로 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">예정신고<br><span style="color:#1b5fa8">양도 월말부터 2개월</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">적용 시기<br><span style="color:#1f8a57">2021.1.1. 이후 양도분</span></div></div>
</div>
{FT(6, True, '소득세법 제94조①6호 단서·제105조①1호')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '수익권 넘기기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">신탁계약</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
