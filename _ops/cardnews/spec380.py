import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 380
SLUG = 'farm-rehabilitation-land-buyback-tax-refund'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '경영이 어려워 한국농어촌공사에 농지를 파셨다면 — 임차기간(7년, 최대 3년 연장) 안에 되사면 그때 낸 양도세를 돌려받습니다(경영회생 지원 농지 환매 과세특례)'
DESC = '조세특례제한법 제70조의2에 따라 농업인이 경영회생 지원 제도로 직접 경작하던 농지·농업용시설을 한국농어촌공사에 팔고 다시 빌려 농사지은 뒤 임차기간 안에 환매하면, 처음 팔 때 낸 양도소득세를 환급받을 수 있습니다(환급가산금 없음). 나중에 그 농지를 다시 팔 때는 처음 취득가액·취득일로 계산하고, 임차기간 경작 기간은 자경기간에 들어갑니다. 2026-12-25 현행 법령 기준.'
OGDESC = '조세특례제한법 제70조의2, 시행령 제67조의2, 한국농어촌공사 및 농지관리기금법 제24조의3, 시행령 제19조의5·제19조의6'
TAGS = ['경영회생지원', '농지환매', '한국농어촌공사', '양도세환급', '자경농지', '부산세무사']
ALTS = ['경영회생 지원 농지 환매 양도세 환급 (표지)', '경영회생 지원 농지 환매 양도세 환급 (상담 질문)', '경영회생 지원 농지 환매 양도세 환급 (흐름)', '경영회생 지원 농지 환매 양도세 환급 (O·X 퀴즈)', '경영회생 지원 농지 환매 양도세 환급 (환급 금액)', '경영회생 지원 농지 환매 양도세 환급 (다시 팔 때)', '경영회생 지원 농지 환매 양도세 환급 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
태풍·병충해나 빚 때문에 농사 경영이 갑자기 어려워지면, <b>한국농어촌공사</b>가 농지를 사 주고 그 농지를 다시 농업인에게 빌려주는 <b>"경영회생 지원 농지매입"</b> 제도를 이용하실 수 있습니다. 이때 농지를 판 것이므로 <b>양도소득세</b>를 먼저 내셔야 하는데, 형편이 나아져 <b>임차기간 안에 그 농지를 다시 사 오시면(환매)</b> 처음에 낸 양도세를 <b>돌려받을 수 있습니다</b>.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>농업인이 직접 경작(축산)하던 농지·농업용시설을 경영회생 지원으로 <b>한국농어촌공사에 팔고 다시 빌려 농사지은 뒤</b>, <b>임차기간 안에 환매</b>하면 그 양도로 <b>낸 양도세를 환급</b>받습니다.</li><li>임차기간은 <b>7년</b>이고, 경영회생이 어려우면 <b>3년 이내</b>에서 늘릴 수 있습니다. 환급에는 <b>환급가산금(이자)이 붙지 않습니다</b>.</li><li>환매한 농지를 나중에 다시 팔면 <b>공사에 팔기 전의 취득가액·취득일</b>로 계산하고, 빌려서 직접 경작한 기간도 <b>자경기간</b>에 넣어 8년 자경 감면을 판단합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제70조의2, 시행령 제67조의2, 한국농어촌공사 및 농지관리기금법 제24조의3, 같은 법 시행령 제19조의5·제19조의6 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"재작년 냉해로 빚이 늘어 한국농어촌공사에 논을 팔고 지금은 빌려서 농사짓고 있습니다. 그때 양도세를 6천만 원 넘게 냈는데, 내년에 논을 되사면 그 세금은 어떻게 되나요?"</div>

<h2>1. 환급 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>누가</td><td>「농지법」상 <b>농업인</b> (임차기간 중 사망하면 농업인이면서 직접 경작하는 <b>상속인</b>도 가능)</td><td>조특법 제70조의2①·⑤</td></tr>
<tr><td>무엇을</td><td>직접 경작하거나 직접 축산에 사용한 <b>농지와 그 농지에 딸린 농업용시설</b></td><td>조특법 제70조의2①</td></tr>
<tr><td>어떻게</td><td>경영회생 지원 제도로 <b>한국농어촌공사에 양도 → 임차해 직접 경작 → 임차기간 안에 환매</b></td><td>농어촌공사법 제24조의3①·③</td></tr>
<tr><td>임차기간</td><td><b>7년</b>, 경영회생이 어려운 사유가 있으면 <b>3년 이내</b> 연장</td><td>같은 법 시행령 제19조의5①·②</td></tr>
<tr><td>신청</td><td>환급신청서 + <b>공사에 판 매매계약서 사본·환매계약서 사본</b>을 납세지 관할 세무서에 제출</td><td>조특법 시행령 제67조의2①</td></tr>
</table></div>
<p class="small">※ 환급은 국세기본법 제51조(국세환급금)를 준용하되, <b>국세환급가산금은 붙지 않습니다</b>(시행령 제67조의2②). 농지 일부만 환매하면 <b>환매한 부분에 대해 낸 양도세만큼</b> 돌려받습니다(같은 조 ④). 환매는 원칙적으로 판 농지 <b>전부</b>를 신청해야 하고, 수용 등 특별한 사유가 있는 농지는 빼고 신청할 수 있습니다(농어촌공사법 시행령 제19조의6②·③).</p>

<h2>2. 환급 금액 (가상 사례)</h2>
<p>2012년에 <b>2억 원</b>에 산 논을, 경영위기로 2024년에 한국농어촌공사에 <b>5억 원</b>에 팔았다고 가정합니다(직접 경작 6년이라 8년 자경 감면 대상 아님, 필요경비 없음, 현행 세율 기준).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도차익</td><td>5억 − 2억 = 3억 원</td></tr>
<tr><td>장기보유특별공제(12년, 24%)</td><td>7,200만 원</td></tr>
<tr><td>과세표준</td><td>3억 − 7,200만 − 기본공제 250만 = 2억 2,550만 원</td></tr>
<tr><td>그때 낸 양도소득세</td><td>2억 2,550만 × 38% − 1,994만 = <b>6,575만 원</b></td></tr>
<tr><td>임차기간 안에 환매하면</td><td><b>6,575만 원 환급</b>(환급가산금 없음)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 양도소득분 지방소득세 환급은 지방세 규정에 따라 지방자치단체에 따로 확인하셔야 합니다.</p>

<h2>3. 환매한 농지를 나중에 다시 파실 때</h2>
<ul>
<li><b>취득가액</b>은 환매대금이 아니라 <b>공사에 팔기 전 처음 취득할 때의 취득가액</b>(사례에서는 2억 원)으로 합니다(조특법 제70조의2②1호).</li>
<li><b>취득시기</b>도 <b>처음 취득일</b>(사례에서는 2012년)로 봅니다(같은 항 2호). 그래서 장기보유특별공제 기간도 처음부터 셉니다.</li>
<li>공사에서 <b>빌려 직접 경작한 기간</b>은 본인이 직접 경작한 것으로 보아 <b>8년 자경농지 감면</b>(<a href="/column/26-farmland-8year-exemption.html">칼럼 26</a>)과 축사용지 감면을 판단합니다(시행령 제67조의2③). 사례처럼 6년 경작 + 임차 경작 3년이면 8년을 넘길 수 있습니다.</li>
<li>공사에 팔기 전 <b>영농자녀 증여세 감면</b>을 받은 농지라면 그 규정의 취득시기·필요경비를 따릅니다(조특법 제70조의2②, <a href="/column/21-farming-child-gift-relief.html">칼럼 21</a>).</li>
</ul>
<p class="small">※ 2027.1.1.부터 「한국농어촌공사 및 농지관리기금법」의 이름이 「한국농어촌공사법」으로 바뀌어 조문 표현만 달라집니다(조특법 2026.12.22. 개정 부칙). 제도 내용은 같습니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 공사와의 <b>매매계약서·임대차계약서·환매계약서</b>를 모두 보관하세요. 환급신청에 꼭 필요합니다.</li>
<li>☐ <b>임차기간 만료일</b>을 달력에 적어 두세요. 기간이 지나면 공사가 농지를 다른 사람에게 팔 수 있습니다(시행령 제19조의6⑦).</li>
<li>☐ 임차기간 동안 <b>직접 경작</b>하셔야 합니다. 농약·비료 구입 영수증, 농산물 판매 내역을 모아 두세요.</li>
<li>☐ 환매대금은 <b>분할 납입·미리 납입</b>도 가능합니다(시행령 제19조의6⑤·⑥). 공사 지사에 상담하세요.</li>
<li>☐ 환매 후 다시 팔 계획이라면, 자경기간 합산으로 <b>8년 자경 감면</b>이 되는지 먼저 계산해 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>공사 매매·임대차·환매계약서</td><td>양도일·임차기간·환매일·금액</td></tr>
<tr><td>당시 양도소득세 신고서·납부서</td><td>환급받을 세액</td></tr>
<tr><td>토지 등기부·처음 취득 계약서</td><td>원래 취득가액·취득일</td></tr>
<tr><td>농지원부(농업경영체 등록)·주민등록초본</td><td>경작기간·거주 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">농어촌공사에 판 농지, 되사면</div><div class="t">그때 낸 양도세<br>돌려받습니다</div><div class="series">양도세 절세 series 45편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 고객님</div><div class="say">빚 때문에 논을 공사에 팔고<br>빌려서 농사지어요.<br><span class="mk">되사면 세금은요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">임차기간 안 환매면<br><span class="hl">양도세 환급</span>돼요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">흐름 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">경영회생 지원 농지매입</div><div class="h1" style="margin-top:8px">이렇게 진행돼요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">공사에 농지 매도<br><span style="color:#c0392b">양도세 납부</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">다시 빌려 직접 경작<br><span style="color:#1b5fa8">7년(+3년 연장)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">임차기간 안 환매<br><span style="color:#1f8a57">양도세 환급 신청</span></div></div>
</div>
{FT(3, True, '조특법 제70조의2①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">환급받는 양도세에<br>이자(환급가산금)도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">붙는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 낸 세금만 돌려받고<br><b style="font-weight:900">환급가산금은 없습니다.</b></div>
{FT(4, True, '조특법 시행령 제67조의2②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2억 취득 → 공사에 5억 양도, 12년 보유 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">환급 금액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도차익</small><b style="font-size:54px">3억</b></div><div class="op">→</div><div class="bx"><small>과세표준</small><b style="font-size:54px">2.26억</b></div></div>
<div class="total" style="top:610px"><small>임차기간 안 환매 시 환급</small><b>6,575만 원</b><span>장기보유공제 24%·기본공제 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">일부만 환매하면<br><b style="color:#e0463c">그 부분 세액만 환급</b></div>
{FT(5, True, '조특법 시행령 제67조의2④')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">환매한 농지를</div><div class="h1" style="margin-top:8px">다시 팔 때</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">취득가액 = <span style="color:#1b5fa8">처음 산 값</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">취득일 = <span style="color:#1f8a57">처음 산 날</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">빌려 지은 기간도<br><span style="color:#c0392b">자경기간 포함</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">8년 자경 감면 가능성도 꼭 확인!</div>
{FT(6, True, '조특법 제70조의2②, 시행령 제67조의2③')}</div>""",
CTA('농지를 되사신다면,', '<span class="hl">양도세 환급</span> 신청!', '2026.12.25'),
]
