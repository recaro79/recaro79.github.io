import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 443
SLUG = 'expropriation-compensation-increase-lawsuit-amended-return'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '수용 보상금을 소송으로 더 받으셨다면 — 늘어난 보상금은 처음 수용된 해의 양도가액에 더해 수정신고, 소송비용·행정사 수수료는 필요경비가 아닙니다'
DESC = '수용된 토지의 보상금이 양도일 이후 소송 등으로 증액되면, 증액된 보상금을 받은 날에 당초 양도분의 양도가액을 경정하여 국세기본법 제45조에 따라 수정신고합니다(국세청 부동산거래관리과-0583). 수용 자산의 양도시기는 대금청산일·수용개시일·소유권이전등기접수일 중 빠른 날입니다(소득세법 시행령 제162조①7호). 보상금 증액을 위한 소송비용(조심 2014서3261)과 수용재결 행정사 수수료(서면-2015-법령해석재산-0015)는 필요경비가 아닙니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제98조, 시행령 제162조①7호, 국세기본법 제45조·제48조, 국세청 부동산거래관리과-0583, 조심 2014서3261'
TAGS = ['양도소득세', '수용', '보상금증액', '수정신고', '토지보상', '부산세무사']
ALTS = ['수용 보상금 증액 양도세 (표지)', '수용 보상금 증액 양도세 (상담 질문)', '증액 보상금 처리 방법 (목록)', '수용 보상금 증액 O·X 퀴즈', '수정신고 가산세 감면 (숫자 타일)', '증액 보상금 예시 (계산 예시)', '수용 보상금 증액 양도세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
도로·택지 사업으로 땅이 수용되었는데 보상금이 너무 적어 <b>이의신청이나 소송</b>으로 보상금을 더 받는 경우가 많습니다. 소송은 몇 년씩 걸리기도 해서 "늘어난 보상금은 언제, 어떻게 신고하느냐"는 질문을 자주 받습니다. 국세청 해석과 심판례로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>보상금이 양도일 이후 증액되면 <b>증액된 보상금을 받은 날</b>에 <b>처음 수용된 해의 양도가액을 고쳐</b> 수정신고합니다(부동산거래관리과-0583, 국세기본법 제45조).</li><li>양도시기는 처음 수용 때 정해집니다. <b>대금청산일·수용개시일·소유권이전등기접수일 중 빠른 날</b>입니다(소득세법 시행령 제162조①7호).</li><li><b>보상금 증액 소송비용</b>(조심 2014서3261)과 <b>수용재결 행정사 수수료</b>(서면-2015-법령해석재산-0015)는 양도소득 필요경비가 아닙니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제98조, 시행령 제162조①7호, 국세기본법 제45조·제48조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2025년 3월에 땅이 수용돼 보상금 5억 원을 받고 양도세를 신고했습니다. 소송을 해서 2027년에 1억 원을 더 받게 됐는데, 이 1억 원은 올해 소득으로 신고하나요? 변호사 비용은 빼 주나요?"</div>

<h2>1. 국세청·심판원은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석·결정</th><th>내용</th></tr>
<tr><td>부동산거래관리과-0583<br>(2011.7.8.)</td><td>양도일 이후에 토지 보상금이 증액된 경우에는 <b>증액된 보상금을 수령한 날에 양도가액을 경정</b>하여 국세기본법 제45조에 따라 <b>수정신고</b></td></tr>
<tr><td>부동산거래관리과-0042<br>(2012.1.17.)</td><td>공익사업 수용 자산의 양도시기는 대금청산일, 수용개시일, 소유권이전등기접수일 중 빠른 날</td></tr>
<tr><td>조심 2014서3261<br>(2014.11.12.)</td><td><b>보상금 증액을 위한 소송비용</b>은 양도가액에서 공제되는 <b>필요경비에 해당하지 않음</b></td></tr>
<tr><td>서면-2015-법령해석재산-0015<br>(2015.7.22.)</td><td>보상금 증액을 위한 수용재결 관련 사무를 개인 행정사에게 맡기고 낸 <b>수수료는 필요경비가 아님</b></td></tr>
</table></div>
<p class="small">※ 예전에는 일정 기한 안에 수정신고하면 가산세를 매기지 않는다는 해석이 있었지만, 그 해석은 <b>2009.12.31. 이전 양도분</b>에 한정된 것이었습니다(부동산거래관리과-0683 등). 현재는 수정신고 시기에 따라 과소신고가산세 감면을 받거나, 가산세를 면제할 <b>정당한 사유</b>가 있는지를 개별적으로 따집니다(국세기본법 제48조①②).</p>

<h2>2. 증액 보상금은 이렇게 처리합니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>시점</th><th>내용</th><th>신고</th></tr>
<tr><td>2025.3.</td><td>수용, 보상금 5억 원(취득가액 2억 원)</td><td>2025년 양도분으로 예정·확정신고(양도차익 3억 원)</td></tr>
<tr><td>2027.5.</td><td>소송 확정, 증액 보상금 1억 원 수령</td><td><b>2025년 양도분 양도가액을 6억 원으로 고쳐 수정신고</b>(양도차익 4억 원)</td></tr>
<tr><td>소송비용 2,000만 원</td><td>변호사 보수 등</td><td><b>필요경비로 빼지 않음</b></td></tr>
</table></div>
<p>늘어난 1억 원은 2027년의 새 소득이 아니라 <b>2025년 양도분</b>을 고치는 것입니다. 장기보유 특별공제·감면도 2025년 양도분 기준으로 다시 계산됩니다.</p>
<p class="small">※ 가상 사례입니다. 공익사업 수용 감면(조특법 제77조)을 받은 경우 감면 종합한도(<a href="/column/162-capital-gains-reduction-overall-limit.html">칼럼 162</a>)도 다시 확인하세요.</p>

<h2>3. 수정신고가 빠를수록 가산세가 줄어듭니다</h2>
<div class="tbl"><table>
<tr><th>법정신고기한이 지난 뒤 수정신고한 시기</th><th>과소신고가산세 감면</th></tr>
<tr><td>1개월 이내</td><td>90%</td></tr>
<tr><td>1개월 초과 ~ 3개월 이내</td><td>75%</td></tr>
<tr><td>3개월 초과 ~ 6개월 이내</td><td>50%</td></tr>
<tr><td>6개월 초과 ~ 1년 이내</td><td>30%</td></tr>
<tr><td>1년 초과 ~ 1년 6개월 이내</td><td>20%</td></tr>
<tr><td>1년 6개월 초과 ~ 2년 이내</td><td>10%</td></tr>
</table></div>
<p class="small">※ 국세기본법 제48조②1호. 경정할 것을 미리 알고 수정신고한 경우는 감면되지 않습니다. 소송이 길어 법정신고기한에서 2년이 지났다면 감면 비율이 없으므로, 증액 보상금을 받으면 곧바로 수정신고하시고 정당한 사유 해당 여부를 함께 검토하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>보상금에 붙은 <b>지연이자·가산금</b>은 양도가액과 별도로 소득 구분을 따져야 할 수 있습니다. 판결문 명목을 확인하세요.</li>
<li>처음 수용 때 <b>양도세 감면</b>을 받았다면 늘어난 부분도 같은 기준으로 다시 계산합니다(<a href="/column/83-expropriation-land-tax-reduction.html">칼럼 83</a>).</li>
<li>소송 중 보상금이 <b>공탁</b>된 경우 소유권 소송이면 양도시기가 판결 확정일이 될 수 있습니다(시행령 제162조①7호 단서).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 당초 <b>수용재결서·보상금 수령 내역</b>과 양도세 신고서</li>
<li>☐ 증액 <b>판결문(확정일)</b>과 증액 보상금 입금 내역</li>
<li>☐ 취득 당시 자료(취득가액·필요경비)</li>
<li>☐ 감면 신청서(수용 감면을 받은 경우)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>당초 신고서·재결서</td><td>양도시기·감면</td></tr>
<tr><td>판결문·입금 내역</td><td>증액분·지연이자 구분</td></tr>
<tr><td>소송 관련 영수증</td><td>필요경비 해당 여부</td></tr>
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
<div class="cv-txt"><div class="kick">소송으로 더 받은 수용 보상금</div><div class="t">처음 수용된 해로<br>수정신고</div><div class="series">양도세 절세 series 59편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">권○○ 고객님</div><div class="say">2025년 수용, 소송으로<br>2027년에 1억을 더 받아요.<br><span class="mk">올해 소득인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2025년 양도분을<br><span class="hl">고쳐서 신고</span>해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">처리 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">증액 보상금</div><div class="h1" style="margin-top:8px">이렇게 처리</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">받은 날에<br><span style="color:#1b5fa8">당초 양도가액 경정</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">처음 양도한 해로<br><span style="color:#1f8a57">수정신고</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">소송비용·행정사 수수료<br><span style="color:#c0392b">필요경비 아님</span></div></div>
</div>
{FT(3, True, '국세청 부동산거래관리과-0583, 조심 2014서3261')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">보상금을 더 받으려고<br>쓴 변호사 비용은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">필요경비?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 보상금 증액 소송비용은<br><b style="font-weight:900">필요경비가 아니에요</b></div>
{FT(4, True, '조세심판원 조심 2014서3261')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">빨리 수정신고할수록</div><div class="h1" style="margin-top:8px">가산세 감면</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">1개월 이내</div><div class="amt" style="font-size:54px">90%</div></div>
 <div class="tile t-green"><div class="who">3개월 이내</div><div class="amt" style="font-size:54px">75%</div></div>
 <div class="tile t-blue"><div class="who">6개월 이내</div><div class="amt" style="font-size:54px">50%</div></div>
 <div class="tile t-red"><div class="who">2년 이내</div><div class="amt" style="font-size:54px">10%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">법정신고기한 기준, 과소신고가산세</div>
{FT(5, True, '국세기본법 제48조②1호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">보상금 5억 + 증액 1억, 취득 2억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도차익은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>당초 신고</small><b style="font-size:54px">3억</b></div><div class="op">→</div><div class="bx"><small>수정신고</small><b style="font-size:54px">4억</b></div></div>
<div class="total" style="top:610px"><small>2025년 양도분 양도가액</small><b>6억 원</b><span>소송비용 2천만 원은 빼지 않아요</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">감면받았다면<br><b style="color:#e0463c">한도도 다시 확인</b></div>
{FT(6, True, '소득세법 시행령 제162조①7호')}</div>""",
CTA('수용 보상금을 더 받으셨다면,', '<span class="hl">수정신고</span>부터 챙기세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
