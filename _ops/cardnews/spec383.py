import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 383
SLUG = 'farm-fishery-tax-relief-permanent-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '농어민 세금 감면, 2027년부터 기한 없이 계속됩니다 — 축사용지·어업용 토지 양도세 감면 기한 삭제, 경영이양 농지 3년 경작 특례는 2027년 말까지, 영농조합·농업회사법인 면제·이월과세도 상시화'
DESC = '2026.12.22. 공포된 개정 조세특례제한법(2027.1.1. 시행)으로 축사용지(제69조의2)·어업용 토지등(제69조의3) 양도세 100% 감면의 2028.12.31. 기한이 삭제되고, 경영이양 직접지불보조금 대상 농지를 3년 이상 경작해 양도할 때의 자경농지 감면 기한은 2027.12.31.까지 연장되었습니다(제69조). 영농조합법인·농업회사법인의 법인세 면제, 조합원 배당 비과세, 농지 현물출자 이월과세의 2026.12.31. 기한도 삭제되었습니다(제66조·제68조). 2026-12-25 현행 법령 기준.'
OGDESC = '조세특례제한법 제66조·제68조·제69조·제69조의2·제69조의3(2026.12.22. 개정, 2027.1.1. 시행), 부칙 제14조'
TAGS = ['세법개정2027', '축사용지감면', '어업용토지', '자경농지', '영농조합법인', '부산세무사']
ALTS = ['농어민 감면 2027 개정 (표지)', '농어민 감면 2027 개정 (상담 질문)', '농어민 감면 2027 개정 (양도세 감면)', '농어민 감면 2027 개정 (O·X 퀴즈)', '농어민 감면 2027 개정 (기한 비교)', '농어민 감면 2027 개정 (농업법인)', '농어민 감면 2027 개정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
농어민 세금 감면은 대부분 <b>"○○년 12월 31일까지"</b>라는 기한(일몰)이 붙어 있어서, 기한이 다가오면 "올해 안에 팔아야 하나" 고민하시는 분이 많습니다. 2026년 12월 22일 공포된 개정 조세특례제한법(<b>2027.1.1. 시행</b>)으로 여러 농어민 감면의 <b>기한이 아예 삭제</b>되거나 <b>연장</b>되었습니다. 한눈에 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>8년 이상 직접 축산에 쓴 <b>축사용지</b>(폐업 양도)와 8년 이상 직접 어업에 쓴 <b>어업용 토지등</b>의 양도세 100% 감면은 <b>2028.12.31. 기한이 삭제</b>되어 계속 적용됩니다.</li><li><b>경영이양 직접지불보조금</b> 대상 농지를 한국농어촌공사·농업법인에 팔 때 <b>3년 이상 경작</b>으로 받는 자경농지 감면은 <b>2027.12.31.</b>까지 1년 연장됩니다.</li><li><b>영농조합법인·농업회사법인</b>의 법인세 면제, 조합원·출자자 배당 비과세, <b>농지 현물출자 이월과세</b>의 2026.12.31. 기한도 삭제됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제66조·제68조·제69조·제69조의2·제69조의3, 2026.12.22. 개정·2027.1.1. 시행 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"한우 축사를 정리하려는데 감면이 2028년까지라고 들었습니다. 그 전에 서둘러 팔아야 할까요?"</div>

<h2>1. 무엇이 바뀌나요?</h2>
<div class="tbl"><table>
<tr><th>감면</th><th>현행(2026.12.31.까지)</th><th>2027.1.1. 이후</th><th>근거</th></tr>
<tr><td>축사용지 양도세 100% 감면(8년 축산, 폐업 양도)</td><td>2028.12.31.까지 양도</td><td><b>기한 삭제</b></td><td>조특법 제69조의2①</td></tr>
<tr><td>어업용 토지등 양도세 100% 감면(8년 어업)</td><td>2028.12.31.까지 양도</td><td><b>기한 삭제</b></td><td>조특법 제69조의3①</td></tr>
<tr><td>자경농지 감면 중 경영이양 보조금 대상 농지 <b>3년 경작</b> 특례</td><td>2026.12.31.까지 양도</td><td><b>2027.12.31.</b>까지 양도</td><td>조특법 제69조①</td></tr>
<tr><td>영농조합법인 법인세 면제·조합원 배당 비과세·5% 분리과세</td><td>2026.12.31.까지</td><td><b>기한 삭제</b> + 준조합원 배당 비과세 신설</td><td>조특법 제66조①~④</td></tr>
<tr><td>농업회사법인 법인세 면제·감면, 출자자 배당 비과세</td><td>2026.12.31.까지</td><td><b>기한 삭제</b></td><td>조특법 제68조①④</td></tr>
<tr><td>농지 등 현물출자 양도세 이월과세</td><td>2026.12.31. 이전 출자</td><td><b>기한 삭제</b></td><td>조특법 제66조⑦, 제68조③</td></tr>
</table></div>
<p class="small">※ 8년 자경농지 감면 자체(<a href="/column/26-farmland-8year-exemption.html">칼럼 26</a>)에는 원래 기한이 없습니다. 감면 요건(거주·직접 경작 기간, 주거지역 편입 등), 연간·5년 감면 종합한도는 그대로입니다. 영농조합법인 준조합원 배당 규정은 2027.1.1. 이후 출자하는 경우부터 적용됩니다(부칙 제14조).</p>

<h2>2. 감면별 자세한 글</h2>
<ul>
<li>축사용지 감면 요건·한도: <a href="/column/225-livestock-barn-land-transfer-tax-exemption.html">칼럼 225</a></li>
<li>육상 양식장 등 어업용 토지 감면: <a href="/column/228-aquaculture-land-transfer-tax-exemption.html">칼럼 228</a></li>
<li>8년 자경농지 감면: <a href="/column/26-farmland-8year-exemption.html">칼럼 26</a></li>
<li>농지를 농업법인에 현물출자할 때 이월과세: <a href="/column/382-farmland-in-kind-contribution-farming-corporation-carryover.html">칼럼 382</a></li>
<li>경영위기로 한국농어촌공사에 판 농지를 되살 때 양도세 환급: <a href="/column/380-farm-rehabilitation-land-buyback-tax-refund.html">칼럼 380</a></li>
</ul>

<h2>3. 이렇게 판단하세요</h2>
<ul class="check">
<li>☐ 축사·양식장 정리를 <b>기한 때문에 서두르실 필요는 없어졌습니다</b>. 다만 8년 요건, 거주 요건, 주거지역 편입 여부는 매번 확인하세요.</li>
<li>☐ 경영이양 보조금 대상 농지를 <b>3년~8년 미만</b> 경작하셨다면 <b>2027년 12월 31일</b>까지 양도해야 감면받습니다.</li>
<li>☐ 감면에는 <b>연간·5년 종합한도</b>가 있으니 여러 필지를 파실 때는 연도를 나누는 것이 유리할 수 있습니다(<a href="/column/162-capital-gains-reduction-overall-limit.html">칼럼 162</a>).</li>
<li>☐ 이 글의 조세특례제한법 제66조~제70조 농어민 감면은 감면세액에 붙는 <b>농어촌특별세가 비과세</b>됩니다(농어촌특별세법 제4조제2호, 시행령 제4조①1호 / <a href="/column/179-rural-special-tax-on-reduction.html">칼럼 179</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지·건물 등기부, 토지이용계획확인원</td><td>취득일·용도지역</td></tr>
<tr><td>농지원부·축산업 등록증·어업 허가(신고) 서류</td><td>직접 경작·축산·어업 기간</td></tr>
<tr><td>주민등록초본</td><td>거주 요건</td></tr>
<tr><td>경영이양 보조금 지급 결정 서류</td><td>3년 경작 특례 대상 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d4f5c4;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년부터 농어민 감면</div><div class="t">기한 없이<br>계속됩니다</div><div class="series">세법 개정 series 31편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">축사 감면이 2028년까지래요.<br>그 전에 서둘러<br><span class="mk">팔아야 할까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">개정으로<br><span class="hl">기한이 삭제</span>됐어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀐 점 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">양도세 100% 감면</div><div class="h1" style="margin-top:8px">기한 삭제</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">축사용지(8년 축산)<br><span style="color:#c0392b">폐업 양도 → 상시</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">어업용 토지(8년 어업)<br><span style="color:#1b5fa8">양도 → 상시</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">요건·종합한도는<br><span style="color:#1f8a57">그대로</span></div></div>
</div>
{FT(3, True, '조특법 제69조의2①·제69조의3①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">경영이양 농지<br>3년 경작 특례도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">기한이 없어졌다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 삭제가 아니라<br><b style="font-weight:900">2027년 12월 31일까지 1년 연장</b>이에요.</div>
{FT(4, True, '조특법 제69조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">경영이양 보조금 대상 농지 3년 경작 특례</div><div class="h1" style="font-size:62px;margin-top:6px">양도 기한</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>현행</small><b style="font-size:50px">2026.12.31</b></div><div class="op">→</div><div class="bx"><small>개정</small><b style="color:#e0463c;font-size:50px">2027.12.31</b></div></div>
<div class="total" style="top:610px"><small>농업법인·농어촌공사에 양도 시</small><b>1년 연장</b><span>8년 자경 감면은 원래 기한 없음</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">3~8년 경작하셨다면<br><b style="color:#e0463c">2027년 안에 양도</b></div>
{FT(5, True, '조특법 제69조①, 2026.12.22. 개정')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">영농조합·농업회사법인</div><div class="h1" style="margin-top:8px">함께 상시화</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">법인세 면제·감면<br><span style="color:#1b5fa8">기한 삭제</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">조합원 배당 비과세<br><span style="color:#1f8a57">+ 준조합원 신설</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">농지 현물출자<br><span style="color:#c0392b">이월과세 기한 삭제</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">2027년 1월 1일 시행!</div>
{FT(6, True, '조특법 제66조·제68조')}</div>""",
CTA('농어민 감면, 서두르기 전에', '<span class="hl">요건</span> 먼저 확인!', '2026.12.25'),
]
