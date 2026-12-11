import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 317
SLUG = 'oligopolistic-shareholder-deemed-acquisition-tax'
CAT = '취득세·법인'
DATE = '2026-12-11'
TITLE = '가족 법인 주식을 더 사서 50%를 넘기면 취득세가 나옵니다 — 과점주주 간주취득세, 법인 부동산 장부가액 × 지분율 × 2%, 처음 넘으면 가진 지분 전체·이후엔 늘어난 만큼, 설립 때부터 과점주주면 과세 안 함, 60일 안 신고'
DESC = '비상장법인의 주식을 사거나 증자로 본인과 특수관계인 지분 합계가 50%를 넘는 과점주주가 되면, 그 법인이 가진 부동산 등을 지분만큼 취득한 것으로 보아 취득세를 냅니다(지방세법 제7조⑤). 과세표준은 법인 장부상 부동산 등 총가액 × 지분율이고 세율은 중과기준세율 2%입니다(제10조의6④, 제15조②3호). 처음 과점주주가 되면 가진 지분 전체, 이미 과점주주라면 늘어난 지분만 과세되며(시행령 제11조), 법인 설립 때 받은 주식으로 과점주주가 된 경우는 과세하지 않습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '지방세법 제6조19호·제7조⑤·제10조의6④·제15조②3호, 시행령 제10조의2·제11조, 지방세기본법 제46조'
TAGS = ['과점주주', '간주취득세', '가족법인', '주식양수', '취득세', '부산세무사']
ALTS = ['과점주주 간주취득세 (표지)', '과점주주 간주취득세 (상담 질문)', '과점주주 간주취득세 (과점주주란)', '과점주주 간주취득세 (O·X 퀴즈)', '과점주주 간주취득세 (계산)', '과점주주 간주취득세 (과세 범위)', '과점주주 간주취득세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
"동업자 지분을 정리하려고 주식을 사 왔는데, 몇 달 뒤 구청에서 <b>취득세</b>를 내라는 고지서가 왔습니다. 저는 부동산을 산 적이 없는데요?" — 법인 대표님들께 의외로 자주 듣는 이야기입니다. 부동산을 가진 법인의 주식을 사서 가족 지분이 <b>50%를 넘으면</b>, 법인이 가진 부동산을 주주가 산 것으로 보고 취득세를 매기는 <b>과점주주 간주취득세</b> 때문입니다. 이 글은 가족 법인 등 <b>비상장법인</b>을 기준으로 설명드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>주식을 사거나 증자를 받아 <b>본인 + 특수관계인 지분이 50%를 넘으면</b>(과점주주) 법인 부동산 등을 지분만큼 <b>취득한 것으로 봅니다</b>.</li><li>세금 = <b>법인 장부상 부동산 등 총가액 × 지분율 × 2%</b>(중과기준세율). 처음 과점주주가 되면 <b>가진 지분 전체</b>, 이미 과점주주이면 <b>늘어난 지분만</b> 과세됩니다.</li><li><b>법인 설립 때</b> 받은 주식으로 과점주주가 된 경우는 과세하지 않습니다. 과점주주가 된 날부터 <b>60일 안에 신고·납부</b>합니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세법 제7조⑤·제10조의6④·제15조②3호·제20조①, 같은 법 시행령 제10조의2·제11조, 지방세기본법 제46조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 40%, 친구분이 60%를 가진 회사입니다. 제가 친구분 지분 20%를 사면 취득세가 나온다는데 정말인가요?"</div>

<h2>1. 과점주주란 누구인가요</h2>
<p>주주 1명과 그 특수관계인(친족, 경영지배 관계에 있는 법인 등 시행령으로 정한 사람)의 주식을 <b>모두 합해 발행주식총수의 50%를 넘고</b>, 그 권리를 실제로 행사하는 사람들을 말합니다(지방세기본법 제46조2호, 지방세법 시행령 제10조의2). 그래서 <b>본인 지분이 적어도 가족 지분을 합해 50%를 넘으면</b> 과점주주가 됩니다.</p>

<h2>2. 언제, 얼마나 과세되나요</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>취득으로 보는 지분</th><th>근거</th></tr>
<tr><td>과점주주가 아니던 주주가 주식 매수·증자로 <b>처음</b> 과점주주가 됨</td><td>그날 현재 가진 <b>지분 전체</b></td><td>시행령 제11조①</td></tr>
<tr><td>이미 과점주주인데 지분이 더 늘어남</td><td><b>늘어난 지분만</b>(예전 최고 비율을 넘는 부분만)</td><td>시행령 제11조②</td></tr>
<tr><td>과점주주였다가 50% 이하로 내려간 뒤 다시 과점주주가 됨</td><td>예전 과점주주 때 비율보다 <b>늘어난 부분만</b></td><td>시행령 제11조③</td></tr>
<tr><td><b>법인 설립 때</b> 발행한 주식으로 과점주주가 됨</td><td>취득으로 보지 않음(과세 없음)</td><td>지방세법 제7조⑤</td></tr>
</table></div>
<ul>
<li><b>과세표준</b>: 법인 결산서·장부상 <b>부동산 등(토지·건물·차량·회원권 등) 총가액</b> ÷ 총주식수 × 과점주주가 취득한 주식수(제10조의6④)</li>
<li><b>세율</b>: 중과기준세율 <b>2%</b>(제6조19호, 제15조②3호). 다만 대도시 안 법인 본점 사업용 부동산 등 중과 대상이면 더 높은 비율이 적용될 수 있습니다(제15조② 단서).</li>
<li><b>신고·납부</b>: 과점주주가 된 날(취득일)부터 <b>60일 이내</b>, 부동산 소재지 시·군·구에(제20조①). 과점주주끼리는 <b>연대납세의무</b>가 있습니다(제7조⑤ 후단).</li>
</ul>

<h2>3. 계산 예시</h2>
<p>A법인(비상장, 발행주식 10,000주)의 장부상 부동산 등 총가액이 <b>20억 원</b>이고, 아버지가 40%, 특수관계 없는 지인이 60%를 갖고 있습니다. 아들이 지인 지분 20%를 사면 아버지와 아들(특수관계인) 합계가 <b>60%</b>가 되어 처음 과점주주가 됩니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>취득으로 보는 지분</td><td>처음 과점주주 → 가족 지분 전체 60%</td><td>—</td></tr>
<tr><td>과세표준</td><td>20억 원 × 60%</td><td>1,200,000,000</td></tr>
<tr><td><b>취득세</b></td><td>× 2%</td><td><b>24,000,000</b></td></tr>
<tr><td>이후 지분이 70%로 늘면</td><td>20억 원 × 10% × 2% (늘어난 10%만)</td><td>4,000,000</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 취득세 본세 기준이며, 함께 부과될 수 있는 세목과 중과 여부는 법인 소재지·자산 내용에 따라 따로 확인해야 합니다. 주식을 가족에게 싸게 넘기는 경우 증여세 문제(<a href="/column/18-related-party-low-price-sale.html">칼럼 18</a>)와 비상장주식 평가(<a href="/column/63-unlisted-stock-valuation.html">칼럼 63</a>)도 함께 보셔야 합니다.</p>

<h2>4. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 주식을 사기 전에 <b>가족·관계회사 지분을 모두 합한 비율</b>을 계산해 보았다.</li>
<li>☐ 법인이 가진 <b>부동산·차량·회원권</b> 등 취득세 과세대상과 장부가액을 확인했다.</li>
<li>☐ 거래 후 지분이 <b>50%를 넘는지</b>, 이미 넘었다면 <b>예전 최고 비율</b>보다 늘어나는지 확인했다.</li>
<li>☐ 과점주주가 되었다면 <b>60일 안 신고</b> 일정을 잡았다.</li>
</ul>
<p>지분 정리는 양도세·증여세·취득세가 한꺼번에 얽히는 일이 많습니다. 계약 전에 순서와 비율을 함께 설계해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>주주명부(거래 전·후)</td><td>특수관계인 지분 합계, 과거 최고 비율</td></tr>
<tr><td>최근 결산 재무제표·고정자산 명세</td><td>부동산·차량 등 장부가액</td></tr>
<tr><td>주식 양수도 계약서·증자 내역</td><td>과점주주가 된 날, 취득 주식수</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">주식만 샀는데 취득세?</div><div class="t">과점주주<br>간주취득세</div><div class="series">부가세·기타 series 25편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 대표님</div><div class="say">주식만 샀는데<br>왜 <span class="mk">취득세</span><br>고지서가 왔죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">가족 지분이 <span class="hl">50% 초과</span>면<br>법인 부동산을 산 걸로 봐요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">과점주주란 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">과점주주란</div><div class="h1" style="margin-top:8px">가족 합계 50% 초과</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">본인 + 친족 등<br><span style="color:#1f8a57">특수관계인 지분 합산</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">합계가<br><span style="color:#1b5fa8">50%를 넘으면</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">법인 부동산 등을<br><span style="color:#c0392b">지분만큼 취득 간주</span></div></div>
</div>
{FT(3, True, '지방세법 제7조⑤, 지방세기본법 제46조')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">법인을 세울 때부터<br>가족이 100%라면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">취득세가 나온다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">설립 때 주식</b>으로 과점주주가<br>된 경우는 취득으로 보지 않아요.</div>
{FT(4, True, '지방세법 제7조⑤')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">법인 부동산 20억 · 가족 60% (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">취득세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>20억 × 60%</small><b style="color:#3d8bff;font-size:60px">12억</b></div><div class="op">×</div><div class="bx"><small>중과기준세율</small><b style="color:#ff5c8a;font-size:60px">2%</b></div></div>
<div class="total" style="top:610px"><small>처음 과점주주가 되면</small><b>취득세 2,400만 원</b><span>가진 지분 전체 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">이후 70%로 늘면</b><br>늘어난 10%만<br>400만 원</div>
{FT(5, True, '지방세법 제10조의6④·제15조②3호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">어디까지 과세될까</div><div class="h1" style="margin-top:8px">과세 범위</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">처음 과점주주<br><span style="color:#1f8a57">가진 지분 전체</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">이미 과점주주<br><span style="color:#1b5fa8">늘어난 지분만</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">과점주주가 된 날부터<br><span style="color:#c0392b">60일 안 신고</span></div></div>
</div>
{FT(6, True, '지방세법 시행령 제11조, 지방세법 제20조①')}</div>''',
CTA('주식 사기 전에', '<span class="hl">지분율</span> 확인!'),
]
