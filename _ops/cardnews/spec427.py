import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 427
SLUG = 'regional-housing-association-before-2021-one-house-exemption'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '2021년 전에 지역주택조합에 가입하셨다면 — 사업계획승인이 난 뒤에도 지금 사시는 집은 1세대1주택 비과세를 받을 수 있습니다(국세청 2026.12. 해석)'
DESC = '국내에 1주택을 보유한 1세대가 2021년 1월 1일 전 「주택법」에 따른 지역주택조합에 가입하고 2021년 1월 1일 이후 사업계획승인을 받은 후 기존 주택을 양도하는 경우 「소득세법 시행령」 제154조제1항(1세대1주택 비과세)을 적용받을 수 있습니다(국세청 사전-2025-법규재산-0563, 서면-2026-부동산-1285). 주택과 분양권을 함께 가진 경우 비과세를 배제하는 소득세법 제89조제2항은 2021.1.1. 이후 취득한 분양권부터 적용합니다(법률 제17477호 부칙 제4조). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제89조②, 부칙(제17477호) 제4조, 시행령 제154조①, 국세청 서면-2026-부동산-1285'
TAGS = ['양도소득세', '지역주택조합', '1세대1주택', '비과세', '분양권', '부산세무사']
ALTS = ['지역주택조합 1세대1주택 비과세 (표지)', '지역주택조합 1세대1주택 비과세 (상담 질문)', '가입 시기별 판단 (목록)', '지역주택조합 O·X 퀴즈', '비과세 여부에 따른 세금 차이 (계산 예시)', '양도 전 확인할 것 (숫자 타일)', '지역주택조합 1세대1주택 비과세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산·울산·경남에도 <b>지역주택조합</b> 아파트를 기다리시는 분들이 많습니다. 그런데 조합 사업이 길어지면서 "조합원 지위가 있는데 지금 사는 집을 팔면 2주택이 되는 것 아니냐"는 걱정을 많이 하십니다. 국세청은 2026년 12월에도 <b>2021년 1월 1일 전에 가입한 조합원</b>이라면 사업계획승인이 난 뒤에도 기존 집을 <b>1세대1주택으로 비과세</b>받을 수 있다고 다시 확인했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주택과 <b>분양권</b>을 함께 가지면 주택 비과세를 배제하는 규정(소득세법 제89조②)은 <b>2021.1.1. 이후 취득한 분양권</b>부터 적용합니다(부칙 제4조).</li><li>국세청은 1주택자가 <b>2021.1.1. 전 지역주택조합에 가입</b>하고 2021.1.1. 이후 <b>사업계획승인</b>을 받은 뒤 기존 주택을 팔면 <b>1세대1주택 비과세</b>(시행령 제154조①)를 적용받을 수 있다고 회신했습니다.</li><li>보유 2년(취득 당시 조정대상지역이면 거주 2년), 양도가액 <b>12억 원 이하</b> 등 일반 비과세 요건은 그대로 갖추셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제89조제1항제3호·제2항, 법률 제17477호 부칙 제4조, 시행령 제154조①·제156조의3 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2014년에 산 아파트에 살고 있고, 2020년 2월에 지역주택조합에 가입했습니다. 2021년 10월 사업계획승인이 났고 새 아파트는 2028년 준공 예정인데, 지금 집을 팔면 비과세가 되나요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2026-부동산-1285<br>(부동산납세과-1930, 2026.12.2.)</td><td>위 사연과 같은 사실관계(2014년 A주택 취득 → 2020.2. 지역주택조합 가입 → 2021.10. 사업계획승인 → A주택 양도)에서, 기존 해석(사전-2025-법규재산-0563)을 참고하라고 회신</td></tr>
<tr><td>사전-2025-법규재산-0563<br>(법규과-1696, 2025.7.25.)</td><td>국내 1주택 보유 1세대가 <b>2021.1.1. 전</b> 지역주택조합에 가입하고 2021.1.1. 이후 사업계획승인을 받은 후 A주택을 양도하면 <b>시행령 제154조①(1세대1주택 비과세)</b>을 적용받을 수 있음</td></tr>
<tr><td>기획재정부 재산세제과-40<br>(2022.1.7.)</td><td>지역주택조합 조합원 지위는 <b>사업계획승인일 이후</b>에 한하여 시행령 제155조①2호의 "신규주택을 취득할 수 있는 권리"에 해당</td></tr>
<tr><td>기획재정부 재산세제과-1037<br>(2023.9.1.)</td><td>2021.1.1. 전 가입, 2021.1.1. 이후 사업계획승인을 받은 후 다른 주택(A)을 취득한 경우, A 취득일부터 1년 이상 지난 후 조합 주택(B)을 공급받고 그날부터 3년 이내에 A를 양도하면 1세대1주택으로 봄</td></tr>
</table></div>
<p class="small">※ 해석은 각 질의의 사실관계를 전제로 합니다. <b>2021.1.1. 이후</b> 조합에 가입하셨거나 조합원 지위를 사셨다면 분양권 규정(<a href="/column/106-presale-right-one-house-exemption.html">칼럼 106</a>) 적용 여부를 따로 검토해야 합니다.</p>

<h2>2. 비과세가 되느냐에 따라 이만큼 다릅니다 (가상 사례)</h2>
<p>2014년 <b>5억 원</b>에 산 아파트를 11년 보유 후 <b>9억 원</b>에 판 경우(필요경비 없음)입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>1세대1주택 비과세 적용</th><th>비과세가 안 된다면(일반세율 가정)</th></tr>
<tr><td>양도차익</td><td>4억 원</td><td>4억 원</td></tr>
<tr><td>장기보유 특별공제</td><td>-</td><td>22%(11년, 표1) 8,800만 원</td></tr>
<tr><td>과세표준</td><td>-</td><td>3억 950만 원</td></tr>
<tr><td>양도소득세</td><td><b>0원</b></td><td><b>9,786만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 양도가액 12억 원 이하로 고가주택이 아니라고 가정했습니다. 기본세율(소득세법 제55조①) 3억 원 초과 구간 9,406만 원 + 초과분 40%, 기본공제 250만 원 반영.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>조합 가입일</b>(계약금 납부로 조합원 지위를 얻은 날)과 <b>사업계획승인일</b>을 서류로 확인하세요.</li>
<li>기존 집의 <b>보유기간 2년</b>, 취득 당시 조정대상지역이었다면 <b>거주 2년</b> 요건을 따로 갖춰야 합니다(<a href="/column/01-one-house-exemption.html">칼럼 01</a>).</li>
<li>조합 주택이 완공된 뒤에는 <b>새 주택 + 기존 주택</b>의 2주택이 되므로, 그 전에 팔지 또는 일시적 2주택 특례(<a href="/column/04-temporary-two-house.html">칼럼 04</a>)를 쓸지 계획하세요.</li>
<li>세대원 중 다른 사람이 주택·분양권·조합원입주권을 가지고 있지 않은지도 확인하세요.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 지역주택조합 <b>가입계약서</b>와 계약금 <b>납부 영수증</b></li>
<li>☐ <b>사업계획승인</b> 고시일 자료</li>
<li>☐ 기존 주택의 <b>취득 계약서·등기부등본</b>, 거주 기간 확인용 주민등록초본</li>
<li>☐ 세대원 전체의 주택·분양권 보유 현황</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>조합 가입계약서·승인 고시</td><td>가입일(2021.1.1. 전후)과 승인일</td></tr>
<tr><td>기존 주택 서류</td><td>보유·거주기간, 양도가액 12억 원 기준</td></tr>
<tr><td>세대 주택 현황</td><td>1세대1주택 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffffff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2021년 전 지역주택조합 가입자</div><div class="t">지금 집 팔아도<br>비과세 됩니다</div><div class="series">양도세 절세 series 55편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 고객님</div><div class="say">2020년 지역주택조합 가입,<br>2021년 사업승인 났어요.<br><span class="mk">지금 집 팔면 2주택?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2021년 전 가입이면<br><span class="hl">1주택 비과세</span> 가능해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기준 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">조합 가입 시기로</div><div class="h1" style="margin-top:8px">먼저 확인</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2021.1.1. 전 가입<br><span style="color:#1f8a57">기존 집 1주택 비과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">2021.1.1. 이후 취득<br><span style="color:#c0392b">분양권 규정 따로 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">조합 주택 완공 후<br><span style="color:#1b5fa8">2주택 → 일시적 2주택</span></div></div>
</div>
{FT(3, True, '소득세법 제89조②, 부칙(제17477호) 제4조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2020년 가입 조합원,<br>사업승인이 나면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 2주택?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 국세청은 기존 집<br><b style="font-weight:900">1세대1주택 비과세 가능</b>하다고 봤어요</div>
{FT(4, True, '국세청 서면-2026-부동산-1285')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">5억에 사서 11년 뒤 9억에 판다면 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>비과세</small><b style="font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>과세라면</small><b style="font-size:54px">9,786만</b></div></div>
<div class="total" style="top:610px"><small>비과세로 아끼는 세금</small><b>약 9,786만 원</b><span>장특공 22%·기본공제 반영, 지방세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도가액 12억 이하<br><b style="color:#e0463c">보유 2년 필수</b></div>
{FT(5, True, '소득세법 제55조·제95조, 시행령 제154조①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">팔기 전에</div><div class="h1" style="margin-top:8px">숫자 확인</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">조합 가입일</div><div class="amt" style="font-size:50px">2021.1.1. 전</div></div>
 <div class="tile t-green"><div class="who">보유기간</div><div class="amt" style="font-size:54px">2년 이상</div></div>
 <div class="tile t-red"><div class="who">양도가액</div><div class="amt" style="font-size:54px">12억 이하</div></div>
 <div class="tile t-green"><div class="who">조정지역 취득</div><div class="amt" style="font-size:54px">거주 2년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">가입계약서·영수증을 꼭 보관하세요</div>
{FT(6, True, '소득세법 제89조①3호, 시행령 제154조①')}</div>""",
CTA('지역주택조합 조합원이시라면,', '<span class="hl">가입일</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
