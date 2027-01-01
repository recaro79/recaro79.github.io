import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 435
SLUG = 'rental-commercial-building-gift-to-child-vat-business-transfer'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '세 놓은 상가를 자녀에게 증여하신다면 — 증여도 부가세 "재화의 공급"입니다, 임대사업을 보증금까지 통째로 넘기면 사업양도로 부가세가 없습니다'
DESC = '부동산임대업에 쓰던 건물을 자녀에게 증여하면 재화의 공급으로 보지 않는 사업양도에 해당하는 경우를 제외하고 부가가치세가 과세됩니다(국세청 부가가치세과-557). 임대업의 인적·물적 시설과 권리·의무를 증여하면서 임대보증금을 제외하면 사업양도에 해당하지 않고(사전-2019-법령해석부가-0752), 자녀가 그 건물에서 다른 사업을 직접 하는 경우에도 사업양도가 아니어서 시가를 과세표준으로 세금계산서를 발급합니다(사전-2016-법령해석부가-0145). 보증금을 함께 넘기면 증여세는 부담부증여로 계산합니다. 2027-01-01 현행 법령 기준.'
OGDESC = '부가가치세법 제9조·제10조⑨2호, 시행령 제23조, 상속세 및 증여세법 제47조, 국세청 사전-2019-법령해석부가-0752'
TAGS = ['증여세', '부가가치세', '상가증여', '사업양도', '포괄양수도', '부담부증여', '부산세무사']
ALTS = ['상가 증여 부가세 (표지)', '상가 증여 부가세 (상담 질문)', '증여 방식별 부가세 (목록)', '상가 증여 O·X 퀴즈', '상가 증여 세금 계산 예시', '숫자로 보는 상가 증여 (숫자 타일)', '상가 증여 부가세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
세를 놓고 있는 상가를 자녀에게 물려주실 때 증여세만 생각하시기 쉽습니다. 그런데 부가가치세법에서는 사업에 쓰던 건물을 <b>공짜로 주는 것(증여)도 "재화의 공급"</b>이라 원칙적으로 <b>건물분 부가세</b>가 붙습니다. 다만 <b>임대사업 자체를 통째로(포괄적으로)</b> 넘기면 사업양도로 보아 부가세가 없습니다. 어떻게 넘기느냐가 중요합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>임대업에 쓰던 건물을 자녀에게 증여하면 <b>사업양도에 해당하는 경우를 빼고는 부가세가 과세</b>됩니다(부가가치세과-557).</li><li><b>임대보증금 등 권리·의무를 모두</b> 자녀가 이어받아 임대업을 계속하면 <b>사업양도</b>로 부가세가 없습니다. 그러나 <b>보증금을 빼고</b> 증여하거나 자녀가 그 건물에서 <b>다른 사업</b>을 직접 하면 사업양도가 아닙니다(사전-2019-법령해석부가-0752, 사전-2016-법령해석부가-0145).</li><li>보증금을 함께 넘기면 증여세는 보증금만큼 줄어드는 <b>부담부증여</b>가 되고, 그 보증금 부분은 부모님께 <b>양도소득세</b>가 생깁니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제9조·제10조⑨2호, 시행령 제23조, 상속세 및 증여세법 제47조, 소득세법 제88조1호 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"세입자가 있는 상가(감정가 10억 원, 보증금 1억 원)를 아들에게 증여하려고 합니다. 보증금은 제가 나중에 돌려줄 테니 건물만 넘기면 되지 않을까요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>부가가치세과-557<br>(2011.5.30.)</td><td>아버지가 부동산임대업에 사용하던 건물을 자녀에게 증여하는 경우, 재화의 공급으로 보지 않는 <b>사업양도에 해당하는 경우를 제외하고는</b> 당초 매입세액 공제 여부와 관계없이 <b>부가세 과세</b>. 사업양도양수계약서를 쓰지 않았더라도 사업장별로 모든 권리·의무를 포괄적으로 이전하면 사업양도</td></tr>
<tr><td>사전-2019-법령해석부가-0752<br>(2019.12.26.)</td><td>임대업의 인적·물적 시설과 권리·의무를 자녀에게 증여하면서 <b>임대보증금을 제외</b>하는 경우에는 사업의 양도에 <b>해당하지 않음</b></td></tr>
<tr><td>사전-2016-법령해석부가-0145<br>(2016.4.18.)</td><td>도·소매업을 하는 자녀에게 임대하던 부동산을 증여하고 자녀가 그곳에서 <b>계속 도·소매업</b>을 하는 경우 사업양도가 아니어서 부가세 과세, <b>시가를 과세표준</b>으로 세금계산서 발급</td></tr>
</table></div>
<p class="small">※ 사업양도는 "사업장별로 그 사업에 관한 모든 권리와 의무를 포괄적으로 승계"시키는 것입니다(부가세법 시행령 제23조). 미수금·미지급금 등 일부는 빠져도 포괄 승계로 봅니다. 세입자 있는 상가를 파실 때의 포괄양도는 <a href="/column/147-commercial-building-business-transfer-vat.html">칼럼 147</a>을 참고하세요.</p>

<h2>2. 넘기는 방식에 따라 이렇게 달라집니다 (가상 사례)</h2>
<p>감정가 <b>10억 원</b>(건물 4억·토지 6억) 상가, 임대보증금 <b>1억 원</b>을 성년 자녀에게 증여하는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>① 보증금까지 포괄 승계<br>(자녀가 임대업 계속)</th><th>② 보증금은 부모가 안고<br>건물만 증여</th></tr>
<tr><td>부가세</td><td><b>없음</b>(사업양도)</td><td>건물분 4억 × 10% = <b>4,000만 원</b>(부모가 세금계산서 발급·납부)</td></tr>
<tr><td>증여세 과세가액</td><td>10억 − 보증금 1억 = 9억 원(부담부증여)</td><td>10억 원</td></tr>
<tr><td>증여세(공제 5,000만 원, 신고세액공제 3%)</td><td>약 <b>1억 8,915만 원</b></td><td>약 2억 1,825만 원</td></tr>
<tr><td>부모의 양도소득세</td><td>보증금 1억 원 부분만 양도로 계산</td><td>없음</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 증여세율(상증법 제26조·제56조), 증여재산공제 5,000만 원(제53조2호), 신고세액공제 3%(제69조②). ②의 증여세: 과세표준 9억 5,000만 원 → 9,000만 원 + 4억 5,000만 원 × 30% = 2억 2,500만 원, 3% 공제 후 2억 1,825만 원입니다. 토지 공급은 부가세 면세입니다. 실제 세액은 평가 방법(감정가·기준시가·임대료 환산가액)에 따라 달라집니다(<a href="/column/116-rental-property-valuation.html">칼럼 116</a>).</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>자녀가 <b>사업자등록(부동산임대업)</b>을 하고 기존 <b>임대차계약을 그대로 승계</b>해야 사업양도로 인정받기 쉽습니다.</li>
<li>부모님은 증여일이 속하는 과세기간에 <b>폐업 신고</b>와 부가세 확정신고를 하시고, 사업양도 사실을 신고서에 적어 두세요.</li>
<li>보증금을 넘기는 부담부증여는 그 부분에 <b>부모님 양도소득세</b>가 생기고, 보증금 승계가 실제로 이뤄져야 인정됩니다(<a href="/column/09-burdened-gift.html">칼럼 09</a>).</li>
<li>사업양도가 애매할 때 자녀가 부가세를 대신 걷어 내는 <b>대리납부</b> 방법도 있습니다(부가세법 제10조⑨2호 단서).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>증여계약서</b>(보증금·임대차 승계 문구 포함)</li>
<li>☐ 현재 <b>임대차계약서</b> 전부와 보증금 내역</li>
<li>☐ 자녀 <b>사업자등록</b>, 부모 <b>폐업 신고</b> 일정</li>
<li>☐ 상가 <b>감정평가서</b> 또는 기준시가·임대료 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대차계약서·보증금 내역</td><td>사업양도 요건, 부담부증여 채무</td></tr>
<tr><td>건물·토지 가액 자료</td><td>증여세·부가세 과세표준</td></tr>
<tr><td>부모님 취득 자료</td><td>부담부증여 양도소득세</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세 놓은 상가를 자녀에게</div><div class="t">증여에도<br>부가세가 붙어요</div><div class="series">증여세 절세 series 26편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 고객님</div><div class="say">보증금은 제가 안고<br>상가 건물만 아들에게<br><span class="mk">증여하면 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">그러면 <span class="hl">건물분 부가세</span><br>4,000만 원이 생겨요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">방식별 비교 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">넘기는 방식에 따라</div><div class="h1" style="margin-top:8px">부가세가 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">보증금까지 통째로 승계<br><span style="color:#1f8a57">사업양도 → 부가세 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">보증금 빼고 건물만<br><span style="color:#c0392b">부가세 과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">자녀가 직접 가게 운영<br><span style="color:#c0392b">부가세 과세</span></div></div>
</div>
{FT(3, True, '국세청 사전-2019-법령해석부가-0752 등')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">돈을 안 받고 주는<br>증여에는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">부가세가 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 사업용 건물 증여도<br><b style="font-weight:900">재화의 공급이라 과세돼요</b></div>
{FT(4, True, '부가가치세법 제9조, 국세청 부가가치세과-557')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">감정가 10억(건물 4억), 보증금 1억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">부가세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>포괄 승계</small><b style="font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>건물만 증여</small><b style="font-size:54px">4,000만</b></div></div>
<div class="total" style="top:610px"><small>포괄 승계 시 증여세</small><b>약 1억 8,915만 원</b><span>보증금 1억 차감 부담부증여, 공제 5천만</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">보증금 부분은<br><b style="color:#e0463c">부모님 양도세</b></div>
{FT(5, True, '부가세법 제10조⑨2호, 상증법 제47조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">포괄 승계 체크</div><div class="h1" style="margin-top:8px">꼭 갖추세요</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">임대차계약</div><div class="amt" style="font-size:54px">그대로 승계</div></div>
 <div class="tile t-green"><div class="who">임대보증금</div><div class="amt" style="font-size:54px">함께 승계</div></div>
 <div class="tile t-green"><div class="who">자녀</div><div class="amt" style="font-size:54px">임대업 등록</div></div>
 <div class="tile t-red"><div class="who">건물분 부가세율</div><div class="amt" style="font-size:54px">10%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">토지는 부가세 면세예요</div>
{FT(6, True, '부가세법 시행령 제23조')}</div>""",
CTA('상가를 자녀에게 물려주신다면,', '<span class="hl">부가세</span>까지 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
