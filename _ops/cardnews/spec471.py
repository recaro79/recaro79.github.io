import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 471
SERIES = '34'
SLUG = 'mixed-use-house-shop-building-gift-valuation'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '1층 상가·위층 집인 상가주택을 자녀에게 증여하신다면 — 주택 부분은 개별주택가격, 상가 부분은 공시지가·건물 기준시가로 따로 평가해 지분만큼 계산합니다'
DESC = '증여재산은 시가 평가가 원칙이지만, 상가 겸용주택의 시가가 없어 보충적 평가를 할 때는 주택과 그 부수토지는 개별주택가격으로, 상가 부분은 토지 개별공시지가와 국세청 건물 기준시가로 평가한 뒤 전체 가액에 증여받은 지분비율을 곱합니다(국세청 사전-2024-법규재산-0273). 건물 기준시가는 건축물대장상 연면적 기준입니다(사전-2018-법령해석재산-0527). 임대 중인 재산은 임대료 환산가액(1년 임대료÷12%+보증금)과 비교해 큰 금액으로 평가하고(상증법 제61조⑤), 신고 후 감정가액이 시가로 인정될 수도 있습니다(시행령 제49조① 단서). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제60조·제61조①⑤, 시행령 제49조①·제50조⑦⑧, 시행규칙 제15조의2, 국세청 사전-2024-법규재산-0273·사전-2018-법령해석재산-0527'
TAGS = ['증여세', '상가주택', '겸용주택', '기준시가', '개별주택가격', '부산세무사']
ALTS = ['상가주택 증여 평가 (표지)', '상가주택 증여 문의 (상담 질문)', '상가주택 한 가격 O·X 퀴즈', '부분별 평가 방법 (목록)', '평가 핵심 숫자 (숫자 타일)', '지분 증여 세액 예시 (계산식)', '상가주택 증여 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산에는 1층은 가게, 2~3층은 살림집인 <b>상가주택(겸용주택)</b>이 많습니다. 이런 건물을 자녀에게 지분으로 증여하실 때 "공시가격 하나로 계산하면 되지 않나요?"라는 질문을 자주 받습니다. 그런데 상가주택은 <b>주택 부분과 상가 부분을 나눠</b> 평가해야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>증여재산은 <b>시가(매매·감정가액 등)</b>가 원칙입니다. 시가가 없을 때 기준시가 등으로 평가합니다(상증법 제60조·제61조).</li><li>상가주택은 <b>주택과 그 땅은 개별주택가격</b>, <b>상가 부분은 토지 개별공시지가 + 국세청 건물 기준시가</b>로 평가한 뒤, 전체 가액에 <b>증여 지분비율</b>을 곱합니다(국세청 사전-2024-법규재산-0273).</li><li>상가를 <b>임대 중</b>이면 임대료 환산가액(1년 임대료 ÷ 12% + 보증금)과 비교해 <b>큰 금액</b>으로 평가하고(제61조⑤), 신고 뒤 세무서 감정가액이 시가로 인정될 수도 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제60조·제61조, 시행령 제49조·제50조, 시행규칙 제15조의2 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"1층 가게 세 주고 2층에 사는 상가주택 지분 절반을 아들에게 주려 합니다. 주택 공시가격만 보고 증여세를 계산하면 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상속세 및 증여세법 제60조</td><td>증여재산은 증여일 현재 <b>시가</b>로 평가. 시가를 산정하기 어려우면 제61조 등의 방법(보충적 평가)</td></tr>
<tr><td>상속세 및 증여세법 제61조①</td><td>토지: 개별공시지가 / 건물: 국세청장이 고시하는 건물 기준시가 / 주택: 개별주택가격·공동주택가격</td></tr>
<tr><td>상속세 및 증여세법 제61조⑤</td><td>임대차계약이 있는 재산은 <b>임대료 등으로 환산한 가액</b>과 제61조①~④로 평가한 가액 중 <b>큰 금액</b></td></tr>
<tr><td>시행령 제50조⑦, 시행규칙 제15조의2</td><td>임대료 환산가액 = (1년간 임대료 ÷ <b>12%</b>) + 임대보증금</td></tr>
<tr><td>시행령 제49조① 단서</td><td>평가기간이 지난 뒤 법정결정기한까지의 감정가액 등도 평가심의위원회 심의를 거쳐 <b>시가로 인정</b>될 수 있음</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2024-법규재산-0273<br>(2024.5.7.)</td><td>증여받은 상가 겸용주택 지분의 시가가 없어 제61조①로 평가하는 경우, <b>개별주택가격이 있는 부분은 그 가액</b>, 그 외 부분은 <b>토지 평가방법(1호)과 건물 평가방법(2호)</b>을 적용하여 <b>전체로 평가한 재산가액에 증여 지분비율을 곱해</b> 계산</td></tr>
<tr><td>사전-2018-법령해석재산-0527<br>(2019.2.18.)</td><td>상속받은 상가 겸용주택도 같은 방법. 건물 기준시가는 <b>건축물대장상 연면적</b>을 기준으로 산정</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>상가주택 전체를 기준으로 주택 부분(부수토지 포함) 개별주택가격 3억 원, 상가 부분 토지 개별공시지가 2억 원, 상가 건물 기준시가 5천만 원이고, 성인 자녀에게 지분 1/2을 증여하는 경우입니다(시가 없음, 임대료 환산가액이 기준시가보다 작다고 가정).</p>
<div class="tbl"><table>
<tr><th>단계</th><th>금액</th></tr>
<tr><td>전체 평가액(3억 + 2억 + 5천만)</td><td>5억 5,000만 원</td></tr>
<tr><td>증여재산가액(지분 1/2)</td><td>2억 7,500만 원</td></tr>
<tr><td>증여재산공제(성인 자녀)</td><td>− 5,000만 원</td></tr>
<tr><td>과세표준</td><td>2억 2,500만 원</td></tr>
<tr><td>산출세액</td><td>3,500만 원</td></tr>
<tr><td><b>신고세액공제 3% 후</b></td><td><b>3,395만 원</b></td></tr>
</table></div>
<p>주택 공시가격 3억 원만 보고 계산하면 증여재산가액이 1억 5천만 원으로 잡혀 세금을 크게 적게 신고하게 되고, 나중에 가산세가 붙을 수 있습니다.</p>
<p class="small">※ 가상 사례입니다. 실제로는 매매사례가액·감정가액 등 시가가 우선하고, 임대 중인 상가는 임대료 환산가액과 비교해야 합니다. 세율: 상증법 제26조·제56조, 신고세액공제: 제69조.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>보증금이 있는 상가를 증여하면서 자녀가 <b>보증금 반환 채무를 떠안으면 부담부증여</b>가 되어, 그 채무 부분은 부모님께 <b>양도소득세</b>가 생깁니다.</li>
<li>기준시가로 신고하더라도 세무서가 <b>감정평가</b>를 받아 시가로 볼 수 있습니다. 가격이 높은 건물은 미리 감정평가를 검토하세요.</li>
<li>상가주택을 나중에 파실 때의 1세대1주택 비과세 범위는 <a href="/column/33-mixed-use-house-exemption.html">칼럼 33</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 개별주택가격 확인서(주택 부분), 토지 개별공시지가 확인서</li>
<li>☐ 건축물대장(주택·상가 면적, 연면적)</li>
<li>☐ 상가 임대차계약서(보증금·월세)</li>
<li>☐ 최근 인근 매매사례·감정평가 여부</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기사항증명서</td><td>지분, 근저당 등 채무</td></tr>
<tr><td>건축물대장</td><td>주택·상가 면적 구분</td></tr>
<tr><td>임대차계약서</td><td>임대료 환산가액 비교, 부담부증여 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">1층 가게·위층 집 상가주택</div><div class="t">증여할 땐<br>나눠서 평가해요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 고객님</div><div class="say">상가주택 절반을 아들에게!<br>주택 공시가격만 보면<br><span class="mk">되는 거죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">상가 부분도<br><span class="hl">따로 더해야</span> 해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">상가주택은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">주택 공시가격 하나</span>로<br>평가한다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 주택·상가를<br><b style="font-weight:900">나눠 평가해 더해요</b></div>
{FT(3, True, '사전-2024-법규재산-0273')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">시가가 없을 때</div><div class="h1" style="margin-top:8px">부분별 평가 방법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">주택 + 그 땅<br><span style="color:#1b5fa8">개별주택가격</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">상가 땅 · 상가 건물<br><span style="color:#1f8a57">공시지가 + 건물 기준시가</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">전체 합계<br><span style="color:#b36b12">× 증여 지분비율</span></div></div>
</div>
{FT(4, True, '상증법 제61조①')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">함께 확인할 것</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">임대료 환산</div><div class="amt" style="font-size:50px">÷ 12%</div></div>
 <div class="tile t-green"><div class="who">비교 후</div><div class="amt" style="font-size:50px">큰 금액</div></div>
 <div class="tile t-orange"><div class="who">건물 면적</div><div class="amt" style="font-size:50px">연면적</div></div>
 <div class="tile t-violet"><div class="who">신고세액공제</div><div class="amt" style="font-size:50px">3%</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">세무서 감정가액이 시가가 될 수도 있어요</div>
{FT(5, True, '상증법 제61조⑤, 시행령 제50조⑦, 시행규칙 제15조의2')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">지분 1/2 증여 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>전체 평가액</small><b style="font-size:50px">5.5억</b></div><div class="op">×</div><div class="bx"><small>지분</small><b style="font-size:54px">1/2</b></div></div>
<div class="total" style="top:610px"><small>신고세액공제 후 증여세</small><b>3,395만 원</b><span>증여재산 2.75억 · 공제 5천만</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">건축물대장으로<br><b style="color:#e0463c">주택·상가 면적 확인!</b></div>
{FT(6, True, '상증법 제26조·제56조·제69조')}</div>""",
CTA('상가주택을 증여하신다면,', '<span class="hl">부분별 평가</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
