import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 454
SLUG = 'dividend-declared-after-death-not-inheritance'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '부모님이 돌아가신 뒤 회사가 배당을 결의했다면 — 사망 후에 잉여금 처분이 확정된 배당금은 상속재산이 아니라 상속인이 받는 배당소득입니다, 사망 전에 결의됐는데 못 받으신 배당금은 상속재산'
DESC = '상속개시일 이후 잉여금의 처분이 확정된 배당금은 상속재산에 포함하지 않습니다(국세청 서면-2023-상속증여-2376, 서면-2023-상속증여-1820). 주주총회에서 잉여금의 처분이 확정된 날 현재 생존하던 주주가 배당금을 받기 전에 사망했다면 그 배당금은 상속재산에 포함됩니다(서면인터넷방문상담4팀-701). 사망 후 결의된 배당금은 비상장주식 순자산가액 계산 시 부채에도 넣지 않습니다(재재산46014-77). 잉여금 처분에 의한 배당소득의 수입시기는 잉여금 처분결의일입니다(소득세법 시행령 제46조2호). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조3호, 소득세법 제17조, 시행령 제46조2호, 국세청 서면-2023-상속증여-2376·1820, 서면4팀-701, 재재산46014-77'
TAGS = ['상속세', '배당금', '상속재산', '비상장주식', '배당소득', '부산세무사']
ALTS = ['사망 후 배당금 상속재산 (표지)', '사망 후 배당금 (상담 질문)', '배당금 상속재산 판단 (목록)', '사망 후 결의 배당 O·X 퀴즈', '시점별 판단 (숫자 타일)', '사망 후 배당 예시', '사망 후 배당금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사를 운영하시던 부모님이 연초에 돌아가시면, 3월 정기주주총회에서 지난해 이익으로 <b>배당</b>을 결의하는 경우가 많습니다. 재건축조합이 청산하면서 조합원에게 배당을 주는 경우도 있습니다. 이때 "이 배당금도 상속재산으로 신고해야 하느냐"는 질문을 받습니다. 기준은 <b>잉여금 처분(배당 결의)이 확정된 날이 사망 전이냐 후냐</b>입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>사망 후에</b> 잉여금 처분(배당 결의)이 확정된 배당금은 <b>상속재산이 아닙니다</b>(서면-2023-상속증여-2376·1820).</li><li><b>사망 전에</b> 배당 결의가 확정됐는데 돌아가셔서 못 받은 배당금은 <b>상속재산</b>입니다(서면인터넷방문상담4팀-701).</li><li>사망 후 결의된 배당은 그때 주주인 <b>상속인의 배당소득</b>이 됩니다. 배당소득의 수입시기는 <b>잉여금 처분결의일</b>입니다(소득세법 시행령 제46조2호).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조3호, 소득세법 제17조, 시행령 제46조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 2월에 돌아가셨고, 아버지가 100% 주주였던 회사가 3월 주주총회에서 지난해 이익으로 2억 원을 배당하기로 했습니다. 이 2억 원을 상속재산에 넣어야 하나요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2023-상속증여-2376<br>(2024.3.7.)</td><td><b>상속개시일 이후</b> 잉여금의 처분이 확정된 경우 해당 배당금은 <b>상속재산에 포함하지 않음</b></td></tr>
<tr><td>서면-2023-상속증여-1820<br>(2024.4.8.)</td><td>사망 후 <b>재건축조합이 청산</b>하며 상속인에게 지급한 배당(원천징수된 배당소득)에 관한 질의에 같은 취지로 회신</td></tr>
<tr><td>서면인터넷방문상담4팀-701<br>(2004.5.19.)</td><td>잉여금 처분이 <b>확정된 날 현재 생존</b>하던 주주가 배당금을 받기 전에 사망하면 그 배당금은 <b>상속재산에 포함</b>, 확정 전에 사망했으면 포함하지 않음</td></tr>
<tr><td>재재산46014-77<br>(1999.12.21.)</td><td>배당기준일에 생존하던 주주가 배당 결의 전에 사망하고 상속개시 후 잉여금 처분이 확정되면 배당금은 상속세 과세가액에 포함하지 않고, 상속받은 <b>비상장주식을 평가할 때 부채에도 넣지 않음</b></td></tr>
</table></div>
<p class="small">※ 위 2024년 회신에 인용된 상증세 기본통칙 63-55…8은 같은 내용과 함께, <b>사망 전에 처분(매도)한 주식</b>에 대한 배당금이 사망 후에 지급되면 그 배당금은 상속재산에 포함한다고 정하고 있습니다.</p>

<h2>2. 시점별로 정리하면</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>상속세</th><th>소득세</th></tr>
<tr><td>사망 <b>전</b> 배당 결의 확정, 사망 전 수령</td><td>받은 돈이 예금 등으로 상속재산</td><td>돌아가신 분의 배당소득(준확정신고)</td></tr>
<tr><td>사망 <b>전</b> 배당 결의 확정, <b>미수령</b></td><td><b>받을 배당금이 상속재산</b></td><td>수입시기(결의일) 기준으로는 돌아가신 분의 소득</td></tr>
<tr><td>사망 <b>후</b> 배당 결의 확정</td><td><b>상속재산 아님</b>(주식 평가 시 부채로도 빼지 않음)</td><td><b>상속인의 배당소득</b></td></tr>
</table></div>
<p class="small">※ 소득세 칸은 배당소득 수입시기(잉여금 처분결의일) 규정에 따른 정리입니다. 돌아가신 분의 소득은 상속개시일이 속하는 달의 말일부터 6개월 안에 준확정신고합니다(<a href="/column/98-deceased-income-tax-return.html">칼럼 98</a>).</p>

<h2>3. 가상 사례로 보면</h2>
<p>아버지가 2월 10일에 돌아가시고, 아버지가 전부 가지고 있던 비상장회사가 3월 20일 주주총회에서 지난해 이익잉여금 <b>2억 원</b>을 배당하기로 결의했다면:</p>
<ul>
<li>배당금 2억 원은 <b>상속재산에 넣지 않습니다</b>. 대신 상속받은 주식은 배당을 빼지 않은 순자산가액으로 평가합니다.</li>
<li>2억 원은 주식을 상속받은 <b>상속인의 배당소득</b>입니다. 다른 이자·배당과 합쳐 연 2천만 원을 넘으면 금융소득 종합과세 대상입니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>).</li>
</ul>
<p class="small">※ 가상 사례입니다. 상속재산을 아직 나누지 않은 상태라면 배당금의 귀속(상속인별 몫)도 함께 정리해야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>주주총회 <b>의사록의 결의일</b>이 기준입니다. 배당기준일(사업연도 말)이나 실제 지급일이 아닙니다.</li>
<li>상속세를 마련하려고 사망 후 배당을 결의하는 경우, 배당은 상속재산에서 빠지지만 <b>상속인에게 소득세</b>가 생깁니다. 상속세와 소득세를 함께 비교해 결정하세요.</li>
<li>2027년부터 배당가산율(Gross-up)이 11%로 바뀌었습니다(<a href="/column/440-dividend-gross-up-rate-11-percent-2027.html">칼럼 440</a>).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 주주총회(이사회) <b>의사록</b> — 배당 결의일</li>
<li>☐ 사망일 기준 <b>주주명부</b></li>
<li>☐ 배당금 <b>지급 내역·원천징수영수증</b></li>
<li>☐ 회사 재무제표(비상장주식 평가용)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주총 의사록</td><td>결의일과 사망일 선후</td></tr>
<tr><td>재무제표</td><td>주식 평가·부채 반영 여부</td></tr>
<tr><td>원천징수영수증</td><td>배당소득 귀속자</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">돌아가신 뒤 결의된 배당금</div><div class="t">상속재산이<br>아니에요</div><div class="series">상속세 절세 series 28편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 고객님</div><div class="say">아버지 2월 사망, 회사가<br>3월 주총에서 2억 배당 결의.<br><span class="mk">상속재산인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">사망 후 결의라<br><span class="hl">상속인 배당소득</span>이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">배당금과 상속재산</div><div class="h1" style="margin-top:8px">결의일이 기준</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">사망 후 배당 결의<br><span style="color:#1f8a57">상속재산 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">사망 전 결의·미수령<br><span style="color:#c0392b">상속재산 포함</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">사망 후 결의분은<br><span style="color:#1b5fa8">상속인 배당소득</span></div></div>
</div>
{FT(3, True, '국세청 서면-2023-상속증여-2376, 서면4팀-701')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">사망 후 주총에서 결의한<br>지난해 이익 배당금도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">상속재산?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 사망 후 확정된 배당은<br><b style="font-weight:900">상속재산에 넣지 않아요</b></div>
{FT(4, True, '국세청 서면-2023-상속증여-1820')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">배당 결의 시점별</div><div class="h1" style="margin-top:8px">한눈에 정리</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">사망 전 결의·미수령</div><div class="amt" style="font-size:50px">상속재산</div></div>
 <div class="tile t-green"><div class="who">사망 후 결의</div><div class="amt" style="font-size:50px">상속재산 X</div></div>
 <div class="tile t-blue"><div class="who">사망 후 결의 소득</div><div class="amt" style="font-size:50px">상속인</div></div>
 <div class="tile t-blue"><div class="who">주식 평가 시 부채</div><div class="amt" style="font-size:50px">반영 X</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">기준은 주총 의사록의 결의일</div>
{FT(5, True, '재재산46014-77, 소득세법 시행령 제46조2호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2월 사망 → 3월 배당 결의 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">배당 2억 원은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>상속재산</small><b style="font-size:54px">X</b></div><div class="op">·</div><div class="bx"><small>상속인 소득</small><b style="font-size:54px">O</b></div></div>
<div class="total" style="top:610px"><small>상속인의 배당소득</small><b>2억 원</b><span>2천만 원 넘으면 금융소득 종합과세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">상속세·소득세<br><b style="color:#e0463c">함께 비교해 결정</b></div>
{FT(6, True, '소득세법 제17조, 시행령 제46조2호')}</div>""",
CTA('회사 주식을 상속받으셨다면,', '<span class="hl">배당 결의일</span>부터 확인하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
