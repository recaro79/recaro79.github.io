import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 413
SERIES = '23'
SLUG = 'land-gift-timing-official-land-price-announcement'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '시세가 없는 땅을 증여하신다면 날짜가 세금입니다 — 개별공시지가는 매년 5월 31일까지 공시, 증여일 현재 공시된 가격으로 평가하니 공시 전·후 증여세가 달라집니다'
DESC = '상속세 및 증여세법 제61조제1항제1호와 시행령 제50조제6항에 따라 시가를 산정하기 어려운 토지는 평가기준일(증여일) 현재 고시되어 있는 개별공시지가로 평가합니다. 개별공시지가는 시장·군수·구청장이 매년 5월 31일까지 결정·공시하고(부동산 가격공시에 관한 법률 시행령 제21조), 개별주택가격·공동주택가격은 매년 4월 30일까지 공시합니다(같은 영 제38조·제43조). 다만 증여일 전 6개월~후 3개월 안의 매매·감정·수용가액 등이 있으면 시가가 우선합니다(상증법 제60조, 시행령 제49조). 2026-12-25 현행 법령 기준.'
OGDESC = '상증법 제53조·제56조·제60조·제61조·제69조, 시행령 제49조·제50조⑥, 부동산공시법 시행령 제21조·제38조·제43조'
TAGS = ['토지증여', '개별공시지가', '증여시기', '기준시가', '증여세', '부산세무사']
ALTS = ['토지 증여 시기와 개별공시지가 (표지)', '토지 증여 시기와 개별공시지가 (상담 질문)', '토지 증여 시기와 개별공시지가 (공시 일정)', '토지 증여 시기와 개별공시지가 (O·X 퀴즈)', '토지 증여 시기와 개별공시지가 (계산 예시)', '토지 증여 시기와 개별공시지가 (주의할 점)', '토지 증여 시기와 개별공시지가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아파트는 비슷한 거래가 많아 실거래가(시가)로 증여세를 계산하는 경우가 대부분입니다. 하지만 <b>시골 논밭·임야·나대지</b>처럼 거래가 드문 땅은 시가를 찾기 어려워 <b>개별공시지가</b>로 평가하는 경우가 많습니다. 이때 중요한 것이 <b>증여하는 날짜</b>입니다. 증여일 현재 공시되어 있는 공시지가를 쓰기 때문에, 해마다 새 공시지가가 나오는 <b>5월 말 전후</b>로 세금이 달라질 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>시가를 알기 어려운 토지는 <b>증여일 현재 공시되어 있는 개별공시지가</b>로 평가합니다.</li><li>개별공시지가는 매년 <b>5월 31일까지</b>, 단독주택·공동주택 공시가격은 매년 <b>4월 30일까지</b> 공시됩니다. 공시지가가 오르는 땅이라면 <b>새 가격 공시 전</b> 증여가 유리할 수 있습니다.</li><li>다만 증여일 전 6개월~후 3개월 안에 <b>매매·감정·수용 가액</b>이 있으면 그 시가가 우선하고, 공시지가로 신고해도 <b>세무서가 감정평가</b>로 다시 평가할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제60조·제61조, 시행령 제49조·제50조제6항, 부동산 가격공시에 관한 법률 시행령 제21조·제38조·제43조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 시골 밭을 제 이름으로 넘겨주시겠다는데, 요즘 공시지가가 계속 오른다고 하네요. 언제 증여받는 게 좋을까요?"</div>

<h2>1. 땅은 이렇게 평가합니다</h2>
<div class="tbl"><table>
<tr><th>순서</th><th>평가 방법</th><th>근거</th></tr>
<tr><td>① 시가</td><td>증여일 전 6개월~후 3개월 안의 <b>매매가액·감정가액(둘 이상 평균 등)·수용·경매·공매가액</b>, 비슷한 땅의 매매사례가액</td><td>상증법 제60조, 시행령 제49조</td></tr>
<tr><td>② 시가가 없으면</td><td><b>증여일 현재 공시되어 있는 개별공시지가</b> × 면적</td><td>상증법 제61조①1호, 시행령 제50조⑥</td></tr>
<tr><td>③ 임대 중인 땅</td><td>임대료 등의 환산가액과 ②의 가액 중 <b>큰 금액</b></td><td>상증법 제61조⑤, 시행령 제50조⑦</td></tr>
</table></div>
<p class="small">※ 시가 평가의 자세한 순서는 <a href="/column/41-gift-property-valuation.html">칼럼 41</a>, 임대 중인 부동산은 <a href="/column/116-rental-property-valuation.html">칼럼 116</a>을 보세요.</p>

<h2>2. 해마다 공시되는 날</h2>
<div class="tbl"><table>
<tr><th>가격</th><th>공시 기한</th><th>근거</th></tr>
<tr><td>개별공시지가(토지)</td><td>매년 <b>5월 31일</b>까지</td><td>부동산공시법 시행령 제21조①</td></tr>
<tr><td>개별주택가격(단독·다가구)</td><td>매년 <b>4월 30일</b>까지</td><td>같은 영 제38조①</td></tr>
<tr><td>공동주택가격(아파트·빌라)</td><td>매년 <b>4월 30일</b>까지</td><td>같은 영 제43조①</td></tr>
</table></div>
<p class="small">※ 분할·합병 등으로 새로 생긴 토지·주택은 그해 하반기(토지 10월 31일, 주택 9월 30일)나 다음 해에 따로 공시될 수 있습니다(같은 조 단서). 실제 공시일은 지자체·국토교통부 공고로 확인하세요.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>성인 자녀가 아버지에게 밭 1,000㎡를 증여받는 경우입니다. 10년 안에 받은 증여는 없고, 시가가 없어 개별공시지가로 평가하며, 새 공시지가가 ㎡당 50만 원 → 55만 원으로 오른다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>새 가격 공시 전 증여</th><th>공시 후 증여</th></tr>
<tr><td>증여재산가액</td><td>5억 원</td><td>5억 5,000만 원</td></tr>
<tr><td>증여재산공제(직계존속)</td><td>5,000만 원</td><td>5,000만 원</td></tr>
<tr><td>과세표준</td><td>4억 5,000만 원</td><td>5억 원</td></tr>
<tr><td>산출세액</td><td>8,000만 원</td><td>9,000만 원</td></tr>
<tr><td>신고세액공제 3% 후</td><td><b>7,760만 원</b></td><td><b>8,730만 원</b></td></tr>
</table></div>
<p>공시 전에 증여하면 이 사례에서는 증여세가 <b>970만 원</b> 적습니다. 반대로 공시지가가 <b>내리는</b> 땅이라면 새 가격 공시 뒤에 증여하는 편이 낫습니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(상증법 제53조·제56조(제26조 세율 준용)·제69조). 취득세 등 다른 세금은 포함하지 않았습니다.</p>

<h2>4. 주의하실 점</h2>
<ul>
<li>부동산의 증여일은 <b>등기부에 기재된 등기 접수일</b>입니다(상증법 시행령 제24조①1호). 계약서 날짜만이 아니라 <b>등기 일정</b>을 공시일 전에 맞추세요(<a href="/column/178-gift-date-and-return-per-date.html">칼럼 178</a>).</li>
<li>공시지가로 신고했더라도 세무서가 <b>감정평가</b>를 거쳐 시가로 다시 평가할 수 있습니다. 이 경우 늘어난 세금은 내지만 일정 요건에서 가산세는 면제됩니다(<a href="/column/165-valuation-difference-penalty-exemption.html">칼럼 165</a>).</li>
<li>개발 예정지처럼 값이 크게 오를 땅은 공시지가보다 <b>감정평가로 신고</b>해 두는 편이 나중에 팔 때 양도세(취득가액)에 유리할 수 있습니다(<a href="/column/125-gifted-property-acquisition-price.html">칼럼 125</a>).</li>
<li>증여일 이후 3개월 안에 <b>그 땅을 팔거나 감정</b>을 받으면 그 가격이 시가가 될 수 있습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 토지이용계획확인서·<b>올해와 작년 개별공시지가</b> 열람</li>
<li>☐ 근처 비슷한 땅의 <b>최근 매매사례</b> 확인</li>
<li>☐ 증여계약서 작성·<b>등기 접수일</b> 계획</li>
<li>☐ 증여일이 속하는 달 말일부터 <b>3개월 안</b> 증여세 신고</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기사항증명서·토지대장</td><td>면적·지목·소유 관계</td></tr>
<tr><td>개별공시지가 확인서</td><td>공시 전·후 가액 비교</td></tr>
<tr><td>10년 안 증여 내역</td><td>합산·공제 잔액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe08a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d4f5c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">시세 없는 땅 증여</div><div class="t">5월 31일 전후로<br>세금이 달라요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 고객님</div><div class="say">아버지 시골 밭을<br>증여받으려고 해요.<br><span class="mk">언제가 좋을까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공시지가가 오른다면<br><span class="hl">새 공시 전</span>이 유리해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">공시 일정 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">해마다 바뀌는 기준시가</div><div class="h1" style="margin-top:8px">공시 일정</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-green"><div class="who">개별공시지가(토지)</div><div class="amt" style="font-size:60px">5.31<small>까지</small></div></div>
 <div class="tile t-blue"><div class="who">개별주택가격</div><div class="amt" style="font-size:60px">4.30<small>까지</small></div></div>
 <div class="tile t-blue"><div class="who">공동주택가격</div><div class="amt" style="font-size:60px">4.30<small>까지</small></div></div>
 <div class="tile t-red"><div class="who">적용 가격</div><div class="amt" style="font-size:48px">증여일 현재</div></div>
</div>
{FT(3, True, '부동산공시법 시행령 제21조·제38조·제43조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">근처 비슷한 땅이<br>석 달 전에 팔렸어도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공시지가로 신고된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 평가기간 안 <b style="font-weight:900">매매사례 등 시가</b>가<br>있으면 그 가격이 먼저입니다</div>
{FT(4, True, '상증법 제60조, 시행령 제49조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">밭 1,000㎡, ㎡당 50만→55만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>공시 전 증여</small><b style="color:#2fa36b;font-size:54px">7,760만</b></div><div class="op">vs</div><div class="bx"><small>공시 후 증여</small><b style="font-size:54px">8,730만</b></div></div>
<div class="total" style="top:610px"><small>성인 자녀·공제 5천만·신고세액공제 3%</small><b>970만 원 차이</b><span>공시지가가 오르는 땅일 때</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">내리는 땅이라면<br><b style="color:#e0463c">공시 후 증여가 유리</b></div>
{FT(5, True, '상증법 제53조·제56조·제69조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것만은 꼭</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">증여일은<br><span style="color:#1b5fa8">등기 접수일</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">세무서가<br><span style="color:#1f8a57">감정평가로 다시 평가 가능</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">개발 예정지는<br><span style="color:#c0392b">감정 신고도 검토</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">공시지가 열람부터 해 보세요!</div>
{FT(6, True, '상증법 제61조①1호, 시행령 제50조⑥')}</div>""",
CTA('땅 증여를 계획하신다면,', '<span class="hl">증여 시기</span>부터 확인!', '2026.12.25'),
]
