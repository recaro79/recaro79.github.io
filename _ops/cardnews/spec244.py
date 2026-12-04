import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 244
SLUG = 'childbirth-home-acquisition-tax-relief'
CAT = '취득세'
DATE = '2026-12-04'
TITLE = '아이를 낳고 집을 사신다면 취득세 최대 500만 원 감면 — 출산일부터 5년 안(출산 전 1년 포함), 12억 원 이하 1가구 1주택, 2028년까지 출산, 생애최초 감면과는 큰 쪽 하나만'
DESC = '2028년 12월 31일까지 자녀를 출산한 부모가 자녀와 거주할 목적으로 출산일부터 5년 이내(출산일 전 1년 이내 취득 포함)에 취득당시가액 12억 원 이하 주택을 취득하고 1가구 1주택(취득 후 3개월 안에 1가구 1주택이 되는 경우 포함)이면 취득세를 500만 원까지 감면합니다. 자녀 1명당 1주택만 적용되고, 3년 안에 매각·증여하거나 임대 등으로 쓰면 추징됩니다. 생애최초 감면과 겹치면 감면액이 큰 하나만 적용합니다. 지방세특례제한법 제36조의5·제180조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '지방세특례제한법 제36조의5·제180조, 지방세법 제11조'
TAGS = ['출산주택', '취득세감면', '출산가구', '신혼부부', '취득세', '부산세무사']
ALTS = ['출산 주택 취득세 감면 (표지)', '출산 주택 취득세 감면 (상담 질문)', '출산 주택 취득세 감면 (요건)', '출산 주택 취득세 감면 (O·X 퀴즈)', '출산 주택 취득세 감면 (세금 계산)', '출산 주택 취득세 감면 (확인할 점)', '출산 주택 취득세 감면 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
아기가 태어나면 "조금 더 넓은 집으로 옮겨야겠다"는 생각을 많이 하십니다. 이럴 때 꼭 챙기셔야 할 혜택이 <b>출산·양육을 위한 주택 취득세 감면</b>입니다. 요건이 맞으면 취득세를 <b>최대 500만 원</b>까지 줄여 줍니다. 생애최초 감면(최대 200만~300만 원)보다 큰 경우가 많아, 어떤 감면을 받을지 비교하는 것도 중요합니다. 오늘은 요건을 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2028년 12월 31일까지 출산</b>한 부모가 자녀와 살 목적으로 <b>출산일부터 5년 이내</b>(출산 전 1년 이내 취득 포함)에 <b>12억 원 이하</b> 주택을 사면 취득세를 <b>500만 원</b>까지 감면합니다(500만 원 이하면 면제).</li><li><b>1가구 1주택</b>이어야 하고(취득 후 3개월 안에 1가구 1주택이 되면 인정), <b>자녀 1명당 1주택</b>만 적용됩니다.</li><li>3년 안에 팔거나 증여·임대하면 추징되고, 생애최초 감면과 겹치면 <b>감면액이 큰 하나만</b> 적용됩니다.</li></ol>
<div class="small" style="margin-top:8px">(지방세특례제한법 제36조의5·제180조, 지방세법 제11조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작년에 아이가 태어났고 지금 사는 집을 팔고 6억 원짜리 아파트로 옮기려는데, 취득세 감면이 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>정○○ 님(가칭) 부부는 2025년에 첫 아이를 낳으셨습니다. 지금 사는 작은 아파트를 팔고 부산의 <b>6억 원</b> 아파트로 옮기려고 하십니다. 새 집 잔금을 먼저 치르고, 3개월 안에 기존 집을 팔 계획입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 감면 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>출산 시기</td><td><b>2028년 12월 31일까지</b> 자녀 출산(미혼모·미혼부 포함), 가족관계등록부로 출생 확인</td><td>지특법 제36조의5제1항</td></tr>
<tr><td>취득 시기</td><td>출산일부터 <b>5년 이내</b> 취득(출산일 전 <b>1년 이내</b> 취득 포함)</td><td>같은 항</td></tr>
<tr><td>주택</td><td>취득당시가액 <b>12억 원 이하</b>, 자녀와 거주할 목적, 자녀 1명당 먼저 감면 신청한 1개 주택</td><td>같은 항</td></tr>
<tr><td>1가구 1주택</td><td>대통령령으로 정하는 1가구 1주택(취득일부터 <b>3개월 이내</b> 1가구 1주택이 되는 경우 포함)</td><td>같은 항 제2호</td></tr>
<tr><td>감면액</td><td>산출세액 500만 원 이하 <b>면제</b>, 초과 시 <b>500만 원 공제</b></td><td>같은 항</td></tr>
<tr><td>추징</td><td>취득일부터 <b>3년 이내</b> 매각·증여(배우자 지분 제외)하거나 임대 등 다른 용도로 사용</td><td>같은 조 제2항</td></tr>
</table></div>

<h2>2. 정○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>6억 원 아파트</th><th>참고: 4억 원 아파트</th></tr>
<tr><td>산출 취득세(1%)</td><td>6,000,000</td><td>4,000,000</td></tr>
<tr><td>출산·양육 주택 감면</td><td>△5,000,000</td><td>△4,000,000(면제)</td></tr>
<tr><td>납부할 취득세</td><td><b>1,000,000</b></td><td><b>0</b></td></tr>
</table></div>
<p>정○○ 님은 이미 집이 있어 생애최초 감면 대상이 아니지만, 출산 감면은 <b>취득 후 3개월 안에 기존 집을 팔아 1가구 1주택</b>이 되면 받을 수 있습니다. 만약 생애최초 감면 요건도 갖춘 분이라면 두 감면 중 <b>감면액이 큰 하나</b>만 적용됩니다(지특법 제180조). 생애최초 감면은 <a href="/column/242-first-home-acquisition-tax-relief.html">칼럼 242</a>에서 정리했습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 취득세 본세만 계산했고 지방교육세 등은 반영하지 않았습니다. 1가구 1주택 판정의 세부 기준(세대원 범위 등)은 지방세특례제한법 시행령을 확인해야 하며, 기존 집을 3개월 안에 처분하지 못하면 1가구 1주택 요건을 갖추지 못하게 됩니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 자녀 <b>출생일</b>과 새 집 <b>취득일(잔금일)</b> 사이가 5년 이내(또는 출산 전 1년 이내)인지 확인했다.</li>
<li>☐ 취득가액이 <b>12억 원 이하</b>인지 확인했다.</li>
<li>☐ 기존 집이 있다면 <b>취득 후 3개월 안</b>에 처분할 수 있는지 일정을 잡았다.</li>
<li>☐ 생애최초 감면과 비교해 <b>더 큰 감면</b>을 신청했다.</li>
<li>☐ 3년 안에 팔거나 세놓을 계획이 없는지 확인했다.</li>
</ul>
<p>아이와 함께할 새 집, 세금까지 꼼꼼히 챙기시도록 계약 전에 편하게 상담해 주세요. 직원 출산지원금 비과세는 <a href="/column/188-employee-childbirth-support-tax-free.html">칼럼 188</a>, 출산 세액공제는 <a href="/column/226-child-birth-adoption-tax-credit.html">칼럼 226</a>에서 다뤘습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서(자녀 출생)</td><td>출산일</td></tr>
<tr><td>새 집 매매계약서</td><td>취득가액·잔금일</td></tr>
<tr><td>기존 집 등기사항증명서·매도 계획</td><td>1가구 1주택 요건</td></tr>
<tr><td>주민등록표 등본</td><td>가구원 확인</td></tr>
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
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">아이를 낳고 집을 사신다면</div><div class="t">취득세<br>최대 500만 원 감면</div><div class="series">부가세·기타 series 8편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">아기 부모님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">정○○ 님</div><div class="say">작년에 출산,<br>6억 집 사면<br><span class="mk">취득세</span> 감면돼요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">1가구 1주택이면<br><span class="hl">500만 원</span> 감면!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">출산 주택 감면</div><div class="h1" style="margin-top:8px">감면 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">출산일부터 5년 안<br><span style="color:#1b5fa8">출산 전 1년도 OK</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">12억 원 이하<br><span style="color:#1f8a57">자녀와 거주 목적</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">1가구 1주택<br><span style="color:#c0392b">3개월 안 처분도 인정</span></div></div>
</div>
{FT(3, True, '지특법 제36조의5①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">생애최초 감면과<br>출산 감면을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">둘 다 받는다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 겹치면<br><b style="font-weight:900">감면액이 큰 하나만</b> 적용돼요.</div>
{FT(4, True, '지특법 제180조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부산 아파트 6억 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">취득세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>산출 취득세 1%</small><b style="color:#16213e">600만</b></div><div class="op">−</div><div class="bx"><small>출산 감면</small><b style="color:#2fa36b">500만</b></div></div>
<div class="total" style="top:610px"><small>납부할 취득세</small><b>100만 원</b><span>4억 원 집이면 0원</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 취득세 본세만 계산<br>· 지방교육세 등 별도</div>
{FT(5, True, '지방세법 제11조, 지특법 제36조의5')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">감면 받은 뒤에도</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">기존 집<br><span style="color:#1f8a57">3개월 안 처분</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">3년 동안<br><span style="color:#1b5fa8">매각·임대 금지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">자녀 1명당<br><span style="color:#c0392b">1주택만</span></div></div>
</div>
{FT(6, True, '지특법 제36조의5')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '새 집 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">감면</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
