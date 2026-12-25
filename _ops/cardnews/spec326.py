import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 326
SLUG = 'business-car-depreciation-limit-7m-2027'
CAT = '법인세·종합소득세'
DATE = '2026-12-25'
TITLE = '2027년 1월부터 새로 사거나 빌리는 업무용승용차, 감가상각비 한도가 연 800만 원에서 700만 원으로 줄어듭니다 — 전기·수소차는 1,000만 원, 올해까지 산 차는 종전 800만 원 그대로(2026.12.22. 공포 개정 세법)'
DESC = '2026년 12월 22일 공포된 법인세법·소득세법 개정으로 업무용승용차 감가상각비(임차료 중 감가상각비 상당액 포함) 한도가 연 800만 원에서 700만 원으로 줄고, 전기자동차·수소전기자동차는 1,000만 원으로 정해졌습니다. 처분손실 이월 기준 금액도 같습니다(법인세법 제27조의2③④, 소득세법 제33조의2②③). 2027년 1월 1일 시행이며, 시행 전에 취득하거나 임차한 차량은 종전 규정(800만 원)을 따릅니다(법인세법 부칙 제7조, 소득세법 부칙 제19조). 2026-12-25 현행·공포 법령 기준.'
OGDESC = '법인세법 제27조의2·소득세법 제33조의2(2027.1.1. 시행), 법인세법 부칙 제7조·소득세법 부칙 제19조'
TAGS = ['업무용승용차', '감가상각비한도', '2027세법개정', '전기차', '법인차', '부산세무사']
ALTS = ['업무용승용차 한도 700만 원 (표지)', '업무용승용차 한도 700만 원 (상담 질문)', '업무용승용차 한도 700만 원 (달라지는 점)', '업무용승용차 한도 700만 원 (O·X 퀴즈)', '업무용승용차 한도 700만 원 (계산 예시)', '업무용승용차 한도 700만 원 (차 바꾸기 전)', '업무용승용차 한도 700만 원 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말에 회사 차를 바꾸실 계획이 있으신가요? <b>2026년 12월 22일 공포된 개정 세법</b>에 따라 <b>2027년 1월 1일 이후 새로 사거나 빌리는 업무용승용차</b>는 1년에 비용으로 넣을 수 있는 감가상각비 한도가 <b>800만 원에서 700만 원</b>으로 줄어듭니다. 반대로 <b>전기차·수소차</b>는 <b>1,000만 원</b>까지 인정됩니다. 법인과 개인사업자(복식부기의무자) 모두 해당합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>2027년 1월 1일 이후 취득·임차하는 업무용승용차의 감가상각비(리스·렌트료 중 감가상각비 상당액 포함) 연 한도: <b>일반 차량 700만 원</b>, <b>전기·수소차 1,000만 원</b>.</li><li><b>2026년 12월 31일까지 취득·임차한 차량</b>은 종전대로 <b>800만 원</b>입니다. 처분손실 이월 기준 금액도 같은 방식으로 바뀝니다.</li><li>부동산임대업이 주업인 소규모 법인 등은 종전처럼 <b>400만 원</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제27조의2③④⑤, 소득세법 제33조의2②③, 법률 제22148호 부칙 제1조·제7조, 법률 제22151호 부칙 제1조·제19조 / 2026-12-25 현행·공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"법인 차를 바꾸려고 하는데, 연말에 사는 게 나을까요, 1월에 사는 게 나을까요?"</div>

<h2>1. 무엇이 달라지나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026.12.31.까지 취득·임차</th><th>2027.1.1. 이후 취득·임차</th></tr>
<tr><td>일반 업무용승용차</td><td>연 800만 원</td><td><b>연 700만 원</b></td></tr>
<tr><td>전기자동차·수소전기자동차</td><td>연 800만 원</td><td><b>연 1,000만 원</b></td></tr>
<tr><td>처분손실(차량별) 이월 기준</td><td>800만 원 초과분 이월</td><td>700만 원(전기·수소 1,000만 원) 초과분 이월</td></tr>
<tr><td>부동산임대업 주업 법인 등</td><td colspan="2">400만 원(변동 없음)</td></tr>
</table></div>
<p class="small">※ 한도를 넘는 감가상각비는 사라지지 않고 다음 해 이후로 <b>이월</b>되어 비용이 됩니다. 사업연도(과세기간)가 1년 미만이거나 일부 기간만 보유·임차하면 월수로 나눠 계산합니다. 전기·수소차 여부는 「환경친화적 자동차의 개발 및 보급 촉진에 관한 법률」 기준입니다. 업무전용보험·운행기록부 등 기본 요건은 <a href="/column/82-corporate-business-car.html">칼럼 82</a>(법인)·<a href="/column/13-business-car-expense.html">칼럼 13</a>(개인)을 참고하세요.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>법인이 1억 원짜리 승용차를 사서 5년 정액법으로 상각하고(연 2,000만 원), 업무사용비율 100%라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>그해 비용 인정</th><th>다음 해로 이월</th></tr>
<tr><td>2026년 12월에 산 일반 차량</td><td>800만 원</td><td>1,200만 원</td></tr>
<tr><td>2027년 1월에 산 일반 차량</td><td>700만 원</td><td>1,300만 원</td></tr>
<tr><td>2027년 1월에 산 전기·수소차</td><td><b>1,000만 원</b></td><td>1,000만 원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 2026년 12월에 산 차는 그해 보유 월수(1개월)만큼만 상각·한도가 적용되므로 실제 첫해 금액은 더 작습니다. 위 표는 1년 전체 기준으로 비교한 것입니다.</p>

<h2>3. 차를 바꾸기 전에 확인하세요</h2>
<ul class="check">
<li>☐ <b>취득일·임차 개시일</b>이 2026년 12월 31일 이전인지, 2027년 1월 1일 이후인지 확인했다(계약서·출고일·등록일).</li>
<li>☐ 고가 차량이라면 일반 차와 <b>전기·수소차</b>의 한도 차이(700만 원 vs 1,000만 원)를 비교했다.</li>
<li>☐ 업무전용자동차보험 가입, <b>운행기록부</b> 작성 등 기본 요건을 갖췄다.</li>
<li>☐ 쓰던 차를 팔 때 생기는 처분손실은 차량별 한도를 넘는 부분이 이월된다는 점을 알고 있다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>차량 매매·리스·렌트 계약서</td><td>취득일·임차 개시일·금액</td></tr>
<tr><td>자동차등록증</td><td>차종(전기·수소 여부)</td></tr>
<tr><td>업무전용보험 증권·운행기록부</td><td>업무사용비율</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fd3ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 새로 사는 회사 차</div><div class="t">한도<br>800 → 700만</div><div class="series">법인세 절세 series 19편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 대표님</div><div class="say">회사 차 바꾸려는데<br><span class="mk">연말</span>이 나을까요,<br>1월이 나을까요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">1월부터는 한도가<br><span class="hl">700만 원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">달라지는 점 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1. 이후 취득·임차</div><div class="h1" style="margin-top:8px">연 감가상각비 한도</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">일반 승용차<br><span style="color:#1f8a57">700만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">전기·수소차<br><span style="color:#1b5fa8">1,000만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2026년까지 산 차<br><span style="color:#c0392b">종전 800만 원</span></div></div>
</div>
{FT(3, True, '법인세법 제27조의2③, 소득세법 제33조의2②')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">작년에 산 회사 차도<br>2027년부터는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">700만 원 한도?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년까지 <b style="font-weight:900">취득·임차한 차</b>는<br>종전대로 800만 원이에요.</div>
{FT(4, True, '법인세법 부칙 제7조, 소득세법 부칙 제19조')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1억 원 차, 연 상각 2,000만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">그해 비용은</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년 일반차</small><b style="color:#ff5c8a;font-size:58px">700만</b></div><div class="op">vs</div><div class="bx"><small>2027년 전기차</small><b style="color:#2fa36b;font-size:54px">1,000만</b></div></div>
<div class="total" style="top:610px"><small>한도 넘는 금액은</small><b>다음 해로 이월</b><span>사라지지 않고 나중에 비용 처리</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">취득일</b>이<br>한도를 정해요</div>
{FT(5, True, '법인세법 제27조의2③')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">차 바꾸기 전에</div><div class="h1" style="margin-top:8px">확인하세요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">취득·임차 개시일<br><span style="color:#1f8a57">12.31. vs 1.1.</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">차종<br><span style="color:#1b5fa8">전기·수소 여부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기본 요건<br><span style="color:#c0392b">업무전용보험·운행기록</span></div></div>
</div>
{FT(6, True, '법인세법 제27조의2, 소득세법 제33조의2')}</div>''',
CTA('회사 차 바꾸기 전에', '<span class="hl">취득일</span>부터 상의하세요!', '2026.12.25'),
]
