import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 258
SLUG = 'corporate-housing-comprehensive-real-estate-tax'
CAT = '종합부동산세·법인세'
DATE = '2026-12-04'
TITLE = '법인 명의로 아파트를 가지고 계신다면 종부세부터 계산하세요 — 기본공제 0원, 2주택 이하 2.7%·3주택 이상 5% 단일세율, 개인이면 안 낼 세금이 법인은 수백만 원'
DESC = '법인(공익법인·공공주택사업자 등 제외)이 보유한 주택은 종합부동산세 기본공제(개인 9억 원, 1세대 1주택 12억 원)가 없고, 공시가격 합계 × 공정시장가액비율에 2주택 이하 2.7%, 3주택 이상 5% 단일세율을 적용합니다. 1세대 1주택자 고령자·장기보유 공제도 없습니다. 개인이라면 종부세가 없을 공시가격 6억 원 수준의 주택 2채도 법인은 수백만 원의 종부세가 나올 수 있습니다. 종합부동산세법 제8조·제9조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '종합부동산세법 제8조제1항제2호·제9조제2항제3호'
TAGS = ['법인종부세', '종합부동산세', '가족법인', '법인주택', '2.7%', '부산세무사']
ALTS = ['법인 주택 종부세 (표지)', '법인 주택 종부세 (상담 질문)', '법인 주택 종부세 (개인과 차이)', '법인 주택 종부세 (O·X 퀴즈)', '법인 주택 종부세 (세금 계산)', '법인 주택 종부세 (확인할 점)', '법인 주택 종부세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족 법인을 만들어 아파트를 법인 명의로 사 두신 분들이 12월 종부세 고지서를 보고 깜짝 놀라 연락을 주십니다. <b>"개인일 때는 종부세가 없었는데 왜 법인은 수백만 원이 나오나요?"</b> 법인이 가진 주택은 종부세 계산 방식이 개인과 완전히 다르기 때문입니다. 오늘은 그 차이를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인(공익법인·공공주택사업자 등 제외)은 종부세 <b>기본공제가 0원</b>입니다. 개인은 9억 원, 1세대 1주택자는 12억 원을 빼 줍니다.</li><li>세율은 누진세율이 아니라 <b>2주택 이하 2.7%, 3주택 이상 5%</b>의 단일세율입니다.</li><li>고령자·장기보유 세액공제 등 <b>1세대 1주택자 혜택도 없어</b>, 저가 주택 몇 채만으로도 종부세가 크게 나올 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(종합부동산세법 제8조·제9조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"가족 법인 명의로 부산 아파트 두 채(공시가격 합계 6억 원)를 가지고 있는데, 종부세가 나왔습니다."</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>최○○ 대표님(가칭)의 가족 법인은 부산에 아파트 두 채를 가지고 있고, 공시가격 합계는 <b>6억 원</b>입니다. 같은 집을 대표님 개인이 가지고 있었다면 어땠을지 비교해 보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 개인과 법인의 차이</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>개인</th><th>법인(일반)</th><th>근거</th></tr>
<tr><td>기본공제</td><td>9억 원(1세대 1주택자 12억 원)</td><td><b>0원</b></td><td>종부세법 제8조제1항</td></tr>
<tr><td>세율</td><td>0.5%~2.7% 누진(3주택 이상 0.5%~5%)</td><td><b>2주택 이하 2.7%, 3주택 이상 5%</b></td><td>제9조제1항·제2항</td></tr>
<tr><td>고령자·장기보유 공제</td><td>1세대 1주택자 최대 80%</td><td><b>없음</b></td><td>제9조제5항~제9항</td></tr>
</table></div>
<p>공익법인이 공익목적사업에 직접 쓰는 주택만 가진 경우, 공공주택사업자 등은 개인과 같은 세율을 적용하는 예외가 있습니다(제9조제2항제1호·제2호). 과세표준은 공시가격 합계에서 공제액을 뺀 뒤 공정시장가액비율(주택 60%)을 곱해 계산합니다(<a href="/column/154-comprehensive-real-estate-tax-one-house.html">칼럼 154</a>).</p>

<h2>2. 최○○ 대표님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>개인(2주택)</th><th>법인(2주택)</th></tr>
<tr><td>공시가격 합계</td><td>600,000,000</td><td>600,000,000</td></tr>
<tr><td>기본공제</td><td>△900,000,000</td><td>0</td></tr>
<tr><td>과세표준(× 60%)</td><td>0</td><td>360,000,000</td></tr>
<tr><td>종부세 산출세액</td><td><b>0</b></td><td><b>9,720,000</b>(× 2.7%)</td></tr>
<tr><td>참고: 법인이 3주택 이상이면</td><td>-</td><td>18,000,000(× 5%)</td></tr>
</table></div>
<p>개인이라면 종부세가 없을 집이, 법인 명의라는 이유로 <b>연 972만 원</b>(재산세 중 일부 공제 전, 농어촌특별세 별도)의 종부세가 나옵니다. 매년 6월 1일 현재 보유분에 대해 반복된다는 점도 기억하셔야 합니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 주택분 재산세로 부과된 세액 중 일정 금액의 공제(제9조제3항)와 농어촌특별세는 반영하지 않았습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 법인 명의 주택 수와 <b>공시가격 합계</b>를 확인했다.</li>
<li>☐ 종부세·법인세 추가 과세(토지등양도소득, <a href="/column/118-corporate-land-gain-surcharge.html">칼럼 118</a>)·취득세 12%(<a href="/column/255-multi-home-acquisition-tax-surcharge.html">칼럼 255</a>)까지 합친 <b>보유·처분 비용</b>을 계산했다.</li>
<li>☐ 임대주택 등 <b>합산배제</b> 대상이면 9월 16일~30일 신고 여부를 확인했다(제8조제2항·제3항).</li>
<li>☐ 법인 보유를 계속할지, 정리할지(<a href="/column/236-corporate-liquidation-tax-deemed-dividend.html">칼럼 236</a>) 비교했다.</li>
</ul>
<p>법인으로 주택을 가지면 세금 구조가 개인과 완전히 다릅니다. 매입 전에, 그리고 이미 보유 중이시라면 지금이라도 편하게 상담해 주세요.</p>
<p class="small">참고: 12월 2일 국회 본회의를 통과한 세법개정안에는 실거주 1세대 1주택 기본공제를 14억 원으로 올리는 내용이 보도되었으나(공포 전), 법인 주택과는 관계가 없습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>종부세 고지서·법인 등기부</td><td>과세 내용</td></tr>
<tr><td>법인 보유 주택 목록·공시가격</td><td>과세표준</td></tr>
<tr><td>임대차계약서·임대사업자 등록(있는 경우)</td><td>합산배제 여부</td></tr>
<tr><td>법인 재무제표</td><td>보유·처분 비교</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">법인 명의 아파트라면</div><div class="t">종부세 공제 0원<br>세율 2.7%·5%</div><div class="series">법인세 절세 series 11편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">최○○ 대표님</div><div class="say">개인일 땐 없던<br><span class="mk">종부세</span>가<br>왜 나와요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">법인은<br><span class="hl">기본공제가 0원</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">차이 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">개인과 이렇게 달라요</div><div class="h1" style="margin-top:8px">법인 주택 종부세</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">기본공제<br><span style="color:#c0392b">개인 9억 → 법인 0원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">세율<br><span style="color:#1b5fa8">2.7% · 3주택↑ 5%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">고령·장기보유 공제<br><span style="color:#1f8a57">법인은 없음</span></div></div>
</div>
{FT(3, True, '종부세법 제8조①·제9조②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">법인 주택도<br>공시가격 9억 원까지는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">종부세가 없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 일반 법인은<br><b style="font-weight:900">기본공제 없이 첫 원부터</b> 과세돼요.</div>
{FT(4, True, '종부세법 제8조①2호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">아파트 2채 · 공시가격 합계 6억 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">종부세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>개인</small><b style="color:#2fa36b">0원</b></div><div class="op">vs</div><div class="bx"><small>법인</small><b style="color:#ff5c8a">972만</b></div></div>
<div class="total" style="top:610px"><small>법인 과세표준 3.6억 × 2.7%</small><b>972만 원</b><span>3주택 이상이면 1,800만 원(5%)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 재산세 공제 전<br>· 농어촌특별세 별도</div>
{FT(5, True, '종부세법 제8조·제9조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">법인 주택 보유 비용</div><div class="h1" style="margin-top:8px">함께 계산</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">살 때<br><span style="color:#1f8a57">취득세 12%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">가질 때<br><span style="color:#1b5fa8">종부세 2.7%·5%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">팔 때<br><span style="color:#c0392b">법인세 + 추가 20%</span></div></div>
</div>
{FT(6, True, '지방세법 제13조의2, 종부세법 제9조, 법인세법 제55조의2')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '법인 명의 주택이라면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">보유 비용</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
