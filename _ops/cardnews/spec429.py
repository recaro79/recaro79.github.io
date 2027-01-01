import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 429
SLUG = 'clan-property-proceeds-distribution-gift-tax'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '종중 땅 보상금·매각대금을 종중원에게 나눠 주신다면 — 무상으로 받은 분배금은 종중원에게 증여세가 과세됩니다(대종중→소종중 분배도 마찬가지)'
DESC = '종중재산의 매각대금을 무상으로 종중원에게 분배하면 그 분배한 대금에 대하여 종중원에게 증여세가 과세됩니다(국세청 서면-2023-상속증여-1785, 2024.12.3.). 대종중 명의 재산의 보상금·매각대금을 소종중에 분배하는 경우에도 당초부터 소종중 소유 재산으로 확인되는 경우 외에는 증여세 과세대상입니다(서면-2023-상속증여-2937, 2024.4.16.). 종중은 증여재산공제 대상 친족이 아니어서 분배금 전액에 세율이 적용될 수 있습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제4조·제4조의2·제53조, 국세청 서면-2023-상속증여-1785·서면-2023-상속증여-2937'
TAGS = ['증여세', '종중', '토지보상금', '종중원분배', '문중', '부산세무사']
ALTS = ['종중 분배금 증여세 (표지)', '종중 분배금 증여세 (상담 질문)', '종중 분배금 O·X 퀴즈', '분배 유형별 판단 (목록)', '종중원 분배금 증여세 계산 예시', '숫자로 보는 종중 분배 (숫자 타일)', '종중 분배금 증여세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
선산이나 종중 땅이 수용되거나 팔리면 큰 보상금이 들어옵니다. 이때 "종중원들에게 조금씩 나눠 드리자"는 말이 자주 나오는데, 국세청은 종중이 매각대금을 <b>무상으로 종중원에게 나눠 주면 받은 종중원에게 증여세</b>가 과세된다고 일관되게 답하고 있습니다. 나누기 전에 꼭 알아 두실 내용을 정리했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>종중재산 매각대금을 <b>무상으로 종중원에게 분배</b>하면, 그 분배금에 대해 <b>종중원에게 증여세</b>가 과세됩니다(서면-2023-상속증여-1785).</li><li>대종중이 받은 보상금을 <b>소종중에 나눠 주는 것</b>도 증여세 대상입니다. 다만 <b>당초부터 소종중 소유</b> 재산의 보상금으로 확인되면 과세되지 않습니다(서면-2023-상속증여-2937).</li><li>종중은 배우자·직계존비속·친족이 아니어서 <b>증여재산공제(5천만 원 등)를 받기 어렵고</b>, 분배금 전액에 세율이 적용될 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제4조①1호·제4조의2①⑧·제53조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"우리 종중 선산이 도로 공사로 수용돼 보상금이 나왔습니다. 종중 회의에서 종중원 한 분당 3,000만 원씩 나눠 드리기로 했는데, 세금 문제가 없을까요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2023-상속증여-1785<br>(상속증여세과-628, 2024.12.3.)</td><td>종중 토지를 처분하고 그 매각대금을 종중원들에게 배분하려는 질의에, 종중재산의 매각대금을 <b>무상으로 종중원에게 분배</b>하는 경우 그 분배한 대금에 대하여 <b>종중원에게 증여세가 과세</b>된다는 기존 해석(서면-2016-상속증여-6000)을 참고하라고 회신</td></tr>
<tr><td>서면-2023-상속증여-2937<br>(상속증여세과-198, 2024.4.16.)</td><td>대문중이 받은 선산 수용 보상금 일부를 소문중에 배분하려는 질의에, 대종중 명의 부동산의 매각대금을 소종중에 분배하는 경우로서 <b>당초부터 소종중 소유인 재산의 매각대금</b>으로 확인되는 경우 이외에는 <b>증여세 과세대상</b>이라는 기존 해석을 참고하라고 회신</td></tr>
</table></div>
<p class="small">※ 법인격이 없는 종중은 「국세기본법」상 법인으로 보는 단체이면 비영리법인, 그 외에는 거주자 등으로 보아 상속세 및 증여세법을 적용합니다(상증법 제4조의2⑧). 종중 땅을 팔 때의 양도소득세·법인세는 <a href="/column/289-clan-land-sale-tax.html">칼럼 289</a>를 참고하세요.</p>

<h2>2. 분배 방식에 따라 이렇게 다릅니다</h2>
<div class="tbl"><table>
<tr><th>분배 방식</th><th>증여세</th></tr>
<tr><td>종중 재산 매각대금·보상금을 종중원에게 <b>무상 분배</b></td><td><b>과세</b> — 받은 종중원이 신고·납부</td></tr>
<tr><td>대종중 → 소종중 분배</td><td><b>과세</b> — 소종중이 납세의무</td></tr>
<tr><td>원래 <b>소종중(또는 종중원) 소유</b>였던 재산을 대종중 명의로 두었다가 돌려주는 경우</td><td><b>당초 소유가 확인되면 과세 안 됨</b> — 입증 자료가 핵심</td></tr>
</table></div>

<h2>3. 종중원 한 분이 받는 증여세 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>분배금(증여재산가액)</td><td>3,000만 원</td></tr>
<tr><td>증여재산공제</td><td>0원(종중은 공제 대상 친족이 아님)</td></tr>
<tr><td>산출세액(1억 원 이하 10%)</td><td>300만 원</td></tr>
<tr><td>신고세액공제 3%</td><td>9만 원</td></tr>
<tr><td>납부할 증여세</td><td><b>291만 원</b></td></tr>
</table></div>
<p>종중원 20분께 3,000만 원씩 나눠 드리면, 한 분에 291만 원씩 모두 <b>5,820만 원</b>의 증여세가 생기는 셈입니다. 분배일이 속하는 달의 말일부터 <b>3개월 안에</b> 각자 신고하셔야 신고세액공제를 받고 가산세를 피할 수 있습니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 증여세율(상증법 제56조→제26조), 증여재산공제(제53조), 신고세액공제 3%(제69조②)를 적용했습니다. 같은 종중에서 10년 안에 다시 받으면 합산될 수 있습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>분배 전에 <b>종중 규약·총회 회의록</b>에서 분배 근거와 명목을 확인하세요.</li>
<li>원래 종중원 개인이나 소종중 소유였다는 주장은 <b>등기 경위·과거 자료</b>로 입증해야 합니다. 말만으로는 인정받기 어렵습니다.</li>
<li>분배금 대신 종중이 <b>제사·묘역 관리 등 고유목적</b>에 쓰는 것은 종중원 개인에 대한 분배가 아닙니다.</li>
<li>증여세 신고기한(3개월)을 넘기면 가산세가 붙습니다(<a href="/column/25-gift-tax-deadline-return.html">칼럼 25</a>).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 종중 <b>규약</b>, 분배 결의 <b>총회 회의록</b></li>
<li>☐ 보상금·매각대금 <b>입금 내역</b>과 분배 명세(누구에게 얼마)</li>
<li>☐ 당초 소유를 주장할 경우 <b>등기 경위 자료</b>(명의신탁 사실 등)</li>
<li>☐ 종중원별 <b>증여세 신고</b> 준비(3개월 안)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>종중 규약·회의록</td><td>분배 근거, 종중의 성격</td></tr>
<tr><td>토지 등기부·보상 자료</td><td>소유 경위, 보상금 금액</td></tr>
<tr><td>분배 명세</td><td>종중원별 증여세 계산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">선산 보상금, 나누기 전에</div><div class="t">종중원 분배금도<br>증여세 대상입니다</div><div class="series">증여세 절세 series 24편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 종중 총무님</div><div class="say">선산 보상금으로<br>종중원께 3천만 원씩<br><span class="mk">나눠도 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">받는 분마다<br><span class="hl">증여세 신고</span>가 필요해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">퀴즈 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">같은 집안 종중이라<br>분배금에는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">세금이 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 무상 분배금은<br><b style="font-weight:900">종중원에게 증여세 과세</b></div>
{FT(3, True, '국세청 서면-2023-상속증여-1785')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">분배 방식별</div><div class="h1" style="margin-top:8px">증여세 판단</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">종중 → 종중원<br><span style="color:#c0392b">증여세 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">대종중 → 소종중<br><span style="color:#c0392b">증여세 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">원래 소종중 재산 환원<br><span style="color:#1f8a57">입증되면 과세 안 됨</span></div></div>
</div>
{FT(4, True, '국세청 서면-2023-상속증여-2937')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">종중원 1분이 3,000만 원을 받으면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>분배금</small><b style="font-size:54px">3,000만</b></div><div class="op">×</div><div class="bx"><small>세율</small><b style="font-size:54px">10%</b></div></div>
<div class="total" style="top:610px"><small>납부할 증여세</small><b>291만 원</b><span>공제 0원, 신고세액공제 3% 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">20분이면 합계<br><b style="color:#e0463c">5,820만 원</b></div>
{FT(5, True, '상증법 제26·53·56·69조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">숫자로 기억하세요</div><div class="h1" style="margin-top:8px">종중 분배금</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">증여재산공제</div><div class="amt" style="font-size:54px">0원</div></div>
 <div class="tile t-blue"><div class="who">1억 원 이하 세율</div><div class="amt" style="font-size:54px">10%</div></div>
 <div class="tile t-green"><div class="who">신고기한</div><div class="amt" style="font-size:54px">3개월</div></div>
 <div class="tile t-green"><div class="who">신고세액공제</div><div class="amt" style="font-size:54px">3%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">분배 전 회의록·규약부터 정리하세요</div>
{FT(6, True, '상증법 제53조·제68조·제69조')}</div>""",
CTA('종중 보상금을 나누신다면,', '<span class="hl">증여세</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
