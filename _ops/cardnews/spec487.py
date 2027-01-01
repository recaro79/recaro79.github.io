import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 487
SERIES = '68'
SLUG = 'registered-only-no-activity-closed-then-restart-startup-reduction'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '사업자등록만 해 두고 실제로는 사업을 안 했다면, 폐업 후 다시 시작해도 창업중소기업 감면을 받을 수 있습니다 — 2026년 국세청 회신 정리'
DESC = '조세특례제한법 제6조⑩3호는 폐업 후 같은 종류의 사업을 다시 시작하면 창업으로 보지 않습니다. 그러나 국세청은 사업자등록 후 설비투자 등 사업 활동을 전혀 하지 않은 상태에서 폐업하고 같은 업종을 새로 시작하면 창업에 해당한다고 보았고(사전-2025-법규소득-1286, 2026.1.28.), 이런 개인사업자가 폐업 후 다른 지역에 법인을 새로 세운 경우도 창업감면 대상이 될 수 있다고 회신했습니다(사전-2026-법규법인-1202, 2026.10.29.). 해당 여부는 실질에 따른 사실판단입니다. 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 제6조①⑩, 국세청 사전-2025-법규소득-1286, 사전-2026-법규법인-1202, 사전-2023-법규소득-0346, 사전-2025-법규소득-0447'
TAGS = ['창업중소기업감면', '종합소득세', '법인세', '폐업', '사업자등록', '부산세무사']
ALTS = ['창업감면 재창업 (표지)', '등록만 한 사업자 문의 (상담 질문)', '폐업 후 같은 업종은 무조건 창업 아님 O·X 퀴즈', '창업으로 보지 않는 경우 (목록)', '핵심 포인트 (숫자 타일)', '사례 흐름 (예시)', '창업감면 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
창업을 준비하면서 <b>사업자등록부터 해 두었다가</b> 계획이 바뀌어 폐업하고, 몇 달 뒤 다시 사업을 시작하는 분이 많습니다. 이때 "폐업 후 같은 업종을 다시 하면 창업이 아니다"라는 규정 때문에 <b>창업중소기업 세액감면</b>을 못 받는 것은 아닌지 걱정하십니다. 국세청은 <b>실제 사업 활동이 없었다면</b> 창업으로 본다고 회신했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>폐업 후 <b>같은 종류의 사업을 다시 시작</b>하면 원칙적으로 창업으로 보지 않습니다(조특법 제6조⑩3호).</li><li>하지만 등록만 하고 <b>설비투자 등 사업 활동을 전혀 하지 않은</b> 상태에서 폐업했다면, 새로 시작한 사업은 <b>창업</b>에 해당합니다(사전-2025-법규소득-1286).</li><li>그런 개인사업자가 폐업 후 <b>다른 지역에 법인을 새로 세운</b> 경우도 감면 대상이 될 수 있습니다(사전-2026-법규법인-1202). 해당 여부는 <b>사실판단</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제6조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년 말 학원 사업자등록을 해 놓고 수강생도 강사도 없이 반년 만에 폐업했습니다. 이번에 서울에 법인을 세웠는데, 청년창업 감면을 받을 수 있을까요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>조특법 제6조①</td><td>2027.12.31.까지 정해진 업종으로 창업한 중소기업 등은 최초로 소득이 발생한 과세연도와 그 다음 4년간(5년간) 소득세·법인세 감면</td></tr>
<tr><td>조특법 제6조⑩</td><td>창업으로 보지 않는 경우: ① 합병·분할·현물출자·사업양수 등으로 종전 사업 승계 ② 개인사업을 <b>법인으로 전환</b> ③ <b>폐업 후 같은 종류의 사업을 다시 개시</b> ④ 사업 확장·업종 추가 등</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2025-법규소득-1286<br>(2026.1.28.)</td><td>새 사업의 사업자등록을 했으나 <b>설비투자 등 사업 활동을 전혀 하지 않은 상태에서 폐업</b>한 후 같은 업종의 사업을 새로 개시하면 제6조①의 <b>창업에 해당</b></td></tr>
<tr><td>사전-2026-법규법인-1202<br>(2026.10.29.)</td><td>개업부터 폐업까지 교습과정 개설·수강생 모집·강사 채용·광고·설비 취득 등 <b>실질적 사업활동이 전혀 없었던</b> 개인사업자가 폐업 후 <b>다른 지역에 신설한 법인</b>은 창업감면 대상이 될 것이나, 해당 여부는 사실판단</td></tr>
<tr><td>사전-2023-법규소득-0346<br>사전-2025-법규소득-0447</td><td>같은 취지. 종전 사업과의 연관성, 신설 사업장의 설립경위·운영실태 등을 감안해 <b>실질에 따라</b> 판단</td></tr>
</table></div>

<h2>3. 이렇게 나뉩니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>창업 여부</th></tr>
<tr><td>실제로 영업(매출·직원·설비)하다 폐업 → 같은 업종 재개업</td><td><b>창업 아님</b>(감면 X)</td></tr>
<tr><td>등록만 하고 사업 활동 전혀 없이 폐업 → 같은 업종 시작</td><td><b>창업 가능</b>(사실판단)</td></tr>
<tr><td>운영하던 개인사업을 법인으로 전환</td><td><b>창업 아님</b></td></tr>
</table></div>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>종전 사업자 기간에 <b>매출·매입, 직원, 광고, 설비</b>가 전혀 없었는지 증빙(부가세 신고서, 카드·통장 내역)으로 보여줄 수 있어야 합니다.</li>
<li>감면율은 2027년부터 <b>지역(지방우대권역)별</b>로 정해지는 구조로 바뀌어, 시행령에서 정하는 권역을 확인해야 합니다(<a href="/column/353-startup-sme-tax-reduction-regional-2027.html">칼럼 353</a>).</li>
<li>창업감면의 기본 요건은 <a href="/column/129-startup-sme-tax-reduction.html">칼럼 129</a>를 참고하세요.</li>
<li>애매하면 <b>사전답변(세법해석 사전답변)</b>을 신청해 확인하는 방법도 있습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 종전 사업자등록증·폐업사실증명</li>
<li>☐ 종전 기간 부가세 신고서(무실적 여부)</li>
<li>☐ 종전 기간 사업용 카드·통장 내역</li>
<li>☐ 새 사업장 설립 경위·임대차계약서</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>폐업사실증명</td><td>종전 사업 기간</td></tr>
<tr><td>부가세 신고 내역</td><td>실제 영업 여부</td></tr>
<tr><td>대표자 나이·병역</td><td>청년창업 여부</td></tr>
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
<div class="cv-txt"><div class="kick">등록만 하고 폐업했다면</div><div class="t">다시 시작해도<br>창업감면 가능</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 대표님</div><div class="say">등록만 하고 반년 만에<br>폐업, 이번에 법인 설립.<br><span class="mk">창업감면 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">사업 활동이 없었다면<br><span class="hl">될 수 있어요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">폐업 후 같은 업종은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건</span> 창업이<br>아니다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 사업 활동이 없었다면<br><b style="font-weight:900">창업으로 봐요</b></div>
{FT(3, True, '사전-2025-법규소득-1286')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">창업으로 보지 않아요</div><div class="h1" style="margin-top:8px">조특법 제6조⑩</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">사업 승계·양수<br>(자산 인수 포함)</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">개인사업<br>법인 전환</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">실제 영업 후 폐업<br>→ 같은 업종 재개</div></div>
</div>
{FT(4, True, '조특법 제6조⑩')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">판단 포인트</div><div class="h1" style="margin-top:8px">실제로 했나요?</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">매출·매입</div><div class="amt" style="font-size:50px">없었나</div></div>
 <div class="tile t-green"><div class="who">직원·강사</div><div class="amt" style="font-size:50px">없었나</div></div>
 <div class="tile t-orange"><div class="who">광고·홍보</div><div class="amt" style="font-size:50px">없었나</div></div>
 <div class="tile t-violet"><div class="who">설비 투자</div><div class="amt" style="font-size:50px">없었나</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">실질에 따른 사실판단이에요</div>
{FT(5, True, '사전-2026-법규법인-1202')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">국세청 회신 사례</div><div class="h1" style="font-size:62px;margin-top:6px">이렇게 흘러갔어요</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2025.12. 개인 학원 등록</small><b style="font-size:46px">활동 없음</b></div><div class="op">→</div><div class="bx"><small>2026.7. 폐업 후</small><b style="font-size:46px">법인 신설</b></div></div>
<div class="total" style="top:610px"><small>다른 지역 신설 법인</small><b>창업감면 대상 가능</b><span>사전-2026-법규법인-1202 (사실판단)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">무실적 증빙을<br><b style="color:#e0463c">꼭 남겨 두세요!</b></div>
{FT(6, True, '조특법 제6조')}</div>""",
CTA('다시 창업하신다면,', '<span class="hl">창업감면</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
