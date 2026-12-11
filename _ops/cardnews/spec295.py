import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 295
SLUG = 'demolished-building-land-sale-expenses'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '낡은 건물을 헐고 땅만 파신다면 — 처음부터 땅만 쓰려고 샀다면 철거한 건물값과 철거비도 토지 양도세 필요경비, 철거 후 5년(2025.3.21. 이후 양도분)은 비사업용 토지로 보지 않는 기간'
DESC = '토지만 이용할 목적으로 토지와 건물을 함께 산 뒤 건물을 헐고 토지만 양도하면, 철거한 건물의 취득가액과 철거비용에서 고철 등 잔존물 처분가액을 뺀 금액을 토지 양도소득세 필요경비로 넣을 수 있습니다(소득세법 기본통칙 97-0…8, 국세청 해석). 처음부터 토지만 쓸 목적이었는지는 사실판단 사항입니다. 또 건축물이 철거된 토지는 철거일부터 5년(2025.3.21. 이후 양도분) 동안 비사업용 토지로 보지 않습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제97조, 시행령 제163조, 시행규칙 제79조·제83조의5, 기본통칙 97-0…8'
TAGS = ['건물철거', '철거비용', '필요경비', '토지양도세', '비사업용토지', '부산세무사']
ALTS = ['건물 철거 후 토지 양도 (표지)', '건물 철거 후 토지 양도 (상담 질문)', '건물 철거 후 토지 양도 (필요경비)', '건물 철거 후 토지 양도 (O·X 퀴즈)', '건물 철거 후 토지 양도 (세금 비교)', '건물 철거 후 토지 양도 (비사업용 토지)', '건물 철거 후 토지 양도 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
신축이나 주차장 용도로 쓰려고 <b>낡은 건물이 딸린 땅</b>을 사서 건물을 헐었는데, 계획이 바뀌어 땅만 파시는 경우가 있습니다. 이때 <b>"헐어 버린 건물값과 철거비는 그냥 날린 돈인가요?"</b>라는 질문을 받습니다. 요건이 맞으면 토지 양도소득세의 필요경비로 넣을 수 있습니다. 오늘은 그 기준을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>처음부터 토지만 쓸 목적</b>으로 토지·건물을 함께 사서 건물을 헐고 토지만 팔면, <b>철거한 건물의 취득가액 + 철거비용 − 잔존물 처분가액</b>을 필요경비로 넣습니다.</li><li>처음부터 토지만 쓸 목적이었는지는 <b>사실판단</b> 사항이라 취득 당시 계획을 보여 주는 자료가 중요합니다.</li><li>건축물이 철거된 토지는 <b>철거일부터 5년</b>(2025년 3월 21일 이후 양도분) 동안 비사업용 토지로 보지 않는 기간에 들어갑니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제97조, 시행령 제163조③, 시행규칙 제79조①·제83조의5①9호, 소득세법 기본통칙 97-0…8 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"창고를 헐고 새로 지으려다 계획을 접고 땅만 팝니다. 헐어 버린 창고값도 경비가 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>최○○ 님(가칭)은 2024년 3월 물류창고를 지어 쓰려고, 낡은 창고가 있는 땅을 <b>5억 원</b>(토지 4억 2천만 원, 건물 8천만 원으로 구분)에 샀습니다. 산 직후 창고를 헐었고 철거비로 <b>2천만 원</b>을 썼으며, 고철을 팔아 <b>3백만 원</b>을 받았습니다. 2026년 12월 계획을 접고 토지를 <b>8억 원</b>에 팔았고, 중개수수료는 <b>8백만 원</b>입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다. 비사업용 토지에 해당하지 않고 기본세율(보유 2년 이상)이 적용되며, 다른 양도 건은 없다고 가정했습니다.</p>

<h2>1. 필요경비로 넣을 수 있는 금액</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>금액(원)</th></tr>
<tr><td>토지 취득가액</td><td>420,000,000</td></tr>
<tr><td>철거한 건물의 취득가액</td><td>80,000,000</td></tr>
<tr><td>철거비용</td><td>20,000,000</td></tr>
<tr><td>잔존물(고철) 처분가액</td><td>△3,000,000</td></tr>
<tr><td>양도비(중개수수료)</td><td>8,000,000</td></tr>
<tr><td><b>필요경비 합계</b></td><td><b>525,000,000</b></td></tr>
</table></div>
<p>소득세법 기본통칙 97-0…8은 "토지만을 이용하기 위하여 토지와 건물을 함께 취득한 후 해당 건물을 철거하고 토지만을 양도하는 경우 철거된 건물의 취득가액과 철거비용의 합계액에서 철거 후 남아있는 시설물의 처분가액을 차감한 잔액을 양도자산의 필요경비로 산입한다"고 정하고 있습니다. 국세청도 같은 취지로 회신하면서, 여기서 토지의 이용 편의란 <b>당초부터 건물을 철거해 토지만 이용하려는 목적이었음이 명백한 경우</b>를 말하고 해당 여부는 사실판단할 사항이라고 했습니다(서면인터넷방문상담5팀-1594, 2007.5.17. / 상속증여세과-483, 2013.8.16.).</p>

<h2>2. 세금 비교</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>건물값·철거비 인정</th><th>인정 안 될 때</th></tr>
<tr><td>필요경비</td><td>525,000,000원</td><td>428,000,000원</td></tr>
<tr><td>양도차익</td><td>275,000,000원</td><td>372,000,000원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>272,500,000원</td><td>369,500,000원</td></tr>
<tr><td>양도소득세</td><td>83,610,000원</td><td>121,860,000원</td></tr>
<tr><td>지방소득세 포함</td><td><b>91,971,000원</b></td><td><b>134,046,000원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 보유기간 3년 미만이라 장기보유특별공제는 없습니다. 차이는 지방소득세 포함 약 4,208만 원입니다.</p>

<h2>3. 비사업용 토지 판정 — 철거 후 5년</h2>
<p>건물을 헐면 땅이 나대지가 되어 비사업용 토지(세율 10%p 가산)가 될까 걱정하시는데, 소득세법 시행규칙 제83조의5제1항제9호는 <b>건축물이 멸실·철거되거나 무너진 토지</b>를 그날부터 <b>5년</b> 동안 비사업용 토지로 보지 않는 기간으로 정하고 있습니다. 이 5년은 2025년 3월 21일 개정으로 종전 2년에서 늘어났고, <b>2025년 3월 21일 이후 양도하는 분부터</b> 적용됩니다(같은 규칙 부칙 제4조). 다만 이 기간만으로 끝나는 것은 아니고, 전체 보유기간에 대한 기간 기준(<a href="/column/29-non-business-land.html">칼럼 29</a>)을 함께 따져야 합니다.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 취득 당시 <b>신축·주차장 등 토지 이용 계획</b>을 보여 주는 자료(설계 계약, 건축허가 신청, 사업계획서 등)를 모아 두었다.</li>
<li>☐ 매매계약서에 <b>토지와 건물 가액</b>이 어떻게 나뉘어 있는지 확인했다(<a href="/column/113-land-building-price-allocation.html">칼럼 113</a>).</li>
<li>☐ <b>철거 계약서·세금계산서·이체 내역</b>과 고철 처분 영수증을 보관했다.</li>
<li>☐ 건물을 오래 사용하다가 헐었거나 처음부터 토지만 쓸 목적이었음이 분명하지 않은 경우에는 인정되지 않을 수 있다는 점을 알았다.</li>
</ul>
<p>건물을 헐기 전에 상담받으시면 필요한 증빙을 미리 챙길 수 있습니다. 철거나 매도 계획이 있으시면 편하게 문의해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>취득 매매계약서·등기부등본</td><td>토지·건물 가액, 취득일</td></tr>
<tr><td>건축물대장 말소 내역·철거 계약서·영수증</td><td>철거일·철거비용</td></tr>
<tr><td>설계 계약·건축허가 신청 등 이용 계획 자료</td><td>토지만 이용할 목적</td></tr>
<tr><td>양도 매매계약서·중개수수료 영수증</td><td>양도가액·양도비</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">건물 헐고 땅만 팔 때</div><div class="t">헐어 버린 건물값,<br>경비가 될까요?</div><div class="series">양도세 절세 series 31편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">최○○ 님</div><div class="say">창고를 헐고<br>땅만 팝니다.<br><span class="mk">창고값</span>도 경비인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">처음부터 땅만 쓸<br>목적이었다면 <span class="hl">네!</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">자세히 보기 →</div>
{FT(2, False)}</div>''',
# 3 필요경비
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">토지 양도세 필요경비</div><div class="h1" style="margin-top:8px">이만큼 더해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">+</div><div class="tx">철거한 건물의<br><span style="color:#c0392b">취득가액</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">+</div><div class="tx">철거비용<br><span style="color:#1b5fa8">계약서·영수증 필수</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">−</div><div class="tx">고철 등<br><span style="color:#1f8a57">잔존물 처분가액</span></div></div>
</div>
{FT(3, True, '소득세법 기본통칙 97-0…8')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">건물을 헐기만 하면<br>무조건 건물값이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">경비가 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">처음부터 땅만 쓸 목적</b>이<br>명백해야 해요(사실판단).</div>
{FT(4, True, '국세청 서면5팀-1594(2007.5.17.)')}</div>''',
# 5 세금 비교
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">땅 8억 원에 양도 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>인정되면</small><b style="color:#2fa36b;font-size:60px">9,197만</b></div><div class="op">vs</div><div class="bx"><small>안 되면</small><b style="color:#ff5c8a;font-size:60px">13,405만</b></div></div>
<div class="total" style="top:610px"><small>건물값 8천만·철거비 2천만 원</small><b>약 4,208만 원</b><span>지방소득세 포함 차이</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">필요경비</b><br>5억 2,500만 원<br>(인정 안 되면 4억 2,800만)</div>
{FT(5, True, '소득세법 제97조·제104조')}</div>''',
# 6 비사업용 토지
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">헐고 나서 나대지가 되면?</div><div class="h1" style="margin-top:8px">비사업용 토지</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">철거일부터<br><span style="color:#1f8a57">5년은 제외 기간</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2025.3.21. 이후<br><span style="color:#1b5fa8">양도분부터(종전 2년)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">전체 보유기간<br><span style="color:#c0392b">기간 기준도 확인</span></div></div>
</div>
{FT(6, True, '소득세법 시행규칙 제83조의5①9호, 부칙(2025.3.21.) 제4조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '철거 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">증빙</span> 챙기기!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
