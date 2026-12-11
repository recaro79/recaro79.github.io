import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 278
SLUG = 'commercial-presale-right-transfer-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '상가 분양권을 프리미엄 받고 파신다면 — 부동산을 취득할 수 있는 권리, 1년 미만 50%·2년 미만 40%·2년 이상 기본세율, 장기보유특별공제 없음, 주택 분양권(60~70%)과 다릅니다'
DESC = '상가 등 주택이 아닌 건물의 분양권은 소득세법상 "부동산을 취득할 수 있는 권리"로 양도소득세 과세 대상입니다. 보유기간 1년 미만이면 50%, 1년 이상 2년 미만이면 40%, 2년 이상이면 기본세율(6~45%)을 적용하며, 장기보유특별공제는 받을 수 없습니다. 주택 공급계약에 따른 주택 분양권은 보유기간과 관계없이 60%(1년 미만 70%)가 적용되는 것과 다릅니다. 양도일이 속하는 달 말일부터 2개월 안에 예정신고합니다. 소득세법 제88조·제94조·제95조·제104조·제105조, 시행령 제152조의5 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제94조①2호가목·제95조②·제104조①'
TAGS = ['상가분양권', '분양권양도세', '프리미엄', '양도소득세', '단기세율', '부산세무사']
ALTS = ['상가 분양권 양도세 (표지)', '상가 분양권 양도세 (상담 질문)', '상가 분양권 양도세 (세율)', '상가 분양권 양도세 (O·X 퀴즈)', '상가 분양권 양도세 (계산)', '상가 분양권 양도세 (주의할 점)', '상가 분양권 양도세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
신도시나 재개발 지역 상가를 분양받았다가 입주 전에 <b>프리미엄을 받고 분양권을 넘기는</b> 경우가 있습니다. 이때 <b>"아파트 분양권처럼 세금이 60~70%인가요?"</b>라는 질문을 많이 받습니다. 상가 분양권은 주택 분양권과 세율이 다릅니다. 오늘은 상가 분양권 양도세를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상가 등 주택이 아닌 건물의 분양권은 <b>부동산을 취득할 수 있는 권리</b>로 양도소득세 대상입니다.</li><li>세율은 보유기간 <b>1년 미만 50%</b>, <b>2년 미만 40%</b>, <b>2년 이상 기본세율(6~45%)</b>이며, <b>장기보유특별공제는 없습니다</b>.</li><li>주택 분양권은 보유기간과 관계없이 <b>60%(1년 미만 70%)</b>라는 점이 다릅니다. 양도한 달 말일부터 <b>2개월 안</b>에 예정신고합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제88조·제94조·제95조·제104조·제105조, 시행령 제152조의5 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"상가 분양권을 1년 반 만에 프리미엄 5천만 원을 받고 팔게 됐습니다. 세금이 얼마인가요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>김○○ 님(가칭)은 부산의 한 신축 건물 1층 상가를 분양받아 계약금·중도금을 낸 뒤, <b>1년 6개월</b> 만에 분양권을 넘기면서 <b>프리미엄 5,000만 원</b>(양도차익, 필요경비 차감 후)을 받았습니다. 보유기간에 따라 세금이 어떻게 달라지는지 비교해 보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 상가 분양권과 주택 분양권 비교</h2>
<div class="tbl"><table>
<tr><th>보유기간</th><th>상가 등 비주택 분양권</th><th>주택 분양권</th><th>근거</th></tr>
<tr><td>1년 미만</td><td><b>50%</b></td><td>70%</td><td>소득세법 제104조①3호</td></tr>
<tr><td>1년 이상 2년 미만</td><td><b>40%</b></td><td>60%</td><td>제104조①2호</td></tr>
<tr><td>2년 이상</td><td><b>기본세율 6~45%</b></td><td>60%</td><td>제104조①1호</td></tr>
<tr><td>장기보유특별공제</td><td>없음</td><td>없음</td><td>제95조②</td></tr>
</table></div>
<p>세법상 "분양권"은 주택법·건축물분양법 등에 따른 <b>주택 공급계약</b>으로 주택을 공급받을 지위를 말합니다(제88조제10호, 시행령 제152조의5). 상가 분양권은 여기에 해당하지 않고 일반 "부동산을 취득할 수 있는 권리"(제94조①2호가목)로 과세됩니다. 오피스텔 분양권은 용도와 해석에 따라 판단이 달라질 수 있어 따로 확인이 필요합니다.</p>

<h2>2. 김○○ 님 사례 — 보유기간별 세금</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>1년 미만</th><th>1년 6개월(사례)</th><th>2년 이상</th></tr>
<tr><td>양도차익</td><td>50,000,000</td><td>50,000,000</td><td>50,000,000</td></tr>
<tr><td>기본공제</td><td>△2,500,000</td><td>△2,500,000</td><td>△2,500,000</td></tr>
<tr><td>과세표준</td><td>47,500,000</td><td>47,500,000</td><td>47,500,000</td></tr>
<tr><td>세율</td><td>50%</td><td>40%</td><td>기본세율</td></tr>
<tr><td><b>양도소득세</b></td><td><b>23,750,000</b></td><td><b>19,000,000</b></td><td><b>5,865,000</b></td></tr>
</table></div>
<p>보유기간이 2년을 넘기면 세금이 크게 줄어듭니다. 보유기간은 분양권(권리)을 취득한 날부터 양도일까지로 계산하며(취득일은 계약 내용에 따라 확인이 필요합니다), 지방소득세(10%)는 별도입니다(<a href="/column/174-capital-gains-local-income-tax.html">칼럼 174</a>).</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 분양받은 건물이 <b>주택인지 상가(비주택)인지</b> 분양계약서로 확인했다.</li>
<li>☐ <b>권리 취득일부터 양도일까지</b> 보유기간이 1년·2년을 넘는지 계산했다.</li>
<li>☐ 계약서상 금액을 낮춰 쓰면 <b>비과세·감면 제한과 가산세</b> 문제가 생깁니다(<a href="/column/143-false-contract-exemption-limit.html">칼럼 143</a>).</li>
<li>☐ 양도한 달 말일부터 <b>2개월 안 예정신고</b>를 준비했다(<a href="/column/50-capital-gains-preliminary-return.html">칼럼 50</a>).</li>
</ul>
<p>분양권은 보유기간 며칠 차이로 세율이 크게 바뀝니다. 매도 시점을 정하기 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>분양계약서·계약금·중도금 납입 내역</td><td>취득일·취득가액</td></tr>
<tr><td>분양권 전매 계약서</td><td>양도가액·양도일</td></tr>
<tr><td>중개수수료 등 영수증</td><td>필요경비</td></tr>
<tr><td>건축물 용도 자료</td><td>주택·비주택 구분</td></tr>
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
<img class="ch" src="ch/smile-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상가 분양권 프리미엄</div><div class="t">2년 넘기면<br>세금이 확 줄어요</div><div class="series">양도세 절세 series 26편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 님</div><div class="say">상가 분양권도<br>아파트처럼<br><span class="mk">60~70%</span>인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">상가는<br><span class="hl">50%·40%·기본세율</span></div></div>
<img class="ch" src="ch/wink-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">세율 보기 →</div>
{FT(2, False)}</div>''',
# 3 세율
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상가 등 비주택 분양권</div><div class="h1" style="margin-top:8px">보유기간별 세율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">1년 미만<br><span style="color:#c0392b">50%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">1년 이상 2년 미만<br><span style="color:#1b5fa8">40%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2년 이상<br><span style="color:#1f8a57">기본세율 6~45%</span></div></div>
</div>
{FT(3, True, '소득세법 제104조①1~3호')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">상가 분양권을<br>3년 넘게 가지면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">장특공을 받는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 분양권은 토지·건물이 아니라<br><b style="font-weight:900">장기보유특별공제가 없어요.</b></div>
{FT(4, True, '소득세법 제95조②')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">프리미엄 5,000만 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">보유기간별 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1년 6개월 · 40%</small><b style="color:#ff5c8a">1,900만</b></div><div class="op">→</div><div class="bx"><small>2년 이상</small><b style="color:#2fa36b">587만</b></div></div>
<div class="total" style="top:610px"><small>과세표준 4,750만 원</small><b>약 1,313만 원 차이</b><span>1년 미만이면 2,375만 원(50%)</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 기본공제 250만 원<br>· 지방소득세 별도</div>
{FT(5, True, '소득세법 제103조·제104조①')}</div>''',
# 6 주의
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">이것만은 꼭</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">주택 분양권은<br><span style="color:#c0392b">60%·70%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">보유기간<br><span style="color:#1b5fa8">취득일~양도일</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">예정신고<br><span style="color:#1f8a57">양도 월말부터 2개월</span></div></div>
</div>
{FT(6, True, '소득세법 제88조⑩·제105조①')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '분양권 매도 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">보유기간</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
