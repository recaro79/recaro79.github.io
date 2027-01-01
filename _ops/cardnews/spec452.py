import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 452
SLUG = 'specific-corporation-deemed-gift-100m-threshold-aggregation'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '자녀가 주주인 회사에 주식을 증여하고 배당도 몰아주신다면 — 자녀 증여세 1억 원 기준은 거래 종류별로 따로 보고, 같은 종류 거래만 1년 안의 것을 합산합니다(국세청 2026년 회신)'
DESC = '특정법인(지배주주등 지분 30% 이상)과의 거래를 통한 이익의 증여의제는 지배주주등의 증여의제이익이 1억 원 이상인 경우에만 과세합니다(상속세 및 증여세법 시행령 제34조의5⑤). 이때 1억 원 기준은 같은 법 제45조의5제1항 각 호의 거래에 따른 이익별로 구분하고, 그 거래일부터 소급하여 1년 이내에 동일한 거래 등이 있으면 이익별로 합산하여 판단합니다(상증법 제43조②, 시행령 제32조의4 11호, 국세청 서면-2026-자본거래-2312, 서면-2025-자본거래-3489). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제43조②·제45조의5, 시행령 제32조의4 11호·제34조의5⑤, 국세청 서면-2026-자본거래-2312'
TAGS = ['증여세', '특정법인', '증여의제', '차등배당', '가족법인', '부산세무사']
ALTS = ['특정법인 1억 기준 (표지)', '특정법인 거래 (상담 질문)', '1억 판단 기준 (목록)', '종류 다른 거래 합산 O·X 퀴즈', '거래 종류별 판단 (숫자 타일)', '같은 종류 1년 합산 예시', '특정법인 1억 기준 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
자녀가 주주인 가족 회사(이른바 가족법인)에 부모님이 <b>재산을 증여</b>하거나 <b>배당을 몰아주면</b>(차등배당), 회사가 얻은 이익 중 자녀 지분만큼을 자녀가 증여받은 것으로 보는 규정이 있습니다(특정법인 거래 증여의제, 기본 내용은 <a href="/column/126-specific-corporation-deemed-gift.html">칼럼 126</a>). 이 증여세는 자녀 한 사람의 이익이 <b>1억 원 이상</b>일 때만 매기는데, "주식 증여와 차등배당을 같은 해에 하면 합쳐서 1억 원을 따지느냐"는 질문에 국세청이 2026년에 회신을 냈습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>특정법인 거래 증여의제는 지배주주등의 증여의제이익이 <b>1억 원 이상</b>인 경우에만 과세합니다(상증법 시행령 제34조의5⑤).</li><li>1억 원 기준은 <b>거래 종류(상증법 제45조의5① 각 호)별로 구분</b>해 판단합니다. 같은 종류의 거래가 <b>1년 안에</b> 또 있으면 그 종류끼리 합산합니다(상증법 제43조②, 시행령 제32조의4 11호).</li><li>국세청은 주식 증여와 차등배당을 함께 하는 질의에 이 기준을 그대로 회신했습니다(서면-2026-자본거래-2312).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제43조②·제45조의5, 시행령 제32조의4·제34조의5 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 운영하시는 회사 주식을 제가 주주인 가족법인에 증여하시고, 같은 해에 중간배당도 가족법인에 몰아서 주시려고 합니다. 각각 계산하면 제 몫이 1억 원이 안 되는데, 합치면 넘어요. 증여세가 나오나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제45조의5①</td><td>지배주주등 지분 <b>30% 이상</b>인 특정법인이 지배주주·특수관계인과 ① 재산·용역 <b>무상 제공</b>, ② 현저히 낮은 대가, ③ 현저히 높은 대가, ③의2 불균등 감자 등 <b>자본거래</b>, ④ 채무 면제·인수·변제 등의 거래를 하면, 특정법인의 이익 × 지분율을 지배주주등이 증여받은 것으로 봄</td></tr>
<tr><td>시행령 제34조의5②6호</td><td>③의2의 자본거래에 일부 주주가 배당을 포기하거나 <b>지분에 비례하지 않게 배당</b>받는 거래(차등배당) 포함</td></tr>
<tr><td>시행령 제34조의5⑤</td><td>증여의제이익이 <b>1억 원 이상</b>인 경우로 한정</td></tr>
<tr><td>상증법 제43조②, 시행령 제32조의4 11호</td><td>증여일부터 소급해 <b>1년 이내 동일한 거래</b>가 있으면 이익을 해당 이익별로 합산. 특정법인 거래 이익은 <b>같은 항 각 호의 거래에 따른 이익별로 구분</b></td></tr>
</table></div>

<h2>2. 국세청 회신</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2026-자본거래-2312<br>(2026.7.27.)</td><td>부친이 주식을 특정법인에 증여하고 중간배당을 그 법인에 차등배당할 계획으로, 각각 계산하면 주주별 이익이 1억 원 미만이나 합산하면 초과하는 사안 → 제45조의5① <b>각 호의 거래에 따른 이익별로 구분</b>하여, 1년 이내 <b>동일한 거래</b>가 있으면 이익별로 합산해 1억 원 이상인지 판단(서면-2025-자본거래-3489 참고)</td></tr>
<tr><td>서면-2022-자본거래-4934<br>(2022.12.29.)</td><td>같은 취지</td></tr>
</table></div>
<p class="small">※ 회신은 판단 기준을 제시한 것이며, 실제 과세 여부는 거래 유형 구분, 특정법인의 이익(법인세 상당액 차감) 계산, 지분율 등 사실관계에 따라 달라집니다. 차등배당을 받는 개인 주주에게는 초과배당 이익 증여(상증법 제41조의2) 등 다른 규정이 문제될 수 있으니 함께 검토하셔야 합니다.</p>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>거래(1년 안)</th><th>거래 종류</th><th>자녀 증여의제이익(가정)</th></tr>
<tr><td>3월: 주식 증여</td><td>① 무상 제공</td><td>8,000만 원</td></tr>
<tr><td>9월: 차등배당</td><td>③의2 자본거래</td><td>8,000만 원</td></tr>
<tr><td colspan="2"><b>판단</b></td><td>종류가 달라 <b>각각 1억 원 미만</b></td></tr>
<tr><td>5월·11월: 부동산 두 번 증여</td><td>① 무상 제공(같은 종류)</td><td>6,000만 + 6,000만 = <b>1억 2,000만 원</b> → 1억 원 이상</td></tr>
</table></div>
<p class="small">※ 가상 사례이며, 금액은 특정법인의 이익에서 법인세 상당액을 빼고 자녀 지분율을 곱한 뒤의 금액이라고 가정했습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>같은 종류 거래를 나눠 해도 <b>1년 안</b>이면 합산됩니다. 1억 원을 피하려고 쪼개는 것은 효과가 없습니다.</li>
<li>회사가 받은 재산에는 <b>법인세</b>(자산수증이익)가 먼저 붙습니다. 증여의제이익 계산 시 법인세 상당액을 차감합니다(시행령 제34조의5④).</li>
<li>차등배당은 배당을 받는 쪽·포기하는 쪽 모두 세금 문제가 생길 수 있으니 실행 전에 꼭 상담하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 특정법인 <b>주주명부</b>(지배주주등 지분율)</li>
<li>☐ 1년 안 <b>거래 목록</b>(증여·저가·고가·배당·채무면제 등)</li>
<li>☐ 증여 재산 <b>평가 자료</b>(비상장주식 평가 등)</li>
<li>☐ 특정법인의 법인세 계산 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부·정관</td><td>지분율·배당 규정</td></tr>
<tr><td>거래 계획서</td><td>거래 종류·시기</td></tr>
<tr><td>재무제표</td><td>법인세 상당액 계산</td></tr>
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
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">가족법인 증여의제 1억 원 기준</div><div class="t">거래 종류별로<br>따로 봐요</div><div class="series">증여세 절세 series 30편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 고객님</div><div class="say">가족법인에 주식 증여 +<br>차등배당, 각각은 1억 미만.<br><span class="mk">합치면 과세되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">거래 <span class="hl">종류별로</span><br>따로 판단해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">판단 기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">특정법인 증여의제</div><div class="h1" style="margin-top:8px">1억 원 판단법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">거래 종류(각 호)별로<br><span style="color:#1b5fa8">이익 구분</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">같은 종류 1년 안이면<br><span style="color:#c0392b">합산</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">자녀 몫 1억 이상일 때<br><span style="color:#1f8a57">증여세 과세</span></div></div>
</div>
{FT(3, True, '상증법 제43조②, 시행령 제32조의4·제34조의5⑤')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">주식 증여 이익과<br>차등배당 이익을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">합쳐서 1억을 본다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 거래 종류별로 구분하고<br><b style="font-weight:900">같은 종류만 1년 합산</b>해요</div>
{FT(4, True, '국세청 서면-2026-자본거래-2312')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">1년 안 거래 (가상, 자녀 몫)</div><div class="h1" style="margin-top:8px">종류별로 따로</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">주식 증여</div><div class="amt" style="font-size:54px">8천만</div></div>
 <div class="tile t-blue"><div class="who">차등배당</div><div class="amt" style="font-size:54px">8천만</div></div>
 <div class="tile t-green"><div class="who">각각 1억 미만</div><div class="amt" style="font-size:54px">과세 X</div></div>
 <div class="tile t-red"><div class="who">다른 규정</div><div class="amt" style="font-size:54px">따로 검토</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">법인세 상당액 차감 후 금액이라고 가정</div>
{FT(5, True, '상증법 시행령 제32조의4 11호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">같은 해 부동산 두 번 증여 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">같은 종류는 합산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>5월 증여</small><b style="font-size:54px">6천만</b></div><div class="op">+</div><div class="bx"><small>11월 증여</small><b style="font-size:54px">6천만</b></div></div>
<div class="total" style="top:610px"><small>자녀 증여의제이익</small><b>1억 2천만 원</b><span>1억 원 이상 → 증여세 과세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">쪼개도<br><b style="color:#e0463c">1년 안이면 합산</b></div>
{FT(6, True, '상속세 및 증여세법 제43조②')}</div>""",
CTA('가족법인과 거래하신다면,', '<span class="hl">실행 전에</span> 꼭 상담하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
