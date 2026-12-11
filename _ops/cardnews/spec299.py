import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 299
SLUG = 'artwork-cultural-heritage-inheritance-payment-in-kind'
CAT = '상속세'
DATE = '2026-12-11'
TITLE = '부모님이 남기신 그림·문화유산으로 상속세를 낼 수 있습니다 — 미술품·문화유산 물납, 납부세액 2천만 원 초과 + 금융재산보다 많을 때 신청, 문화체육관광부 요청과 세무서 허가, 그림은 전문기관 2곳 감정 평균으로 평가'
DESC = '상속재산에 지정 문화유산이나 회화·판화·조각·공예·서예 등 미술품(부동산 제외)이 있으면 상속세 납부세액이 2천만 원을 넘고 금융재산가액보다 많을 때 그 문화유산 등으로 상속세를 물납하겠다고 신청할 수 있습니다. 세무서가 문화체육관광부에 통보하고, 문체부가 역사적·예술적 가치를 인정해 요청하면 세무서가 국고 손실 위험을 따져 허가합니다. 물납 한도는 해당 문화유산 등의 가액에 대한 상속세입니다. 상증법 제73조의2, 시행령 제52조·제75조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '상증법 제73조의2, 시행령 제52조②·제75조의2'
TAGS = ['미술품물납', '문화유산물납', '상속세납부', '그림상속', '상속재산평가', '부산세무사']
ALTS = ['미술품·문화유산 물납 (표지)', '미술품·문화유산 물납 (상담 질문)', '미술품·문화유산 물납 (대상)', '미술품·문화유산 물납 (O·X 퀴즈)', '미술품·문화유산 물납 (요건)', '미술품·문화유산 물납 (절차)', '미술품·문화유산 물납 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님께서 오래 모으신 <b>그림이나 도자기</b>가 상속재산에 있으면 상속세가 크게 늘어나는데, 현금은 부족한 경우가 있습니다. <b>"그림을 팔지 않고 그대로 나라에 드리고 상속세를 낼 수는 없나요?"</b> 요건을 갖추면 <b>미술품·문화유산으로 상속세를 물납</b>할 수 있습니다. 오늘은 이 제도를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속재산에 <b>지정·등록 문화유산</b>이나 <b>회화·판화·조각·공예·서예 등 미술품</b>(부동산 제외)이 있으면 그것으로 상속세를 내겠다고 신청할 수 있습니다.</li><li>요건은 상속세 납부세액이 <b>2천만 원 초과</b>이고 <b>금융재산가액보다 많을 것</b>입니다. 물납 가능 금액은 그 문화유산 등의 가액에 해당하는 상속세까지입니다.</li><li>신청하면 세무서가 <b>문화체육관광부</b>에 알리고, 문체부가 가치를 인정해 <b>요청</b>해야 세무서가 <b>허가</b>합니다. 신청만으로 확정되지는 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제73조의2, 같은 법 시행령 제52조②·제75조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 남기신 그림 때문에 상속세가 수억 원 늘었는데, 예금은 얼마 없습니다. 그림으로 낼 수 있을까요?"</div>

<h2>1. 어떤 재산이 대상인가요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>문화유산</td><td>「문화유산의 보존 및 활용에 관한 법률」에 따라 <b>지정된</b> 유형문화유산·민속문화유산, 「근현대문화유산의 보존 및 활용에 관한 법률」에 따라 <b>등록된</b> 문화유산</td></tr>
<tr><td>미술품</td><td><b>회화, 판화, 조각, 공예, 서예</b> 등 미술품</td></tr>
<tr><td>제외</td><td><b>부동산</b>은 이 물납 대상에서 빠집니다</td></tr>
</table></div>
<p class="small">※ 시행령 제75조의2①.</p>

<h2>2. 신청 요건과 한도</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>요건 ①</td><td>상속세 납부세액이 <b>2천만 원 초과</b></td><td>법 제73조의2①1호</td></tr>
<tr><td>요건 ②</td><td>상속세 납부세액이 상속재산 중 <b>금융재산가액</b>(사전증여 합산액 제외)보다 많을 것</td><td>법 제73조의2①2호</td></tr>
<tr><td>한도</td><td>물납에 충당할 수 있는 문화유산 등의 <b>가액에 대한 상속세 납부세액</b>까지</td><td>법 제73조의2⑤</td></tr>
<tr><td>한도 제외</td><td>상속개시 후 신청 전까지 정당한 사유 없이 시행령 제75조의4①에서 정한 사유에 해당하게 된 문화유산 등의 몫은 제외</td><td>시행령 제75조의2⑤</td></tr>
</table></div>
<p>예를 들어 상속세 납부세액이 <b>5억 원</b>, 상속재산 중 예금 등 금융재산이 <b>1억 원</b>이라면 ① 2천만 원 초과, ② 금융재산보다 많음 두 요건을 모두 갖춰 물납을 신청할 수 있습니다(가상 사례).</p>

<h2>3. 절차</h2>
<div class="tbl"><table>
<tr><th>순서</th><th>내용</th></tr>
<tr><td>① 신청</td><td>상속세 과세표준 신고(수정신고·기한 후 신고 포함) 때 <b>물납신청서</b>를 함께 제출(결정 통지를 받은 경우 납부기한까지)</td></tr>
<tr><td>② 통보</td><td>세무서는 신청을 받은 날부터 <b>2주 안에</b> 문화체육관광부장관에게 통보</td></tr>
<tr><td>③ 요청</td><td>문체부가 역사적·학술적·예술적 가치 등으로 물납이 필요하다고 인정하면 세무서에 물납 <b>요청</b></td></tr>
<tr><td>④ 허가</td><td>세무서가 <b>국고 손실 위험</b>이 크지 않다고 인정하면 물납 허가</td></tr>
</table></div>
<p class="small">※ 법 제73조의2②~④, 시행령 제75조의2③·④, 제67조①. 문체부가 요청하지 않거나 허가되지 않으면 현금 납부나 연부연납(<a href="/column/24-inheritance-tax-installment.html">칼럼 24</a>)을 준비해야 하므로 자금 계획을 함께 세워 두셔야 합니다. 지정문화유산 등을 계속 보유하는 경우의 상속세 징수유예는 <a href="/column/259-cultural-heritage-inheritance-tax-deferral.html">칼럼 259</a>를 참고하세요.</p>

<h2>4. 그림은 얼마로 평가하나요</h2>
<p>판매용이 아닌 서화·골동품 등 미술품은 시가를 알기 어려우면 분야별로 <b>2곳 이상의 전문감정기관이 감정한 가액의 평균액</b>으로 평가합니다. 다만 그 금액이 국세청장이 위촉한 3인 이상 전문가로 구성된 <b>감정평가심의회</b>의 감정가액보다 낮으면 심의회 감정가액으로 합니다(시행령 제52조②2호). 상속세 신고 단계에서 감정을 제대로 받아 두어야 물납 가액과 세액이 함께 정리됩니다.</p>

<h2>5. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 상속재산에 있는 미술품·문화유산 목록과 <b>보관 상태</b>를 정리했다.</li>
<li>☐ 전문감정기관 <b>2곳 이상 감정</b>을 준비했다.</li>
<li>☐ 상속세 납부세액이 <b>2천만 원 초과</b>이고 <b>금융재산보다 많은지</b> 계산했다.</li>
<li>☐ 허가가 나지 않을 경우를 대비해 <b>연부연납·분납</b> 계획도 세웠다.</li>
</ul>
<p>미술품 상속은 평가와 납부 방법을 함께 설계해야 합니다. 상속세 신고 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>미술품·문화유산 목록·사진·구입 자료</td><td>물납 대상·평가</td></tr>
<tr><td>문화유산 지정·등록 서류</td><td>대상 여부</td></tr>
<tr><td>상속재산 전체 목록(특히 예금·주식 등 금융재산)</td><td>요건 ② 판단</td></tr>
<tr><td>전문감정기관 감정서</td><td>상속재산가액</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">미술품·문화유산 물납</div><div class="t">그림으로<br>상속세를 낸다?</div><div class="series">상속세 절세 series 13편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">윤○○ 님</div><div class="say">아버지 <span class="mk">그림</span> 때문에<br>상속세가 늘었어요.<br>그림으로 낼 수 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건이 맞으면<br><span class="hl">물납 신청</span> 가능해요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>''',
# 3 대상
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">물납할 수 있는 것</div><div class="h1" style="margin-top:8px">대상 재산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">지정·등록<br><span style="color:#1f8a57">문화유산</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">회화·판화·조각<br><span style="color:#1b5fa8">공예·서예 등 미술품</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">부동산은<br><span style="color:#c0392b">제외</span></div></div>
</div>
{FT(3, True, '상증법 시행령 제75조의2①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">물납을 신청하면<br>바로 그림으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">납부 끝?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">문체부 요청</b>과<br><b style="font-weight:900">세무서 허가</b>가 있어야 해요.</div>
{FT(4, True, '상증법 제73조의2③④')}</div>''',
# 5 요건
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">두 가지를 모두 갖춰야 해요</div><div class="h1" style="font-size:62px;margin-top:6px">신청 요건</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>납부세액</small><b style="color:#2fa36b;font-size:60px">2천만 초과</b></div><div class="op">+</div><div class="bx"><small>금융재산</small><b style="color:#ff5c8a;font-size:60px">보다 많음</b></div></div>
<div class="total" style="top:610px"><small>물납 한도</small><b>그 미술품 몫 상속세</b><span>문화유산 등 가액에 대한 납부세액까지</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">예시(가상)</b><br>세액 5억 · 금융재산 1억<br>→ 신청 가능</div>
{FT(5, True, '상증법 제73조의2①⑤')}</div>''',
# 6 절차
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">신고 때 신청서 함께</div><div class="h1" style="margin-top:8px">물납 절차</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">상속세 신고 때<br><span style="color:#1f8a57">물납신청서 제출</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세무서 → 문체부<br><span style="color:#1b5fa8">2주 안 통보</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">문체부 요청 →<br><span style="color:#c0392b">세무서 허가</span></div></div>
</div>
{FT(6, True, '상증법 제73조의2②~④, 시행령 제75조의2③④')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '상속세 신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">물납</span> 검토!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
