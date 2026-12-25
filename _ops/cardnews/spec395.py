import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 395
SLUG = 'nonresident-real-estate-sale-withholding'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '해외에 사시는 분이 국내 부동산을 법인에 파신다면 — 사는 법인이 대금에서 10%(취득가액이 확인되면 양도차익 20%와 중 적은 금액)를 원천징수합니다, 양도세 신고는 거주자와 같은 방법으로'
DESC = '소득세법 제156조제1항제5호에 따라 비거주자에게 국내 부동산 양도대금을 지급하는 법인 등은 지급금액의 10%를, 취득가액과 양도비용이 확인되면 지급금액의 10%와 양도차익의 20% 중 적은 금액을 원천징수합니다(개인 매수자는 제외). 비거주자가 미리 세금을 냈거나 비과세·과세미달을 증명하면 원천징수하지 않으며(같은 조 제15항), 경매·공매는 배당·배분하는 자가 원천징수합니다(같은 조 제9항). 비거주자의 국내 부동산 양도소득은 거주자와 같은 방법으로 분류과세합니다(제121조제2항). 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제119조제9호·제121조제2항·제156조제1항제5호·제9항·제15항'
TAGS = ['비거주자', '해외거주', '부동산양도', '원천징수', '양도소득세', '부산세무사']
ALTS = ['비거주자 부동산 양도 원천징수 (표지)', '비거주자 부동산 양도 원천징수 (상담 질문)', '비거주자 부동산 양도 원천징수 (원천징수 방법)', '비거주자 부동산 양도 원천징수 (O·X 퀴즈)', '비거주자 부동산 양도 원천징수 (계산 예시)', '비거주자 부동산 양도 원천징수 (원천징수 안 하는 경우)', '비거주자 부동산 양도 원천징수 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
미국·캐나다 등 해외에 사시는 분(비거주자)이 국내에 남겨 둔 상가나 땅을 파시는 경우가 있습니다. 사는 쪽이 <b>법인</b>이면 대금을 줄 때 <b>세금을 먼저 떼고(원천징수)</b> 나머지만 보내야 합니다. 파는 분도 해외에 사신다고 신고 의무가 사라지는 것이 아니라, <b>거주자와 같은 방법</b>으로 양도소득세를 계산해 신고하셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>비거주자에게 국내 부동산 대금을 주는 <b>법인 등</b>은 <b>대금의 10%</b>를 원천징수합니다. 취득가액·양도비용이 확인되면 <b>대금의 10%와 양도차익의 20% 중 적은 금액</b>입니다(매수자가 개인이면 제외).</li><li>비거주자가 <b>미리 양도세를 냈거나</b> 비과세·과세미달임을 증명하면 원천징수하지 않습니다. <b>경매·공매</b>는 배당·배분하는 쪽이 원천징수합니다.</li><li>비거주자의 국내 부동산 양도소득은 <b>거주자와 같은 방법으로 분류과세</b>하므로, 원천징수와 별개로 신고·정산이 필요합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제119조제9호·제121조제2항·제156조제1항제5호·제9항·제15항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"미국에 사시는 아버지가 부산 상가를 한 법인에 5억 원에 파시기로 했습니다. 법인이 대금에서 세금을 떼고 준다고 하는데, 얼마를 떼는 건가요? 아버지가 한국에 와서 따로 신고도 해야 하나요?"</div>

<h2>1. 원천징수, 이렇게 합니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>원천징수의무자</td><td>비거주자에게 국내원천 부동산등양도소득을 <b>지급하는 자</b>(지급하는 <b>거주자·비거주자는 제외</b> → 주로 <b>법인</b>)</td><td>소득세법 제156조① 본문</td></tr>
<tr><td>원칙</td><td>지급금액(양도대금)의 <b>10%</b></td><td>제156조①5호 본문</td></tr>
<tr><td>취득가액·양도비용이 확인될 때</td><td>지급금액의 <b>10%</b>와 양도차익의 <b>20%</b> 중 <b>적은 금액</b></td><td>제156조①5호 단서</td></tr>
<tr><td>경매·공매</td><td>경매대금을 배당하거나 공매대금을 배분하는 자가 실제 지급액 범위에서 원천징수</td><td>제156조⑨</td></tr>
</table></div>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>사연처럼 비거주자인 아버지가 <b>3억 원</b>에 산 상가를 법인에 <b>5억 원</b>에 판다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>취득가액을 확인하지 못하면(대금의 10%)</td><td>5,000만 원</td></tr>
<tr><td>취득가액이 확인되면 ① 대금의 10%</td><td>5,000만 원</td></tr>
<tr><td>② 양도차익(2억 원)의 20%</td><td>4,000만 원</td></tr>
<tr><td>원천징수할 금액(①·② 중 적은 금액)</td><td><b>4,000만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세는 별도입니다. 원천징수는 <b>미리 떼는 세금</b>일 뿐이므로, 실제 양도소득세는 거주자와 같은 방법(분류과세)으로 계산해 신고하고 원천징수된 세액을 빼서 정산합니다.</p>

<h2>3. 원천징수를 하지 않는 경우</h2>
<ul>
<li>비거주자가 그 양도소득에 대한 소득세를 <b>미리 납부</b>한 경우</li>
<li>그 소득이 <b>비과세</b>이거나 <b>과세미달</b>임을 증명하는 경우</li>
</ul>
<p class="small">(소득세법 제156조⑮, 구체적인 증명 방법은 시행령) 미리 신고·납부했다면 매수 법인에 그 사실을 증명하는 서류를 주어야 이중으로 떼이지 않습니다.</p>

<h2>4. 꼭 알아 두실 점</h2>
<ul>
<li>비거주자는 국내 주택을 팔아도 <b>1세대1주택 비과세</b>와 1주택 장기보유특별공제 우대(최대 80%)를 받을 수 없습니다(<a href="/column/117-emigration-house-exemption.html">칼럼 117</a>).</li>
<li>해외 이주 전이라면 <b>출국일부터 2년 안</b>에 파는 등 비과세 특례를 먼저 검토하세요.</li>
<li>해외에 계시면 국내에서 신고·납부를 대신할 <b>납세관리인</b>을 정해 두시면 편합니다.</li>
<li>사는 법인은 원천징수를 빠뜨리면 원천징수 불이행 가산세를 부담할 수 있으니, 계약 전에 <b>세금 공제 금액</b>을 합의해 두세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서(매수자 법인 여부)</td><td>원천징수의무자</td></tr>
<tr><td>취득 계약서·필요경비 증빙</td><td>양도차익 20% 적용 가능 여부</td></tr>
<tr><td>해외 거주 증빙(영주권·체류 기록)</td><td>비거주자 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">해외 거주자가 국내 부동산을 팔면</div><div class="t">사는 법인이<br>세금을 먼저 뗍니다</div><div class="series">양도세 절세 series 49편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">신○○ 고객님</div><div class="say">미국 사는 아버지가<br>상가를 법인에 팔아요.<br><span class="mk">얼마를 떼나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">대금 10% 또는<br><span class="hl">차익 20%</span> 중 적은 금액</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">원천징수 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">비거주자 부동산 양도</div><div class="h1" style="margin-top:8px">원천징수 방법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">사는 쪽이 법인 등<br><span style="color:#1b5fa8">(개인 매수자 제외)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">원칙<br><span style="color:#c0392b">대금의 10%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">취득가액 확인 시<br><span style="color:#1f8a57">차익 20%와 중 적은 금액</span></div></div>
</div>
{FT(3, True, '소득세법 제156조①5호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">법인이 원천징수했으면<br>파는 사람은 신고할<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">필요가 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 거주자와 같은 방법으로<br><b style="font-weight:900">신고해 정산</b>해야 해요.</div>
{FT(4, True, '소득세법 제121조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3억 취득 → 법인에 5억 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">원천징수액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>대금 10%</small><b style="font-size:54px">5,000만</b></div><div class="op">vs</div><div class="bx"><small>차익 20%</small><b style="font-size:54px">4,000만</b></div></div>
<div class="total" style="top:610px"><small>원천징수할 금액(적은 금액)</small><b>4,000만 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">취득가액 증빙이 없으면<br><b style="color:#e0463c">5,000만 원</b></div>
{FT(5, True, '소득세법 제156조①5호 단서')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이럴 때는</div><div class="h1" style="margin-top:8px">원천징수 안 해요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">양도세를<br><span style="color:#1b5fa8">미리 납부</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">비과세·과세미달<br><span style="color:#1f8a57">증명</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">증명 서류를<br><span style="color:#c0392b">매수 법인에 제출</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">비거주자는 1주택 비과세 불가!</div>
{FT(6, True, '소득세법 제156조⑮')}</div>""",
CTA('해외에서 국내 부동산 파신다면,', '<span class="hl">원천징수·신고</span> 확인!', '2026.12.25'),
]
