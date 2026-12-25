import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 404
SLUG = 'crypto-income-tax-postponed-2029-confirmed'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '코인 과세, 2029년 1월로 2년 연기가 확정됐습니다 — 2026.12.22. 공포, 연 250만 원 넘는 이익에 20%는 그대로, 2028년 말 시가로 취득가액 인정, 손실은 3년간 이월공제 신설'
DESC = '2026.12.22. 공포된 개정 소득세법(제22151호)으로 가상자산 소득 과세 시행일이 2027.1.1.에서 2029.1.1.로 연기되었습니다. 2029.1.1. 이후 양도·대여분부터 기타소득으로 분리과세하며 (연 소득금액 − 250만 원) × 20%입니다(제64조의3②). 2029년 전부터 보유한 가상자산은 2028.12.31. 시가와 실제 취득가액 중 큰 금액을 취득가액으로 하고(제37조⑤), 신고된 가상자산결손금은 3년간 이월공제합니다(제46조의3, 2029년 이후 개시 과세기간 발생분). 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제21조①27호·제37조①3호·⑤·⑥·제46조의3·제64조의3②(2029.1.1. 시행), 법률 제17757호 부칙 제1조·제5조, 법률 제22151호 부칙 제7조'
TAGS = ['가상자산과세', '코인세금', '2029년시행', '세법개정', '기타소득', '부산세무사']
ALTS = ['코인 과세 2029년 연기 확정 (표지)', '코인 과세 2029년 연기 확정 (상담 질문)', '코인 과세 2029년 연기 확정 (과세 구조)', '코인 과세 2029년 연기 확정 (O·X 퀴즈)', '코인 과세 2029년 연기 확정 (세금 계산)', '코인 과세 2029년 연기 확정 (손실 이월공제)', '코인 과세 2029년 연기 확정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지난 11월 "코인 과세, 지금 법으로는 2027년부터, 국회는 2029년 유예 논의 중(확정 아님)"이라고 안내해 드렸습니다(<a href="/column/168-crypto-income-tax-2027.html">칼럼 168</a>). 2026년 12월 22일 개정 소득세법이 공포되어 <b>가상자산 과세 시행이 2029년 1월 1일로 2년 연기</b>되는 것이 <b>확정</b>되었습니다. 바뀐 내용을 다시 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>가상자산을 <b>2029.1.1. 이후</b> 팔거나(양도) 빌려주어(대여) 생긴 소득부터 <b>기타소득으로 분리과세</b>합니다. 2027·2028년 양도분은 과세되지 않습니다.</li><li>세금은 1년 소득금액에서 <b>250만 원을 뺀 금액의 20%</b>(지방소득세 별도)이고, 2029년 전부터 보유한 코인은 <b>2028.12.31. 시가</b>와 실제 취득가액 중 큰 금액이 취득가액입니다.</li><li>새로 생긴 규정으로, 신고된 <b>가상자산 손실(결손금)</b>은 <b>3년 안</b>의 가상자산 소득에서 빼 줍니다(2029년 이후 과세기간 발생분부터).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제21조제1항제27호·제37조·제46조의3·제64조의3제2항(2029.1.1. 시행), 법률 제17757호 부칙 제1조·제5조(2026.12.22. 개정), 법률 제22151호 부칙 제7조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"코인 세금이 2027년부터라고 해서 올해 안에 팔까 고민했는데, 결국 미뤄진 건가요? 그럼 언제 무엇을 준비해야 하나요?"</div>

<h2>1. 확정된 가상자산 과세 구조</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>시행 시기</td><td><b>2029.1.1. 이후</b> 양도·대여하는 분부터(종전 2027.1.1.)</td><td>법률 제17757호 부칙 제1조2호·제5조(2026.12.22. 개정)</td></tr>
<tr><td>과세 대상</td><td>가상자산을 양도·대여해 생긴 소득(기타소득)</td><td>제21조①27호</td></tr>
<tr><td>세액</td><td>(1년 가상자산 소득금액 − <b>250만 원</b>) × <b>20%</b></td><td>제64조의3②</td></tr>
<tr><td>필요경비</td><td>실제 취득가액 + 취득·양도·대여 부대비용</td><td>제37조①3호</td></tr>
<tr><td>기존 보유분 취득가액</td><td><b>2028.12.31. 당시 시가</b>와 실제 취득가액 중 큰 금액</td><td>제37조⑤</td></tr>
<tr><td>손실 이월공제(신설)</td><td>신고된 가상자산결손금을 <b>3년</b> 안의 가상자산 소득금액에서 공제</td><td>제46조의3</td></tr>
</table></div>
<p class="small">※ 2029.1.1. 이후 취득분 중 실제 취득가액을 확인하기 어려운 경우에는 총양도가액의 50% 이하에서 대통령령으로 정하는 비율을 필요경비로 할 수 있습니다(제37조⑥).</p>

<h2>2. 세금 계산 예시 (가상 사례)</h2>
<p>2025년에 <b>1,800만 원</b>에 산 코인이 2028.12.31. 시가 <b>2,200만 원</b>이고, 2029년에 <b>3,000만 원</b>에 판다고 가정합니다(부대비용 10만 원).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도가액</td><td>3,000만 원</td></tr>
<tr><td>취득가액(1,800만 원 vs 2028.12.31. 시가 2,200만 원 중 큰 금액)</td><td>2,200만 원</td></tr>
<tr><td>부대비용</td><td>10만 원</td></tr>
<tr><td>가상자산 소득금액</td><td>790만 원</td></tr>
<tr><td>250만 원 차감 후</td><td>540만 원</td></tr>
<tr><td><b>소득세(20%)</b></td><td><b>108만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 같은 코인을 2027·2028년에 판다면 가상자산 소득세는 없습니다.</p>

<h2>3. 손실 이월공제, 이렇게 씁니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>연도</th><th>가상자산 소득금액</th><th>처리</th></tr>
<tr><td>2029년</td><td>− 300만 원(손실)</td><td><b>5월에 신고</b>해 결손금 300만 원 확정</td></tr>
<tr><td>2030년</td><td>790만 원</td><td>790만 − 300만 = 490만 원 → (490만 − 250만) × 20% = <b>48만 원</b></td></tr>
</table></div>
<p class="small">※ 결손금은 <b>신고·결정·경정·수정신고·기한 후 신고</b>된 경우에만 이월공제합니다(제46조의3① 단서). 손실이 난 해에도 신고를 꼭 하셔야 다음 해에 공제받을 수 있습니다. 2029.1.1. 이후 개시하는 과세기간에 발생한 결손금부터 적용합니다(법률 제22151호 부칙 제7조).</p>

<h2>4. 지금부터 준비하실 것</h2>
<ul class="check">
<li>☐ 거래소별 <b>매수·매도 거래내역</b>을 계속 보관하세요(실제 취득가액 입증).</li>
<li>☐ 2029년 전부터 보유할 코인은 <b>2028.12.31. 시가</b>를 확인해 두세요.</li>
<li>☐ 2029년 이후 손실이 나면 <b>5월에 꼭 신고</b>하세요(이월공제 조건).</li>
<li>☐ 코인 상속·증여는 지금도 과세됩니다(<a href="/column/102-listed-stock-crypto-gift-valuation.html">칼럼 102</a>, <a href="/column/349-crypto-inheritance-gift-bulk-inquiry-2027.html">칼럼 349</a>).</li>
<li>☐ 해외 거래소 잔액은 <b>해외금융계좌 신고</b> 대상인지도 확인하세요(<a href="/column/241-overseas-financial-account-reporting.html">칼럼 241</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>거래소별 거래내역</td><td>취득가액·양도가액</td></tr>
<tr><td>보유 코인 목록·수량</td><td>2028.12.31. 시가 비교</td></tr>
<tr><td>해외 거래소·지갑 이동 내역</td><td>취득 경로</td></tr>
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
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2026.12.22. 공포로 확정</div><div class="t">코인 과세<br>2029년 1월부터</div><div class="series">세법 개정 series 35편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 고객님</div><div class="say">코인 세금 2027년부터라던데<br>결국 미뤄졌나요?<br><span class="mk">언제부터 내나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">2029년 1월</span> 양도분부터<br>확정됐어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">과세 구조 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">확정된 과세 구조</div><div class="h1" style="margin-top:8px">가상자산 소득세</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">2029.1.1. 이후<br><span style="color:#c0392b">양도·대여분부터</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">(소득 − 250만 원)<br><span style="color:#1b5fa8">× 20% 분리과세</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">기존 보유분 취득가액<br><span style="color:#1f8a57">2028.12.31. 시가와 비교</span></div></div>
</div>
{FT(3, True, '소득세법 제37조⑤·제64조의3②, 부칙')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년에 코인을 팔면<br>가상자산 소득세를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">내야 한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 시행이 연기되어<br><b style="font-weight:900">2029년 양도분부터</b> 과세돼요.</div>
{FT(4, True, '법률 제17757호 부칙 제5조(2026.12.22. 개정)')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1,800만 매수, 2028말 시가 2,200만, 3,000만 매도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>소득금액</small><b style="font-size:54px">790만</b></div><div class="op">−</div><div class="bx"><small>기본공제</small><b style="font-size:54px">250만</b></div></div>
<div class="total" style="top:610px"><small>소득세(20%)</small><b>108만 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">2027·2028년 매도는<br><b style="color:#2fa36b">과세 없음</b></div>
{FT(5, True, '소득세법 제37조·제64조의3②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">새로 생긴 규정</div><div class="h1" style="margin-top:8px">손실 이월공제</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">가상자산 손실<br><span style="color:#1b5fa8">3년간 이월공제</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">손실 난 해에도<br><span style="color:#1f8a57">신고해야 인정</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2029년 이후<br><span style="color:#c0392b">발생분부터</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">거래내역은 지금부터 보관하세요!</div>
{FT(6, True, '소득세법 제46조의3, 부칙 제7조')}</div>""",
CTA('코인 과세가 확정됐습니다,', '<span class="hl">2029년</span> 미리 준비!', '2026.12.25'),
]
