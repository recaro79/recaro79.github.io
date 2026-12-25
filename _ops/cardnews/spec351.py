import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 351
SLUG = 'land-comprehensive-real-estate-tax-2028'
CAT = '종합부동산세'
DATE = '2026-12-25'
TITLE = '나대지·잡종지를 많이 갖고 계신다면, 토지분 종부세를 확인하세요 — 종합합산 토지는 공시가격 합계 5억 원, 별도합산 토지는 80억 원 초과분에 과세, 2028년부터 종합합산 과세표준 45억 원 초과분 세율 3%→4%, 공정시장가액비율 하한 60%→70%'
DESC = '종합부동산세법 제13조·제14조에 따라 토지분 종합부동산세는 종합합산과세대상 토지(나대지·잡종지 등)는 공시가격 합계에서 5억 원, 별도합산과세대상 토지(상가·공장 등 건축물 부속토지 등)는 80억 원을 공제한 금액에 공정시장가액비율(현재 시행령 100%)을 곱해 과세표준을 정합니다. 2026년 12월 22일 공포된 개정 종합부동산세법(법률 제22153호)으로 공정시장가액비율 범위가 2027년 납세의무 성립분부터 70~100%(종전 60~100%)로 바뀌고, 2028년 1월 1일 이후 납세의무 성립분부터 종합합산 과세표준 45억 원 초과 구간 세율이 1천분의 30에서 1천분의 40으로 오릅니다. 2026-12-25 공포 법령 기준.'
OGDESC = '종합부동산세법 제13조(2027.1.1.)·제14조(2028.1.1.), 법률 제22153호 부칙 제1조·제2조'
TAGS = ['토지분종부세', '종합합산토지', '별도합산토지', '종합부동산세', '2027세법개정', '부산세무사']
ALTS = ['토지분 종부세 (표지)', '토지분 종부세 (상담 질문)', '토지분 종부세 (기본 구조)', '토지분 종부세 (O·X 퀴즈)', '토지분 종부세 (계산 예시)', '토지분 종부세 (챙길 것)', '토지분 종부세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
종합부동산세라고 하면 주택만 떠올리시는 분이 많은데, <b>토지에도 종부세가 있습니다</b>. 나대지·잡종지처럼 건물이 없는 땅, 상가·공장 건물이 깔고 있는 땅도 일정 금액을 넘으면 매년 12월 종부세 고지서가 나옵니다. 여기에 <b>2026년 12월 22일 공포된 개정 종합부동산세법</b>으로 <b>2028년부터 종합합산 토지의 최고 세율 구간이 3%에서 4%로</b> 오릅니다. 오늘은 토지분 종부세의 기본 구조와 바뀌는 내용을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>종합합산 토지</b>(나대지·잡종지 등): 공시가격 합계 <b>5억 원 초과분</b>에 과세, 세율 1%·2%·3%(과세표준 15억·45억 원 기준).</li><li><b>별도합산 토지</b>(공장·상가 등 건축물 부속토지 등): 공시가격 합계 <b>80억 원 초과분</b>에 과세, 세율 0.5%·0.6%·0.7%(200억·400억 원 기준) — 바뀌지 않습니다.</li><li><b>개정</b>: 공정시장가액비율 범위 60~100% → <b>70~100%</b>(2027년분부터), 종합합산 과세표준 <b>45억 원 초과 구간 3% → 4%</b>(2028년분부터).</li></ol>
<div class="small" style="margin-top:8px">(종합부동산세법 제13조·제14조·제15조, 같은 법 시행령 제2조의4②, 지방세법 제106조①, 법률 제22153호(2026. 12. 22. 공포) 부칙 제1조·제2조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"집은 한 채뿐인데, 시골에 물려받은 땅 때문에 종부세가 나왔어요. 땅에도 종부세가 있나요?"</div>

<h2>1. 토지분 종부세의 기본 구조</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>종합합산과세대상</th><th>별도합산과세대상</th></tr>
<tr><td>어떤 땅</td><td>별도합산·분리과세대상을 뺀 토지(나대지·잡종지 등)</td><td>공장용 건축물 부속토지 등 건축물 부속토지, 차고·물류단지시설용 토지 등</td></tr>
<tr><td>공제 금액</td><td>공시가격 합계 <b>5억 원</b></td><td>공시가격 합계 <b>80억 원</b></td></tr>
<tr><td>공정시장가액비율</td><td colspan="2">시행령 100% (법률 범위 2026년분까지 60~100%, 2027년분부터 70~100%)</td></tr>
<tr><td>세부담 상한</td><td colspan="2">직전 연도 총세액상당액의 150%</td></tr>
</table></div>
<p class="small">※ 과세기준일은 매년 6월 1일입니다. 재산세 분리과세대상(농지·임야 일부 등)은 종부세 대상이 아닙니다. 토지분 재산세로 부과된 세액은 종부세에서 공제합니다(제14조③⑥). 공정시장가액비율 범위가 바뀌어도 시행령 비율(100%)이 그대로면 세액은 달라지지 않습니다.</p>

<h2>2. 세율 — 2028년부터 바뀌는 부분</h2>
<div class="tbl"><table>
<tr><th>종합합산 과세표준</th><th>2027년분까지</th><th>2028년분부터</th></tr>
<tr><td>15억 원 이하</td><td colspan="2">1천분의 10 (같음)</td></tr>
<tr><td>15억 원 초과 45억 원 이하</td><td colspan="2">1,500만 원 + 15억 원 초과분의 1천분의 20 (같음)</td></tr>
<tr><td>45억 원 초과</td><td>7,500만 원 + 45억 원 초과분의 <b>1천분의 30</b></td><td>7,500만 원 + 45억 원 초과분의 <b>1천분의 40</b></td></tr>
</table></div>
<p class="small">※ 별도합산 토지 세율(200억 원 이하 1천분의 5, 400억 원 이하 1천분의 6, 초과 1천분의 7)은 바뀌지 않았습니다. 개정법은 시행 이후 납세의무가 성립하는 분부터 적용합니다(부칙 제2조).</p>

<h2>3. 계산 예시 (가상 사례, 재산세 공제 전)</h2>
<div class="tbl"><table>
<tr><th>종합합산 토지 공시가격 합계</th><th>과세표준</th><th>2027년분</th><th>2028년분</th></tr>
<tr><td>10억 원</td><td>5억 원</td><td>500만 원</td><td>500만 원</td></tr>
<tr><td>40억 원</td><td>35억 원</td><td>5,500만 원</td><td>5,500만 원</td></tr>
<tr><td>60억 원</td><td>55억 원</td><td>1억 500만 원</td><td><b>1억 1,500만 원</b></td></tr>
<tr><td>100억 원</td><td>95억 원</td><td>2억 2,500만 원</td><td><b>2억 7,500만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 공정시장가액비율 100%를 가정했고, 토지분 재산세 공제·세부담 상한·농어촌특별세는 반영하지 않았습니다. 과세표준 45억 원(공시가격 합계 50억 원) 이하라면 세율 인상의 영향이 없습니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 내 땅이 <b>종합합산·별도합산·분리과세</b> 중 어디에 해당하는지 재산세 고지서로 확인하세요.</li>
<li>☐ 종합합산 토지 공시가격 합계가 <b>50억 원</b>을 넘는다면 2028년 세율 인상 영향을 미리 계산해 보세요.</li>
<li>☐ 매각·증여·건물 신축 등으로 과세 구분이 바뀌면 세금도 달라집니다. 과세기준일(6월 1일) 전후 일정을 함께 보세요.</li>
<li>☐ 비사업용 토지라면 팔 때 양도세 중과도 2028년부터 커집니다(<a href="/column/334-non-business-land-surcharge-2028.html">칼럼 334</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지 재산세 고지서·과세내역</td><td>과세 구분·공시가격</td></tr>
<tr><td>종합부동산세 고지서(전년)</td><td>세부담 상한 계산</td></tr>
<tr><td>토지 등기부등본·토지이용계획</td><td>용도·이용 현황</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d8f5c0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#fff3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">땅에도 종부세가 있어요</div><div class="t">토지분 종부세<br>2028년 세율 인상</div><div class="series">세법 개정 series 23편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">토지 주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 님</div><div class="say">집은 한 채인데<br>땅 때문에<br><span class="mk">종부세가?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">나대지는<br><span class="hl">5억 원</span> 넘으면 과세</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기본 구조 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">토지분 종부세</div><div class="h1" style="margin-top:8px">이렇게 나뉘어요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">종합합산(나대지 등)<br><span style="color:#c0392b">5억 원 초과</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">별도합산(건물 부속토지)<br><span style="color:#1b5fa8">80억 원 초과</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">분리과세 토지<br><span style="color:#1f8a57">종부세 없음</span></div></div>
</div>
{FT(3, True, '종부세법 제13조, 지방세법 제106조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2028년부터<br>상가 부속토지 세율도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">오른다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 오르는 건<br><b style="font-weight:900">종합합산 45억 초과</b>뿐이에요.</div>
{FT(4, True, '종부세법 제14조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">나대지 공시가격 합계 60억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">토지분 종부세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년분</small><b style="color:#2fa36b;font-size:52px">1억 500만</b></div><div class="op">→</div><div class="bx"><small>2028년분</small><b style="color:#ff5c8a;font-size:52px">1억 1,500만</b></div></div>
<div class="total" style="top:610px"><small>늘어나는 세금</small><b>1,000만 원</b><span>과세표준 55억 · 재산세 공제 전</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">공시가격 50억 원<br><b style="color:#e0463c">이하면 영향 없음</b></div>
{FT(5, True, '종부세법 제13조①·제14조①')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">토지 많으신 분</div><div class="h1" style="margin-top:8px">이것만 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">과세 구분<br><span style="color:#1f8a57">재산세 고지서 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공시가격 합계<br><span style="color:#1b5fa8">50억 원 초과 여부</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">과세기준일<br><span style="color:#c0392b">매년 6월 1일</span></div></div>
</div>
{FT(6, True, '종부세법 제13조~제15조')}</div>""",
CTA('토지분 종부세,', '<span class="hl">과세 구분</span>부터 확인하세요!', '2026.12.25'),
]
