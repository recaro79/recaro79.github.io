import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 489
SERIES = '36'
SLUG = 'dividend-declared-after-death-not-inheritance-property'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '돌아가신 뒤에 배당이 결정됐다면, 그 배당금은 상속재산일까요? — 결정(잉여금 처분)이 사망 전이냐 후냐로 갈립니다'
DESC = '상속재산은 돌아가신 분에게 귀속되는 재산적 가치가 있는 모든 권리입니다(상증법 제2조3호). 국세청은 주주총회에서 잉여금 처분(배당)이 확정된 뒤 지급 전에 돌아가시면 그 배당금은 상속재산이지만, 확정 전에 돌아가시면 상속재산이 아니라고 봅니다(서면인터넷방문상담4팀-701). 정비사업조합이 상속개시 뒤 총회에서 수익사업 이익을 분배하기로 한 배당금도 상속재산에 포함하지 않습니다(서면-2023-상속증여-2376). 이때 배당금은 상속인의 배당소득입니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조3호, 소득세법 제17조, 시행령 제46조2호, 국세청 서면-2023-상속증여-2376, 서면인터넷방문상담4팀-701'
TAGS = ['상속세', '상속재산', '배당금', '배당소득', '재개발조합', '부산세무사']
ALTS = ['사망 후 배당 결정 (표지)', '배당금 상속재산 문의 (상담 질문)', '사망 후 결정 배당도 상속재산 O·X 퀴즈', '시점별 정리 (목록)', '핵심 기준 (숫자 타일)', '날짜 비교 예시 (계산 예시)', '상속세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아버님이 회사 주식을 갖고 계시다 돌아가셨는데 <b>얼마 뒤 주주총회에서 배당이 결정</b>되어 상속인 계좌로 배당금이 들어오는 경우가 있습니다. 재개발조합이 조합원에게 <b>수익을 나눠 주는</b> 경우도 비슷합니다. 이 배당금을 상속재산에 넣어야 할지, 기준은 <b>배당이 확정된 날</b>입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주주총회 등에서 배당(잉여금 처분)이 <b>확정된 뒤</b> 지급 전에 돌아가셨다면 그 배당금은 <b>상속재산</b>입니다.</li><li>배당이 <b>돌아가신 뒤에 확정</b>되었다면 상속재산이 <b>아닙니다</b>. 정비사업조합의 이익 분배금도 같습니다(서면-2023-상속증여-2376).</li><li>이 경우 배당금은 <b>상속인의 배당소득</b>이라, 상속인의 금융소득에 더해집니다. 물론 <b>주식·조합원 지위 자체</b>는 상속재산입니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조, 소득세법 제17조·시행령 제46조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 5월에 돌아가셨는데, 재개발조합이 10월 총회에서 수익을 나누기로 해 11월에 제 이름으로 배당금이 들어왔습니다. 상속세 신고에 넣어야 하나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제2조 3호</td><td>"상속재산"은 피상속인에게 귀속되는 모든 재산(금전으로 환산할 수 있는 경제적 가치가 있는 물건, 재산적 가치가 있는 법률상·사실상의 모든 권리)</td></tr>
<tr><td>소득세법 제17조①1호</td><td>내국법인으로부터 받는 이익이나 잉여금의 배당 또는 분배금은 배당소득</td></tr>
<tr><td>소득세법 시행령 제46조 2호</td><td>잉여금 처분에 의한 배당의 수입시기는 <b>그 법인의 잉여금 처분결의일</b></td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면인터넷방문상담4팀-701<br>(2004.5.19.)</td><td>주주총회에서 잉여금 처분이 <b>확정된 날 현재 생존</b>하던 주주가 배당금을 받기 전에 사망하면 그 배당금은 <b>상속재산에 포함</b>, 처분이 <b>확정되기 전에 사망</b>하면 <b>포함하지 않음</b></td></tr>
<tr><td>서면-2023-상속증여-2376<br>(2024.3.7.)</td><td>2022.5.11. 사망한 재개발조합 조합원에 대해 같은 해 10.29. 조합원 총회에서 수익사업 이익 분배를 결정, 11.11. 상속인에게 지급·배당소득 원천징수 → <b>상속개시일 이후 잉여금 처분이 확정된 배당금은 상속재산에 포함하지 않음</b></td></tr>
<tr><td>사전-2021-법규소득-0002<br>(2022.1.12.)</td><td>정비사업조합 조합원이 청산금이 아닌 <b>수익사업 이익을 분배</b>받으면 소득세법 제17조의 배당소득</td></tr>
</table></div>

<h2>3. 날짜로 비교하면 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>배당 확정(주총 결의)</th><th>사망</th><th>배당금 1,000만 원은</th></tr>
<tr><td>사례 A</td><td>3월 28일</td><td>3월 10일</td><td><b>상속재산 아님</b> → 상속인 배당소득</td></tr>
<tr><td>사례 B</td><td>3월 20일</td><td>3월 25일(지급 전)</td><td><b>상속재산에 포함</b></td></tr>
</table></div>
<p class="small">※ 두 사례 모두 주식 자체는 상속재산으로 평가해 신고합니다. 이해를 돕기 위한 예시입니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>배당금이 언제 <b>결의</b>되었는지 주주총회(조합 총회) <b>의사록</b>으로 확인하세요. 지급일이 아니라 결의일이 기준입니다.</li>
<li>사망 후 결정된 배당금은 상속인 본인의 배당소득이라, 다른 이자·배당과 합쳐 <b>연 2천만 원</b>을 넘으면 종합소득세 신고 대상이 될 수 있습니다.</li>
<li>주식을 상속재산으로 평가하는 방법은 비상장·상장에 따라 다르니 함께 확인하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 주주총회·조합 총회 의사록(결의일)</li>
<li>☐ 배당금 지급 통지서·원천징수영수증</li>
<li>☐ 사망진단서(사망일)</li>
<li>☐ 주식·조합원 지위 평가 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>총회 의사록</td><td>배당 확정일</td></tr>
<tr><td>원천징수영수증</td><td>소득자(상속인 여부)</td></tr>
<tr><td>주주명부</td><td>주식 수·지분</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">돌아가신 뒤 결정된 배당</div><div class="t">상속재산이<br>아니에요</div><div class="series">상속세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 님</div><div class="say">아버지 사망 후 조합이<br>배당을 결정했어요.<br><span class="mk">상속재산인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">사망 후 결정이면<br><span class="hl">상속재산 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">사망 후에 결정된<br>배당금도 <span style="background:linear-gradient(transparent 60%,#fff 60%)">상속재산</span>에<br>넣는다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 상속인의<br><b style="font-weight:900">배당소득이에요</b></div>
{FT(3, True, '서면-2023-상속증여-2376')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">기준은 결의일</div><div class="h1" style="margin-top:8px">시점별 정리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">결의 후 지급 전 사망<br><span style="color:#c0392b">상속재산 O</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">사망 후 배당 결의<br><span style="color:#1f8a57">상속재산 X</span></div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">주식·조합원 지위<br>자체는 상속재산</div></div>
</div>
{FT(4, True, '서면인터넷방문상담4팀-701')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">판단 기준</div><div class="h1" style="margin-top:8px">이것만 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">기준일</div><div class="amt" style="font-size:50px">결의일</div></div>
 <div class="tile t-green"><div class="who">지급일</div><div class="amt" style="font-size:50px">기준 아님</div></div>
 <div class="tile t-orange"><div class="who">사망 후 결의</div><div class="amt" style="font-size:46px">배당소득</div></div>
 <div class="tile t-violet"><div class="who">금융소득</div><div class="amt" style="font-size:50px">2천만</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">총회 의사록으로 날짜를 확인해요</div>
{FT(5, True, '소득령 제46조2호')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">배당금 1,000만 원 예시</div><div class="h1" style="font-size:62px;margin-top:6px">날짜가 가른다</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>A: 3.10. 사망</small><b style="font-size:46px">3.28. 결의</b></div><div class="op">vs</div><div class="bx"><small>B: 3.20. 결의</small><b style="font-size:46px">3.25. 사망</b></div></div>
<div class="total" style="top:610px"><small>A는 상속인 배당소득</small><b>B만 상속재산</b><span>지급일이 아니라 결의일 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">의사록을<br><b style="color:#e0463c">꼭 받아 두세요!</b></div>
{FT(6, True, '상증법 제2조3호')}</div>""",
CTA('상속 후 배당금을 받으셨다면,', '<span class="hl">결의일</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
