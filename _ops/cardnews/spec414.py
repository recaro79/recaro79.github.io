import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']


NUM = 414
SLUG = 'greenbelt-relocation-right-transfer-tax-other-income'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '그린벨트 집을 팔면서 이축권(일명 "딱지")도 함께 넘기신다면 — 토지·건물과 함께 넘기면 양도소득세, 감정평가로 이축권 값을 따로 평가해 신고하면 기타소득(필요경비 60%)으로 과세됩니다'
DESC = '소득세법 제94조제1항제4호마목에 따라 토지·건물과 함께 양도하는 개발제한구역 이축권(개발제한구역법 제12조제1항제2호·제3호의2)은 기타자산으로 양도소득세 과세대상입니다. 다만 감정평가법인등의 감정가액(둘 이상이면 평균)으로 이축권 가액을 구분해 신고하면 양도소득에서 제외되고(시행령 제158조의2), 국세청 해석(사전-2021-법령해석재산-0264, 사전-2023-법규재산-0725)에 따라 소득세법 제21조제1항제7호의 기타소득으로 과세되며 받은 금액의 60%가 필요경비로 인정됩니다(시행령 제87조제1호의2). 2026-12-25 현행 법령(2027.1.1. 시행본도 같은 내용) 기준.'
OGDESC = '소득세법 제94조①4호마목·제21조①7호, 시행령 제158조의2·제87조'
TAGS = ['이축권', '그린벨트', '개발제한구역', '양도소득세', '기타소득', '부산세무사']
ALTS = ['이축권 세금 (표지)', '이축권 세금 (상담 질문)', '이축권 세금 두 갈래', '이축권 세금 (O·X 퀴즈)', '이축권 세금 (계산 예시)', '이축권 세금 (신고 체크)', '이축권 세금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
그린벨트(개발제한구역) 안의 집이 공익사업 등으로 철거되면, 일정한 요건에 따라 다른 곳에 집을 옮겨 지을 수 있는 권리가 생깁니다. 이를 <b>이축권</b>, 흔히 <b>"딱지"</b>라고 부릅니다. 이 이축권은 꽤 큰 금액에 거래되기도 하는데, <b>어떻게 신고하느냐에 따라 양도소득세가 될 수도, 기타소득(종합소득세)이 될 수도</b> 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>토지·건물과 <b>함께</b> 넘기는 이축권은 <b>기타자산</b>으로 <b>양도소득세</b> 대상입니다(소득세법 제94조제1항제4호마목).</li><li>다만 <b>감정평가법인등의 감정가액</b>(둘 이상이면 평균)으로 이축권 값을 <b>구분해 신고</b>하면 양도소득에서 빠지고, 국세청 해석에 따라 <b>기타소득</b>으로 과세됩니다(시행령 제158조의2).</li><li>기타소득이 되면 받은 금액의 <b>60%</b>를 필요경비로 인정받고(시행령 제87조제1호의2), 다른 소득과 합쳐 <b>종합소득세</b>로 신고합니다. 어느 쪽이 유리한지는 미리 계산해 보셔야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제94조제1항제4호마목·제21조제1항제7호, 같은 법 시행령 제158조의2·제87조 / 2026-12-25 현행 법령 기준 — 2026.12.22. 공포된 2027.1.1. 시행본도 같은 내용입니다)</div>
</div>

{{CARDNEWS}}
<div class="quote">"그린벨트에 있는 집이 도로 공사로 철거된다는데, 이축권을 1억 원에 사겠다는 분이 있습니다. 집·땅과 같이 팔면 세금은 어떻게 되나요?"</div>

<h2>1. 이축권, 세금은 두 갈래입니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>① 토지·건물과 함께 양도</th><th>② 감정가액으로 구분 신고</th></tr>
<tr><td>소득 구분</td><td><b>양도소득</b>(기타자산)</td><td><b>기타소득</b>(소득세법 제21조제1항제7호)</td></tr>
<tr><td>근거</td><td>소득세법 제94조제1항제4호마목 본문</td><td>같은 목 단서, 시행령 제158조의2</td></tr>
<tr><td>필요경비</td><td>실제 취득가액·필요경비</td><td>받은 금액의 <b>60%</b>(실제 경비가 더 크면 실제 경비)</td></tr>
<tr><td>세율</td><td>보유기간과 관계없이 기본세율(6~45%), 장기보유특별공제 대상 아님</td><td>다른 종합소득과 합산해 기본세율(6~45%)</td></tr>
<tr><td>신고</td><td>양도소득세 예정신고(양도일이 속하는 달의 말일부터 2개월)</td><td>다음 해 5월 종합소득세 신고</td></tr>
</table></div>
<p class="small">※ 국세청은 이축권을 토지·건물과 <b>함께</b> 양도하면 양도소득, 감정평가법인등이 감정한 가액으로 <b>구분해 신고</b>하거나 토지·건물과 <b>별도로</b> 양도하면 소득세법 제21조제1항제7호의 기타소득으로 과세한다고 답했습니다(국세청 사전-2021-법령해석재산-0264, 2021.4.5.). 다만 구체적인 사안이 어느 쪽인지는 계약 경위, 대금 결제 방법, 거래 경과 등을 종합해 사실판단한다고 덧붙였습니다.</p>

