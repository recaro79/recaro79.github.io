import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 313
SLUG = 'venture-direct-investment-share-gain-exemption'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '창업 초기 벤처기업에 직접 투자한 주식은 3년 뒤 팔면 양도세가 없습니다 — 창업 5년 이내(전환 3년 이내) 벤처기업·특수관계 없음·출자일부터 3년 경과, 남의 주식을 산 것은 제외, 2028년 말까지 취득분'
DESC = '개인이 창업 후 5년 이내(또는 벤처기업 전환 후 3년 이내) 벤처기업에 특수관계 없이 직접 출자(개인투자조합 경유 포함)해 취득한 주식을 출자일부터 3년이 지난 뒤 양도하면, 그 양도소득은 소득세법상 양도소득에 포함하지 않습니다(조세특례제한법 제14조①4호, 시행령 제13조). 다른 사람의 주식을 사들인 경우는 제외되며, 2028년 12월 31일까지 취득한 주식이 대상입니다. 투자할 때 받는 소득공제(칼럼 297)와 함께 보시면 좋습니다. 2026-12-11 현행 법령 기준.'
OGDESC = '조특법 제14조①4호·⑧, 시행령 제13조①'
TAGS = ['벤처투자', '주식양도세비과세', '엔젤투자', '창업기업', '비상장주식', '부산세무사']
ALTS = ['벤처 직접투자 주식 양도세 비과세 (표지)', '벤처 직접투자 주식 양도세 비과세 (상담 질문)', '벤처 직접투자 주식 양도세 비과세 (요건)', '벤처 직접투자 주식 양도세 비과세 (O·X 퀴즈)', '벤처 직접투자 주식 양도세 비과세 (계산)', '벤처 직접투자 주식 양도세 비과세 (함께 보기)', '벤처 직접투자 주식 양도세 비과세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지난번 칼럼에서 벤처기업에 직접 투자하면 <b>투자할 때 소득공제</b>를 받는다고 말씀드렸습니다(<a href="/column/297-venture-investment-income-deduction.html">칼럼 297</a>). 그렇다면 <b>"나중에 그 주식이 올라 팔 때 양도세는요?"</b> 요건을 갖춘 창업 초기 벤처기업 주식은 <b>출자일부터 3년이 지난 뒤 팔면 양도소득세가 없습니다.</b> 오늘은 이 비과세 요건을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>창업 후 5년 이내</b>(또는 벤처 전환 후 3년 이내) 벤처기업에 <b>직접 출자</b>(개인투자조합 경유 포함)해 받은 주식이 대상입니다.</li><li>투자자와 벤처기업 사이에 <b>특수관계가 없어야</b> 하고, <b>출자일부터 3년이 지난</b> 뒤 양도해야 양도소득에서 빠집니다.</li><li><b>남의 주식을 사들인 것</b>은 제외되며, 현행 법률상 <b>2028년 12월 31일까지 취득</b>한 주식이 대상입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제14조①4호·⑧, 같은 법 시행령 제13조① / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"창업 2년 된 벤처기업에 3천만 원을 투자했습니다. 몇 년 뒤 주식이 오르면 팔 때 세금이 얼마나 나올까요?"</div>

<h2>1. 비과세 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>투자 대상</td><td><b>창업 후 5년 이내</b> 벤처기업(출자일까지 벤처기업 확인을 받은 기업) 또는 <b>벤처기업으로 전환한 지 3년 이내</b>인 벤처기업</td><td>시행령 제13조①1호</td></tr>
<tr><td>추가 출자</td><td>창업 후 5년 이내 최초 출자일부터 3년 안에 추가 출자하고, 최초·추가 출자 합계가 10억 원 이하이면 창업 5년 이내 출자로 봄</td><td>같은 호 단서</td></tr>
<tr><td>특수관계</td><td>투자자(또는 개인투자조합의 조합원)와 벤처기업 사이에 <b>특수관계가 없을 것</b></td><td>시행령 제13조①2호</td></tr>
<tr><td>보유기간</td><td>출자일부터 <b>3년이 지난</b> 주식</td><td>시행령 제13조①</td></tr>
<tr><td>취득 방법</td><td>벤처기업에 <b>출자</b>해 취득(개인투자조합 경유 포함). <b>타인 소유 주식을 매입</b>한 경우는 제외</td><td>법 제14조①4호·단서</td></tr>
<tr><td>적용 기한</td><td><b>2028년 12월 31일까지 취득</b>한 주식</td><td>법 제14조⑧</td></tr>
</table></div>

<h2>2. 얼마나 아낄 수 있을까요 — 계산 예시</h2>
<p>김○○ 님(가칭)이 2026년 창업 2년 차 벤처기업(특수관계 없음)에 신주 인수로 <b>3천만 원</b>을 출자했고, 2030년 그 주식을 <b>1억 5천만 원</b>에 팔았다고 가정합니다(비상장 중소기업, 소액주주).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>양도차익</td><td>1억 5천만 − 3천만</td><td>120,000,000</td></tr>
<tr><td>과세된다면 과세표준</td><td>기본공제 250만 원 차감</td><td>117,500,000</td></tr>
<tr><td>과세된다면 양도소득세</td><td>중소기업 소액주주 10%</td><td>11,750,000</td></tr>
<tr><td>지방소득세 포함</td><td></td><td>12,925,000</td></tr>
<tr><td><b>요건 충족 시</b></td><td>양도소득에 포함하지 않음</td><td><b>0</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 비상장주식 세율은 <a href="/column/133-unlisted-stock-transfer-tax.html">칼럼 133</a>을 참고하세요. 투자한 해에는 투자금의 소득공제(3천만 원까지 100%)를 별도로 받을 수 있습니다(<a href="/column/297-venture-investment-income-deduction.html">칼럼 297</a>, 3년 안 회수 시 추징).</p>

<h2>3. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 투자 시점에 회사의 <b>창업일·벤처기업 확인일</b>을 확인했다.</li>
<li>☐ 회사와 <b>특수관계(친족 회사·지배 관계 등)</b>가 없는지 확인했다.</li>
<li>☐ 기존 주주에게서 주식을 <b>사는 방식이 아니라</b> 회사에 출자(신주 인수)하는 방식인지 확인했다.</li>
<li>☐ 출자일을 기록해 두고 <b>3년이 지난 뒤</b> 양도하도록 계획했다.</li>
</ul>
<p>벤처 투자는 투자할 때와 팔 때 모두 세금 혜택이 있지만, 요건 하나만 어긋나도 적용되지 않습니다. 투자 계약 전에 함께 점검해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>투자 계약서·주식 인수 내역(납입 영수증)</td><td>출자 방식·출자일</td></tr>
<tr><td>회사 등기부등본·벤처기업 확인서</td><td>창업일·벤처 확인일</td></tr>
<tr><td>주주명부</td><td>특수관계 여부</td></tr>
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
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">벤처기업 직접 투자 주식</div><div class="t">3년 뒤 팔면<br>양도세 0원</div><div class="series">양도세 절세 series 36편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">투자자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">김○○ 님</div><div class="say">벤처 주식이 오르면<br>팔 때 <span class="mk">양도세</span>는<br>얼마인가요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 맞고 3년 지나면<br><span class="hl">비과세</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 요건
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">모두 갖춰야 해요</div><div class="h1" style="margin-top:8px">비과세 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">창업 5년 이내<br><span style="color:#1f8a57">벤처기업에 직접 출자</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">투자자와<br><span style="color:#1b5fa8">특수관계 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">출자일부터<br><span style="color:#c0392b">3년 지난 뒤 양도</span></div></div>
</div>
{FT(3, True, '조특법 제14조①4호, 시행령 제13조①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">창업자에게 주식을<br>사들인 것도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 회사에 <b style="font-weight:900">출자</b>해 받은 주식만,<br>남의 주식 매입은 제외예요.</div>
{FT(4, True, '조특법 제14조① 단서')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3천만 원 출자 → 1억 5천만 원 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">아끼는 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>과세된다면</small><b style="color:#ff5c8a;font-size:60px">1,292만</b></div><div class="op">→</div><div class="bx"><small>요건 충족</small><b style="color:#2fa36b;font-size:60px">0원</b></div></div>
<div class="total" style="top:610px"><small>양도차익 1억 2천만 원</small><b>양도세 비과세</b><span>지방소득세 포함 비교</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">과세된다면</b><br>중소기업 소액주주<br>세율 10%</div>
{FT(5, True, '조특법 제14조, 소득세법 제104조①11호')}</div>''',
# 6 함께 보기
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">투자할 때와 팔 때</div><div class="h1" style="margin-top:8px">두 번의 혜택</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">투자할 때<br><span style="color:#1f8a57">3천만 원까지 100% 소득공제</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">3년 지나 팔 때<br><span style="color:#1b5fa8">양도세 비과세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">현행 법률상<br><span style="color:#c0392b">2028년 말까지 취득분</span></div></div>
</div>
{FT(6, True, '조특법 제14조⑧·제16조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '투자 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">요건</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
