import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 433
SLUG = 'share-sale-earnout-additional-payment-capital-gains'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '회사 주식을 팔면서 "나중에 더 받기로" 하셨다면 — 약정에 따라 추가로 받은 정산금도 처음 판 주식의 양도소득, 받은 날 양도가액을 늘려 수정신고합니다'
DESC = '주식매매계약 시 약정에 따라 매수인이 향후 주식을 매각해 투자원금과 약정수익을 넘는 성과를 얻으면 양도자에게 초과수익을 추가 지급하는 조건으로 양도한 경우, 약정 산식에 따라 받은 정산금은 당초 양도한 주식의 양도소득입니다(국세청 서면-2026-자본거래-5737, 2026.12.14.). 추가 대가의 양도시기는 잠정 합의된 양도가액을 받은 날이고, 추가로 받은 날에 양도가액을 증액해 수정신고합니다(사전-2021-법령해석재산-1605). 반대로 차액을 보전해 주기로 한 경우에는 지급하기로 한 날에 양도가액을 경정합니다(서면-2025-자본거래-3234). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제88조·제94조·제96조·제98조·제105조, 국세청 서면-2026-자본거래-5737'
TAGS = ['양도소득세', '주식양도', '언아웃', '추가정산금', '수정신고', '가업매각', '부산세무사']
ALTS = ['주식 양도 추가 정산금 (표지)', '주식 양도 추가 정산금 (상담 질문)', '추가 정산금 처리 방법 (목록)', '추가 정산금 O·X 퀴즈', '양도가액 수정 예시', '신고 일정 (숫자 타일)', '주식 양도 추가 정산금 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사를 키워 지분을 파시는 사장님들 중에는 "지금은 이 가격에 팔고, <b>나중에 실적이나 주가가 오르면 더 받기로</b>" 계약하시는 경우가 있습니다(흔히 언아웃·추가 정산이라고 합니다). 이때 나중에 받는 돈은 어떤 세금일까요? 국세청은 2026년 12월에도 <b>약정에 따라 추가로 받은 정산금은 처음 판 주식의 양도소득</b>이라고 회신했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주식 매매계약 때 맺은 약정에 따라 나중에 받는 <b>추가 정산금</b>은 <b>처음 양도한 주식의 양도소득</b>입니다(서면-2026-자본거래-5737).</li><li>추가 대가의 양도시기는 <b>처음 잠정가액을 받은 날</b>이고, 추가 금액을 <b>받은 날</b>에 그 양도가액을 <b>늘려 수정신고</b>합니다(사전-2021-법령해석재산-1605).</li><li>반대로 매수인에게 <b>차액을 보전</b>해 주기로 했다면, 그 대가를 지급하기로 한 날에 양도가액을 <b>경정(감액)</b>합니다(서면-2025-자본거래-3234).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조①5호·제94조①3호·제96조①·제98조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2026년 상반기에 회사 지분을 투자사에 넘기면서, 투자사가 나중에 이 주식을 팔아 약정 수익 이상을 남기면 그 초과분을 저에게 주기로 했습니다. 나중에 받는 돈은 어떻게 신고하나요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2026-자본거래-5737<br>(자본거래관리과-558, 2026.12.14.)</td><td>상장법인 최대주주가 매수인(투자목적회사)들과 주식양도계약 당일 주주간합의서를 맺고, 매수인이 투자원금과 약정수익을 초과하는 성과를 얻으면 초과수익을 양도자에게 주기로 한 경우, 약정 산식에 따라 받은 <b>정산금은 당초 양도한 주식의 양도소득</b>. 해당 여부는 양도 경위·계약·추가지급 약정을 종합해 사실판단</td></tr>
<tr><td>사전-2021-법령해석재산-1605<br>(2021.11.29.)</td><td>비상장주식을 잠정가액에 양도하고 추가지급 약정이 있는 경우, 추가 대가의 <b>양도시기는 잠정 합의된 양도가액을 받은 날</b>이며, 추가로 받은 대가는 <b>그 대가를 받은 날에 양도가액을 증액하여 수정신고</b></td></tr>
<tr><td>사전-2024-법규재산-0846<br>(2024.11.21.)</td><td>비특수관계자에게 비상장주식을 양도하며 약정한 초과수익 추가 지급분은 당초 양도한 주식의 양도소득</td></tr>
<tr><td>서면-2025-자본거래-3234<br>(2025.12.24.)</td><td>매수인이 약정 수익률을 달성하지 못하면 양도자가 미달분을 추가 지급하기로 한 경우, 그 대가를 <b>지급하기로 한 날에 양도가액을 경정</b>. 양도와 대가관계가 있는지는 사실판단</td></tr>
</table></div>
<p class="small">※ 소득세법 제88조제5호는 실지거래가액을 "양도와 대가관계에 있는 금전과 그 밖의 재산가액"으로 정합니다. 그래서 계약 때 정한 추가 대가도 양도가액의 일부가 됩니다.</p>

<h2>2. 이렇게 신고합니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>시점</th><th>내용</th><th>신고</th></tr>
<tr><td>2026.3.</td><td>비상장 주식 양도, 잠정가액 10억 원 수령</td><td>2026년 상반기 분 → <b>2026.8.31.까지 예정신고</b>(반기 말일부터 2개월)</td></tr>
<tr><td>2027.3.</td><td>약정에 따라 추가 정산금 2억 원 수령</td><td>2026년 양도분의 양도가액을 <b>12억 원으로 늘려 수정신고</b>(받은 날 기준)</td></tr>
</table></div>
<p>추가 정산금이 2027년에 들어왔더라도 <b>2027년의 새 양도소득이 아니라 2026년 양도분</b>을 고치는 것입니다. 2026년에 다른 주식 양도가 있었다면 그 해 양도소득과 함께 다시 계산됩니다.</p>
<p class="small">※ 예정신고 기한은 소득세법 제105조①2호. 주식 양도소득세율과 대주주 기준은 <a href="/column/133-unlisted-stock-transfer-tax.html">칼럼 133</a>을 참고하세요.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>추가 대가가 <b>주식 양도의 대가</b>인지, 별도 용역(경영 자문·고용)의 대가인지는 계약서 문구에 따라 달라질 수 있습니다. 근로·사업소득으로 보일 여지가 없는지 계약 단계부터 검토하세요.</li>
<li>추가 정산금을 주식·다른 재산으로 받으면 <b>받는 날의 가액</b>을 양도가액에 더합니다(법규재산2011-0452 참고).</li>
<li>매수인이 <b>특수관계인</b>이면 시가와의 차이에 따른 부당행위계산·증여 문제도 함께 따져야 합니다.</li>
<li>추가 수령을 잊고 수정신고를 하지 않으면 나중에 과소신고로 가산세가 붙을 수 있습니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>주식매매계약서(SPA)</b>와 <b>주주간합의서·추가지급 약정</b></li>
<li>☐ 잠정가액·추가 정산금 <b>입금 내역</b>과 정산 계산서</li>
<li>☐ 당초 <b>양도소득세 예정·확정신고서</b></li>
<li>☐ 주식 취득가액 자료(설립·증자 자료)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>계약서·약정서</td><td>추가 대가와 양도의 대가관계</td></tr>
<tr><td>당초 신고서</td><td>수정신고할 과세기간과 세액</td></tr>
<tr><td>매수인 정보</td><td>특수관계 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">회사 지분 팔고 나중에 더 받는 돈</div><div class="t">추가 정산금도<br>양도소득입니다</div><div class="series">양도세 절세 series 57편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 대표님</div><div class="say">지분 팔고 1년 뒤<br>약정대로 2억을 더 받아요.<br><span class="mk">어떻게 신고하죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">처음 판 해의<br><span class="hl">양도가액을 늘려</span> 수정신고!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">추가 정산금은</div><div class="h1" style="margin-top:8px">이렇게 처리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">소득 구분<br><span style="color:#1b5fa8">당초 주식 양도소득</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">양도시기<br><span style="color:#1f8a57">잠정가액 받은 날</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">받은 날에<br><span style="color:#c0392b">양도가액 증액 수정신고</span></div></div>
</div>
{FT(3, True, '국세청 서면-2026-자본거래-5737')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년에 받은<br>추가 정산금은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">2027년 소득이다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 처음 양도한 해의<br><b style="font-weight:900">양도가액을 고쳐 신고해요</b></div>
{FT(4, True, '국세청 사전-2021-법령해석재산-1605')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2026년 양도, 2027년 추가 수령 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도가액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>잠정가액</small><b style="font-size:54px">10억</b></div><div class="op">+</div><div class="bx"><small>추가 정산금</small><b style="font-size:54px">2억</b></div></div>
<div class="total" style="top:610px"><small>2026년 양도분 양도가액</small><b>12억 원</b><span>추가 금액 받은 날 수정신고</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">차액을 돌려주면<br><b style="color:#e0463c">양도가액 감액 경정</b></div>
{FT(5, True, '소득세법 제88조5호·제96조①')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">주식 양도 신고</div><div class="h1" style="margin-top:8px">일정 확인</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">예정신고</div><div class="amt" style="font-size:50px">반기 말+2개월</div></div>
 <div class="tile t-green"><div class="who">상반기 양도</div><div class="amt" style="font-size:54px">8월 말</div></div>
 <div class="tile t-green"><div class="who">하반기 양도</div><div class="amt" style="font-size:54px">2월 말</div></div>
 <div class="tile t-red"><div class="who">추가 수령 시</div><div class="amt" style="font-size:54px">수정신고</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">계약서에 추가 대가 산식을 분명히!</div>
{FT(6, True, '소득세법 제105조①2호')}</div>""",
CTA('회사 지분을 파신다면,', '<span class="hl">추가 정산금</span>까지 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