<h2>2. 감정평가는 언제까지 받아야 하나요?</h2>
<p>국세청은 토지·건물과 함께 이축권을 양도한 뒤, <b>양도소득세 예정신고 기한 안에</b> 감정평가법인등이 감정한 가액으로 이축권을 구분해 신고한 경우에도 "별도로 평가하여 신고하는 경우"에 해당한다고 답했습니다(국세청 사전-2023-법규재산-0725, 2023.12.5.). 감정가액이 둘 이상이면 <b>평균액</b>으로 신고합니다(시행령 제158조의2).</p>

<h2>3. 기타소득으로 신고하면 (가상 사례)</h2>
<p>이축권 대가로 <b>1억 원</b>을 받고 감정가액(1억 원)으로 구분 신고했으며, 실제 필요경비는 따로 없다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>받은 금액(총수입금액)</td><td>1억 원</td></tr>
<tr><td>필요경비(60%)</td><td>6,000만 원</td></tr>
<tr><td><b>기타소득금액</b></td><td><b>4,000만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 기타소득금액 4,000만 원은 그해 다른 종합소득(사업·근로·연금 소득 등)과 합쳐 종합소득세로 계산하므로, 다른 소득이 많을수록 높은 세율이 적용됩니다. 지급하는 쪽이 원천징수의무자라면 원천징수 후 지급될 수 있습니다. 양도소득으로 신고할 때의 세액은 이축권의 취득가액·필요경비에 따라 크게 달라지므로 꼭 함께 비교해 보세요.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 이축권이 <b>개발제한구역법 제12조제1항제2호·제3호의2</b>에 따른 이축 권리인지 관할 시·군·구에 확인하세요.</li>
<li>☐ 매매계약서에 토지·건물 대금과 <b>이축권 대금을 구분</b>해 적어 두세요.</li>
<li>☐ 기타소득으로 신고하려면 <b>감정평가법인등의 감정</b>을 받고, 예정신고 기한 안에 구분해 신고하세요.</li>
<li>☐ 집이 수용되는 경우의 양도세 감면·비과세는 <a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>, 그린벨트 토지 관련 감면은 <a href="/column/209-greenbelt-land-purchase-tax-reduction.html">칼럼 209</a>를 참고하세요.</li>
<li>☐ 그해 다른 소득 규모를 보고 <b>양도소득과 기타소득 중 유리한 쪽</b>을 미리 계산해 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매매계약서(토지·건물·이축권)</td><td>대금 구분 여부</td></tr>
<tr><td>이축 허가·철거 관련 서류</td><td>이축권 근거 조항</td></tr>
<tr><td>감정평가서</td><td>구분 신고 가액</td></tr>
<tr><td>취득 당시 계약서·등기부등본</td><td>취득가액·보유기간</td></tr>
<tr><td>그해 다른 소득 자료</td><td>종합소득세 세율 구간</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">그린벨트 집과 "딱지"를 함께 판다면</div><div class="t">이축권 세금,<br>신고에 따라 달라요</div><div class="series">양도세 절세 series 50편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 님</div><div class="say">그린벨트 집이 철거되는데<br>이축권을 1억에 사겠대요.<br><span class="mk">세금은 어떻게 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px"><span class="hl">신고 방법</span>에 따라<br>세목이 달라져요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">두 갈래 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이축권 대가는</div><div class="h1" style="margin-top:8px">두 갈래 과세</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">토지·건물과 함께<br><span style="color:#1b5fa8">양도소득세(기타자산)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">감정가액으로 구분 신고<br><span style="color:#c0392b">기타소득(종합소득세)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">기타소득이면<br><span style="color:#1f8a57">필요경비 60% 인정</span></div></div>
</div>
{FT(3, True, '소득세법 제94조①4호마목')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">이축권도<br>장기보유특별공제를<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">받을 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 이축권은 기타자산이라<br><b style="font-weight:900">장기보유특별공제 대상이 아니에요</b>.</div>
{FT(4, True, '소득세법 제95조·제104조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">이축권 1억 원, 구분 신고 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">기타소득금액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>받은 금액</small><b style="font-size:54px">1억</b></div><div class="op">−</div><div class="bx"><small>필요경비 60%</small><b style="color:#e0463c;font-size:54px">6천만</b></div></div>
<div class="total" style="top:610px"><small>다른 소득과 합산</small><b>4,000만 원</b><span>다음 해 5월 종합소득세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도소득과<br><b style="color:#2fa36b">미리 비교해 보세요</b></div>
{FT(5, True, '소득세법 시행령 제87조1호의2')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">기타소득으로 신고하려면</div><div class="h1" style="margin-top:8px">꼭 챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">계약서에<br><span style="color:#1b5fa8">이축권 대금 구분</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">감정평가법인등 감정<br><span style="color:#1f8a57">둘 이상이면 평균액</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">예정신고 기한 안에<br><span style="color:#c0392b">구분해서 신고</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">계약 전에 상담받으세요!</div>
{FT(6, True, '시행령 제158조의2 · 국세청 사전-2023-법규재산-0725')}</div>""",
CTA('그린벨트 이축권을 파신다면,', '<span class="hl">신고 방법</span>부터 확인!', '2026.12.25'),
]
