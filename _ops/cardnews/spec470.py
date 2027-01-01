import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 470
SERIES = '68'
SLUG = 'successor-member-settlement-refund-proportional-rate-capital-gains'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '재건축·재개발 입주권을 사서 들어가셨는데 비례율이 올라 청산금을 받으셨다면 — 받은 청산금은 양도소득세 신고 대상이고, 1세대1주택 비과세는 적용되지 않습니다'
DESC = '재건축·재개발 정비사업의 비례율 변경으로 권리가액이 바뀌어 승계조합원이 조합에서 청산금을 받으면, 받은 청산금을 양도가액으로, 조합원입주권 취득 때 환급 예정 청산금의 대가로 매도자에게 지급한 금액을 취득가액으로 하여 양도차익을 계산합니다. 보유기간은 조합원입주권 취득일부터 소유권 이전고시일의 다음 날까지로 하여 세율과 장기보유특별공제 표1을 적용하고, 1세대1주택 비과세는 적용되지 않습니다(국세청 사전-2026-법규재산-1043, 2026.12.21., 사전-2025-법규재산-1188·0224·0149, 사전-2026-법규재산-0102, 2026.12.29.). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제88조·제89조·제95조②·제97조·제100조②·제104조①, 국세청 사전-2026-법규재산-1043·0102, 사전-2025-법규재산-1188·0224·0149'
TAGS = ['양도소득세', '재건축', '재개발', '승계조합원', '청산금', '비례율', '부산세무사']
ALTS = ['승계조합원 청산금 양도세 (표지)', '청산금 수령 문의 (상담 질문)', '청산금도 비과세 O·X 퀴즈', '양도차익 계산 (목록)', '청산금 과세 핵심 (숫자 타일)', '청산금 세액 예시 (계산 예시)', '재건축 청산금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
재건축·재개발 아파트가 다 지어진 뒤 사업비가 정산되면서 <b>비례율</b>이 오르면, 조합원의 권리가액이 커져 조합에서 <b>청산금을 돌려받는</b> 경우가 있습니다. 원조합원이 아니라 <b>입주권을 사서 들어간 승계조합원</b>이 이 청산금을 받으면 세금이 어떻게 되는지, 2026년 12월 국세청이 잇따라 답을 내놓았습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>승계조합원이 받은 청산금은 <b>양도소득세 신고 대상</b>입니다. 받은 청산금이 <b>양도가액</b>, 입주권을 살 때 그 환급 예정 청산금의 대가로 매도자에게 준 금액이 <b>취득가액</b>입니다.</li><li>보유기간은 <b>입주권 취득일부터 소유권 이전고시일 다음 날까지</b>이며, 장기보유특별공제는 <b>표1(최대 30%)</b>을 적용합니다.</li><li>이 청산금에는 <b>1세대1주택 비과세가 적용되지 않습니다</b>(국세청 사전-2026-법규재산-1043, 사전-2025-법규재산-1188 등).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조·제89조·제95조·제97조·제100조·제104조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2019년에 재건축 입주권을 샀는데, 그때 가격에 '나중에 돌려받을 청산금'이 포함돼 있었습니다. 작년에 준공 후 비례율이 올라 조합에서 청산금을 더 많이 받았어요. 1주택자라 세금은 없겠죠?"</div>

<h2>1. 관련 법은 이렇습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제88조1호·9호</td><td>양도는 자산을 유상으로 사실상 이전하는 것. 조합원입주권에는 조합원에게서 취득한 것(승계조합원)도 포함</td></tr>
<tr><td>소득세법 제89조①3호, 시행령 제154조①</td><td>1세대1주택 비과세는 양도일 현재 1주택을 2년 이상 보유하는 등 요건을 갖춘 <b>주택</b>의 양도에 적용</td></tr>
<tr><td>소득세법 제95조②</td><td>장기보유특별공제 표1: 보유 3년 이상 6%부터 15년 이상 30%까지</td></tr>
<tr><td>소득세법 제97조, 제100조②</td><td>취득가액은 취득에 든 실지거래가액. 공통으로 든 취득가액·양도비용은 <b>해당 자산의 가액에 비례해 안분</b></td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2026-법규재산-1043<br>(2026.12.21.)</td><td>재건축 비례율 변경으로 승계조합원이 조합에서 받은 청산금: <b>받은 청산금 = 양도가액</b>, 입주권 취득 시 <b>환급 예정 청산금의 대가로 매도자에게 지급한 금액 = 취득가액</b>. 입주권 취득일부터 <b>소유권 이전고시일의 다음 날까지</b>를 보유기간으로 세율(제104조①)과 장기보유특별공제 <b>표1</b> 적용</td></tr>
<tr><td>사전-2025-법규재산-1188<br>사전-2026-법규재산-0102<br>(2026.12.29., 재건축)</td><td>위 해석을 참고하도록 하고, 승계조합원이 받은 청산금은 시행령 제154조①의 요건을 충족하지 않아 <b>양도소득세 과세</b>. 공통 취득부대비용은 실지매입가액에 비례해 안분</td></tr>
<tr><td>사전-2025-법규재산-0224·0149<br>(2026.12.29., 재개발)</td><td>재개발 정비사업의 승계조합원이 받은 청산금도 같은 방법으로 계산, 1세대1주택 비과세 적용 안 함</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>2019년 재건축 입주권을 살 때 매매대금 중 <b>3,000만 원</b>이 환급 예정 청산금의 대가였고, 준공·이전고시 후 비례율 상승으로 청산금 <b>5,000만 원</b>을 받은 경우입니다(보유기간 6년 이상 7년 미만 가정, 취득부대비용 안분액은 생략).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도가액(받은 청산금)</td><td>5,000만 원</td></tr>
<tr><td>취득가액(매도자에게 준 대가)</td><td>3,000만 원</td></tr>
<tr><td>양도차익</td><td>2,000만 원</td></tr>
<tr><td>장기보유특별공제(표1, 12%)</td><td>240만 원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>1,510만 원</td></tr>
<tr><td>양도소득세</td><td>100만 5천 원</td></tr>
<tr><td><b>지방소득세 포함</b></td><td><b>110만 5,500원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 그해 다른 양도가 있으면 합산하고 기본공제는 한 번만 적용됩니다. 세율: 소득세법 제55조①·제104조①.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>입주권 매매계약서에 <b>환급 예정 청산금</b>이 얼마로 반영되었는지가 취득가액의 핵심 증빙입니다.</li>
<li>1주택자라도 이 청산금은 <b>비과세가 아닙니다</b>. 신고를 놓치면 가산세가 붙을 수 있습니다.</li>
<li>취득세·중개수수료 등 입주권 전체에 공통으로 든 비용은 <b>가액 비율로 나눠</b> 청산금 부분에 반영합니다.</li>
<li>조합원입주권 자체를 팔 때의 계산은 <a href="/column/231-membership-right-transfer-long-term-deduction.html">칼럼 231</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 입주권 매매계약서(환급 예정 청산금·프리미엄 구분)</li>
<li>☐ 조합의 관리처분계획·청산금 통지서(비례율 변경 내역), 청산금 입금 내역</li>
<li>☐ 소유권 이전고시일 확인 자료</li>
<li>☐ 취득세·중개수수료 영수증</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>입주권 매매계약서</td><td>취득가액 중 청산금 대가</td></tr>
<tr><td>조합 청산금 통지서</td><td>받은 청산금(양도가액), 지급일</td></tr>
<tr><td>이전고시 공고</td><td>보유기간 계산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#c4e0f2;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">재건축 입주권 사서 들어간 분</div><div class="t">돌려받은 청산금,<br>양도세 신고하세요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 고객님</div><div class="say">비례율이 올라<br>조합에서 청산금을 받았어요<br><span class="mk">1주택이라 비과세죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">승계조합원 청산금은<br><span class="hl">과세</span>예요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">1주택자가 받은<br>재건축 청산금은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세</span>다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 승계조합원 청산금은<br><b style="font-weight:900">1세대1주택 비과세 X</b></div>
{FT(3, True, '사전-2025-법규재산-1188')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">양도차익은 이렇게</div><div class="h1" style="margin-top:8px">세 줄로 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">양도가액<br><span style="color:#1b5fa8">받은 청산금</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">취득가액<br><span style="color:#1f8a57">매도자에게 준 청산금 대가</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">공통 부대비용<br><span style="color:#b36b12">가액 비율로 안분</span></div></div>
</div>
{FT(4, True, '사전-2026-법규재산-1043, 소득세법 제100조②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">승계조합원 청산금</div><div class="h1" style="margin-top:8px">핵심만 쏙</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">보유기간 시작</div><div class="amt" style="font-size:50px">입주권 취득</div></div>
 <div class="tile t-green"><div class="who">보유기간 끝</div><div class="amt" style="font-size:48px">이전고시 다음날</div></div>
 <div class="tile t-orange"><div class="who">장기보유공제</div><div class="amt" style="font-size:50px">표1</div></div>
 <div class="tile t-violet"><div class="who">1주택 비과세</div><div class="amt" style="font-size:50px">적용 X</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">재건축·재개발 모두 같아요 (2026.12.)</div>
{FT(5, True, '소득세법 제95조②·제104조①')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">청산금 5천만 원 (가상·6년 보유)</div><div class="h1" style="font-size:62px;margin-top:6px">세금은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>받은 청산금</small><b style="font-size:50px">5,000만</b></div><div class="op">−</div><div class="bx"><small>준 대가</small><b style="font-size:50px">3,000만</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함 세액</small><b>약 110만 원</b><span>양도차익 2,000만 · 표1 12% · 기본공제 250만</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">입주권 매매계약서<br><b style="color:#e0463c">청산금 부분 꼭 확인!</b></div>
{FT(6, True, '소득세법 제55조①·제104조①')}</div>""",
CTA('조합에서 청산금을 받으셨다면,', '<span class="hl">입주권 계약서</span>부터 챙겨요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
