import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 366
SLUG = 'business-growth-fund-bdc-account-9pct-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '기업성장집합투자기구(BDC)에 투자하신다면 — 2027~2029년 전용계좌(1인 1계좌, 납입 1억 원)로 받은 배당소득은 9% 분리과세, 금융소득 종합과세에 합산하지 않습니다'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제91조의30이 신설되어 거주자가 전용계좌(1명당 1개, 납입한도 1억 원)를 통해 자본시장법 제229조제6호의 기업성장집합투자기구 집합투자증권에 투자해 2027년 1월 1일부터 2029년 12월 31일까지 받는 배당소득은 9% 세율로 분리과세하고 종합소득과세표준에 합산하지 않습니다. 전용계좌 요건·투자금액 계산은 대통령령. 같은 개정의 공모리츠 전용계좌(5천만 원), 생산적금융 ISA와 비교. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제91조의30(2027.1.1. 시행) — 기업성장집합투자기구 배당소득 분리과세'
TAGS = ['기업성장집합투자기구', 'BDC', '배당소득분리과세', '금융소득', '2027세법개정', '부산세무사']
ALTS = ['BDC 전용계좌 (표지)', 'BDC 전용계좌 (상담 질문)', 'BDC 전용계좌 (핵심 요건)', 'BDC 전용계좌 (O·X 퀴즈)', 'BDC 전용계좌 (계산 예시)', 'BDC 전용계좌 (비교)', 'BDC 전용계좌 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
「자본시장과 금융투자업에 관한 법률」 제229조제6호의 <b>기업성장집합투자기구</b>(흔히 BDC라고 부릅니다)에 대한 세제 지원이 <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 새로 생겼습니다(제91조의30). <b>전용계좌</b>로 투자해 <b>2027~2029년에 받는 배당</b>은 <b>9% 분리과세</b>됩니다. 같은 개정에서 생긴 공모리츠 전용계좌(<a href="/column/364-public-reits-dedicated-account-9pct-2027.html">칼럼 364</a>), 생산적금융 ISA(<a href="/column/360-productive-finance-isa-2027.html">칼럼 360</a>)와 함께 비교해 보시면 좋습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>전용계좌</b>: 1명당 <b>1개</b>, 납입한도 <b>1억 원</b>, 기업성장집합투자기구의 집합투자증권에 투자.</li><li><b>혜택</b>: <b>2027년 1월 1일~2029년 12월 31일</b>에 받는 배당소득은 <b>9%</b> 세율로 원천징수하고 종합소득에 <b>합산하지 않습니다</b>.</li><li>전용계좌의 구체적 요건·투자금액 계산은 <b>시행령</b>으로 정합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제91조의30, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"BDC라는 상품이 새로 나온다는데, 배당 세금 혜택이 있나요?"</div>

<h2>1. 핵심 요건</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>대상자</td><td>거주자</td></tr>
<tr><td>대상 상품</td><td>「자본시장과 금융투자업에 관한 법률」 제229조제6호의 기업성장집합투자기구 집합투자증권</td></tr>
<tr><td>계좌</td><td>1명당 1개 전용계좌, 납입한도 1억 원</td></tr>
<tr><td>기간</td><td>2027년 1월 1일부터 2029년 12월 31일까지 받는 배당소득</td></tr>
<tr><td>과세</td><td>9% 원천징수로 끝(종합소득과세표준에 합산하지 않음), 지방소득세 별도</td></tr>
</table></div>
<p class="small">※ 이 글을 쓰는 2026년 12월 25일 현재 전용계좌 요건을 정할 시행령은 공포되지 않았습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>연 배당소득 500만 원(가정)</th><th>계산</th><th>소득세</th></tr>
<tr><td>일반 배당 원천징수(14%)</td><td>500만 × 14%</td><td>70만 원(금융소득 2천만 원 초과 시 종합과세)</td></tr>
<tr><td>전용계좌 특례(9%)</td><td>500만 × 9%</td><td><b>45만 원</b>(종합과세 합산 안 함)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 투자 원금 손실 위험은 세제 혜택과 별개입니다.</p>

<h2>3. 2027년 새 투자 계좌 비교</h2>
<div class="tbl"><table>
<tr><th>계좌</th><th>한도</th><th>혜택</th><th>자세히</th></tr>
<tr><td>기업성장집합투자기구 전용계좌</td><td>납입 1억 원</td><td>배당 9% 분리과세(2027~2029년 수령분)</td><td>이 글</td></tr>
<tr><td>공모리츠·부동산펀드 전용계좌</td><td>납입 5천만 원</td><td>배당 9% 분리과세(2029년 말 발생분까지)</td><td><a href="/column/364-public-reits-dedicated-account-9pct-2027.html">칼럼 364</a></td></tr>
<tr><td>생산적금융 ISA</td><td>연 2천만·총 2억 원</td><td>이자·배당 비과세, 청년 소득공제 10%</td><td><a href="/column/360-productive-finance-isa-2027.html">칼럼 360</a></td></tr>
<tr><td>우리아이자립 펀드 전용계좌</td><td>연 200만 원 − 정부기여금</td><td>이자·배당 비과세(18세 미만)</td><td><a href="/column/363-children-self-reliance-fund-account-2027.html">칼럼 363</a></td></tr>
</table></div>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>전용계좌</b>를 통해 투자해야 특례가 적용됩니다.</li>
<li>☐ 특례는 <b>2029년 12월 31일까지 받는 배당</b>에 한정됩니다.</li>
<li>☐ 금융소득이 많아 종합과세 대상인 분일수록 분리과세 효과가 커집니다.</li>
<li>☐ 상품 구조·환매 조건·원금 손실 위험을 꼭 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>전년도 금융소득 내역</td><td>종합과세 여부</td></tr>
<tr><td>투자 상품 설명서</td><td>기업성장집합투자기구 해당 여부</td></tr>
<tr><td>보유 절세 계좌 목록</td><td>계좌별 한도 배분</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff0c0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">기업성장집합투자기구(BDC)</div><div class="t">전용계좌 배당<br>9% 분리과세</div><div class="series">세법 개정 series 30편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">투자자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">권○○ 님</div><div class="say">새로 나오는 BDC,<br>배당 세금<br><span class="mk">혜택 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">전용계좌면<br><span class="hl">9% 분리과세</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">핵심 요건 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">BDC 전용계좌</div><div class="h1" style="margin-top:8px">핵심 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">계좌<br><span style="color:#1f8a57">1인 1개 · 1억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세율<br><span style="color:#1b5fa8">9% 분리과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기간<br><span style="color:#c0392b">2027~2029년 배당</span></div></div>
</div>
{FT(3, True, '조특법 제91조의30①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">BDC 배당은<br>금융소득 종합과세에<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">합산된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 전용계좌 배당은<br><b style="font-weight:900">합산하지 않아요</b>.</div>
{FT(4, True, '조특법 제91조의30①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">연 배당 500만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">소득세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 14%</small><b style="color:#ff5c8a;font-size:58px">70만</b></div><div class="op">→</div><div class="bx"><small>전용계좌 9%</small><b style="color:#2fa36b;font-size:58px">45만</b></div></div>
<div class="total" style="top:610px"><small>종합과세</small><b>합산 안 함</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">원금 손실 위험은<br><b style="color:#e0463c">따로 확인</b></div>
{FT(5, True, '조특법 제91조의30①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년 새 절세 계좌</div><div class="h1" style="margin-top:8px">한눈에 비교</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">BDC 전용계좌<br><span style="color:#1f8a57">1억 · 9%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공모리츠 전용계좌<br><span style="color:#1b5fa8">5천만 · 9%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">생산적금융 ISA<br><span style="color:#c0392b">이자·배당 비과세</span></div></div>
</div>
{FT(6, True, '조특법 제87조의7·제91조의29·제91조의30')}</div>""",
CTA('새 절세 계좌,', '<span class="hl">한도 배분</span>부터 상담하세요!', '2026.12.25'),
]
