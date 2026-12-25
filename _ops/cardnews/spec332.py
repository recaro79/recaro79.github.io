import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 332
SLUG = 'long-term-residence-deduction-2028'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '2028년부터 집 팔 때 장기보유특별공제가 "얼마나 살았나" 중심으로 바뀝니다 — 1세대 1주택은 거주 10년 80%, 그 밖의 주택은 거주 15년 30%, 2028년 한 해는 경과 규정, 토지·상가는 지금 그대로'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제95조로 2028년 1월 1일 이후 양도하는 주택의 장기보유특별공제가 "장기거주 소득공제"로 바뀝니다. 1세대 1주택은 거주기간별로 2년 16%~10년 80%(2029년부터, 2028년은 보유 절반표+거주 표 합산), 그 밖의 주택은 거주기간별 2년 4%~15년 30%(2028년은 보유 절반표와 거주 표 중 큰 것), 토지·상가 등 주택 외 자산은 지금과 같은 보유기간별 6~30%입니다. 비사업용 토지는 공제가 배제되고, 장기거주 소득공제는 연 10억 원(2028년 20억 원) 한도가 생깁니다. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제95조(2028.1.1. 시행), 법률 제22151호 부칙 제1조·제11조'
TAGS = ['양도소득세', '장기보유특별공제', '장기거주소득공제', '1세대1주택', '2027세법개정', '부산세무사']
ALTS = ['장기거주 소득공제 개편 (표지)', '장기거주 소득공제 개편 (상담 질문)', '장기거주 소득공제 개편 (무엇이 바뀌나)', '장기거주 소득공제 개편 (O·X 퀴즈)', '장기거주 소득공제 개편 (계산 예시)', '장기거주 소득공제 개편 (챙길 것)', '장기거주 소득공제 개편 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
집을 팔 때 양도세를 가장 크게 줄여 주는 것이 <b>장기보유특별공제</b>입니다(<a href="/column/36-long-term-holding-deduction-80.html">칼럼 36</a>). 지금은 "얼마나 <b>가지고 있었나</b>(보유)"와 "얼마나 <b>살았나</b>(거주)"를 함께 봅니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2028년 1월 1일 이후 양도하는 주택</b>부터는 이 공제가 <b>"장기거주 소득공제"</b>로 이름이 바뀌고, <b>사실상 거주기간만으로</b> 공제율이 정해집니다. 오래 가지고만 있고 살지 않은 집은 공제가 크게 줄어드니, 파실 시기를 미리 따져 보셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>1세대 1주택</b>(고가주택 과세분): 2029년 양도부터 <b>거주기간만</b>으로 2년 16% ~ <b>10년 80%</b>. 2028년 한 해는 보유 공제율(지금의 절반)과 거주 공제율을 더합니다.</li><li><b>그 밖의 주택</b>(다주택자의 일반 주택 등): 2029년부터 거주 2년 4% ~ <b>15년 30%</b>. 살지 않았으면 <b>공제 0</b>. 2028년은 보유 공제율(지금의 절반)과 거주 공제율 중 큰 것.</li><li><b>토지·상가·건물</b>은 지금처럼 보유기간 3년 6% ~ 15년 30% 그대로. 다만 <b>비사업용 토지는 2028년부터 공제 배제</b>, 주택 공제는 연 10억 원(2028년 20억 원) 한도.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제95조(2028. 1. 1. 시행), 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조제1호·제11조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 넘게 가지고 있던 집인데, 세만 줬지 살지는 않았어요. 2028년에 팔면 공제가 줄어드나요?"</div>

<h2>1. 언제부터 적용되나요</h2>
<ul class="check">
<li>☐ <b>2027년 12월 31일까지 양도</b>: 지금 규정(장기보유특별공제) 그대로입니다(부칙 제11조②·③).</li>
<li>☐ <b>2028년 1월 1일부터 12월 31일까지 양도</b>: 새 규정의 <b>경과 표</b>(보유 공제율 절반 + 거주 공제율)를 씁니다.</li>
<li>☐ <b>2029년 1월 1일 이후 양도</b>: <b>거주기간만</b> 보는 새 표가 완전히 적용됩니다.</li>
</ul>
<p class="small">※ 양도일 기준입니다. 취득 시기와 관계없이, 2028년 이후 파는 집이면 모두 새 규정을 받습니다.</p>

<h2>2. 공제율이 이렇게 바뀝니다</h2>
<p><b>(1) 1세대 1주택 (12억 원 초과 고가주택의 과세분)</b></p>
<div class="tbl"><table>
<tr><th>기간</th><th>지금(~2027년 양도)</th><th>2028년 양도</th><th>2029년 이후 양도</th></tr>
<tr><td>보유기간 1년당</td><td>4% (3년 12% ~ 10년 40%)</td><td>2% (3년 6% ~ 10년 20%)</td><td>없음</td></tr>
<tr><td>거주기간 1년당</td><td>4% (2년 8% ~ 10년 40%)</td><td>6% (2년 12% ~ 10년 60%)</td><td>8% (2년 16% ~ 10년 80%)</td></tr>
<tr><td>최대</td><td>80%</td><td>80% (합산)</td><td>80%</td></tr>
</table></div>
<p class="small">※ 거주 2년 이상 3년 미만은 보유기간 3년 이상일 때만 적용됩니다. 10년 보유·10년 거주라면 언제 팔아도 80%로 같지만, <b>거주기간이 짧을수록</b> 2028년 이후 공제가 줄어듭니다.</p>

<p><b>(2) 그 밖의 주택 (1세대 1주택이 아닌 주택 — 중과 대상 주택은 지금처럼 공제 배제)</b></p>
<div class="tbl"><table>
<tr><th>기간</th><th>지금(~2027년 양도)</th><th>2028년 양도</th><th>2029년 이후 양도</th></tr>
<tr><td>보유기간</td><td>3년 6% ~ 15년 30%</td><td>3년 3% ~ 15년 15%</td><td>없음</td></tr>
<tr><td>거주기간</td><td>(따지지 않음)</td><td>2년 4% ~ 15년 30%</td><td>2년 4% ~ 15년 30%</td></tr>
<tr><td>적용</td><td>보유 공제율</td><td><b>둘 중 큰 것</b></td><td>거주 공제율</td></tr>
</table></div>

<p><b>(3) 토지·상가·건물 등 주택이 아닌 부동산</b>: 지금과 같이 <b>보유기간</b> 3년 6% ~ 15년 30%(새 제95조③). 다만 2028년 이후 양도하는 <b>비사업용 토지</b>(<a href="/column/29-non-business-land.html">칼럼 29</a>)와 미등기 자산·중과 대상 주택은 공제를 받을 수 없습니다(새 제95조④).</p>

<h2>3. 거주기간으로 쳐 주는 기간과 한도</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용 (새 제95조)</th></tr>
<tr><td>부득이한 사유</td><td>취학·질병 요양·근무상 형편 등(시행령으로 정함)으로 1년 이상 살던 집을 떠난 기간은 <b>최대 4년</b>까지 거주기간에 포함(⑥1호)</td></tr>
<tr><td>재건축·재개발·리모델링</td><td>공사로 살지 못한 기간의 <b>50%</b>를 거주기간으로 보아 공제율 추가(⑧, 1주택 80%·그 밖 30% 한도)</td></tr>
<tr><td>등록 임대주택·어린이집</td><td>시행령으로 정하는 임대주택의 임대기간·어린이집 사용기간을 거주기간으로 보아 추가(⑦, 같은 한도)</td></tr>
<tr><td>공제 한도</td><td>장기거주 소득공제액은 <b>납세자별 연 10억 원</b>, <b>주택별 10억 원</b>(2028년 과세기간은 각각 20억 원), 공동소유는 지분 비율로 나눔(⑤)</td></tr>
</table></div>
<p class="small">※ 1세대 1주택의 범위, 부득이한 사유, 대상 임대주택, 고가주택 과세분 계산 방법 등은 아직 개정 시행령이 나오지 않았습니다. 시행령이 공포되면 이 글을 보완하겠습니다.</p>

<h2>4. 계산 예시 (가상 사례)</h2>
<p>1세대 1주택, 양도가액 20억 원(30억 원 이하), <b>10년 보유</b>, 고가주택 과세분 양도차익 <b>4억 원</b>이라고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>거주기간</th><th>양도 시기</th><th>공제율</th><th>과세표준</th><th>산출세액</th></tr>
<tr><td rowspan="3">10년</td><td>2027년</td><td>80%</td><td>5,500만 원</td><td>744만 원</td></tr>
<tr><td>2028년</td><td>20%+60% = 80%</td><td>5,500만 원</td><td>744만 원</td></tr>
<tr><td>2029년 이후</td><td>80%</td><td>5,500만 원</td><td>744만 원</td></tr>
<tr><td rowspan="3">2년</td><td>2027년</td><td>40%+8% = 48%</td><td>2억 550만 원</td><td><b>5,815만 원</b></td></tr>
<tr><td>2028년</td><td>20%+12% = 32%</td><td>2억 6,950만 원</td><td>8,247만 원</td></tr>
<tr><td>2029년 이후</td><td>16%</td><td>3억 3,350만 원</td><td><b>1억 746만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(기본세율, 지방소득세 10% 별도). 거주 10년 사례는 2027년 1월 1일부터 시행되는 장기거주주택 양도소득 기본공제 연 2,500만 원(소득세법 제103조①단서, 양도가액 30억 원 이하)을, 거주 2년 사례는 기본공제 250만 원을 적용했습니다. 고가주택 과세분 계산 방식은 시행령에 따라 달라질 수 있습니다.</p>
<p>같은 집이라도 <b>2년만 살았다면</b> 2029년 이후 팔 때 산출세액이 2027년보다 <b>약 4,931만 원</b> 늘어납니다. 반대로 <b>오래 사신 집</b>은 달라지는 것이 거의 없습니다. 다주택자가 세를 준 일반 주택(양도차익 2억 원, 10년 보유, 거주 없음, 중과 아님)이라면 공제가 2027년 20%(4천만 원) → 2028년 10%(2천만 원) → 2029년 0원으로 줄어, 산출세액이 3,991만 원 → 4,751만 원 → 5,511만 원이 됩니다.</p>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 오래 보유했지만 거주가 짧은 집은 <b>2027년 말까지 양도</b>와 2028년 이후 양도의 세금을 꼭 비교해 보세요.</li>
<li>☐ 실제로 산 기간을 증명할 <b>전입·전출 기록(주민등록 초본)</b>과 학교·직장 이전 서류를 챙겨 두세요.</li>
<li>☐ 비사업용 토지는 2028년 양도분부터 공제가 없어지고, 세율도 기본세율 +10%p에서 <b>+20%p</b>로 올라갑니다(새 제104조①8호, <a href="/column/29-non-business-land.html">칼럼 29</a>).</li>
<li>☐ 다주택자 중과 완화 내용은 <a href="/column/327-multi-home-surcharge-relief-2027.html">칼럼 327</a>, 양도세 계산 순서는 <a href="/column/282-capital-gains-tax-calculation-steps.html">칼럼 282</a>를 참고하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본·매매계약서</td><td>취득일·취득가액</td></tr>
<tr><td>주민등록 초본(주소 변동 이력)</td><td>실제 거주기간</td></tr>
<tr><td>세대원 주택 보유 현황</td><td>1세대 1주택 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2028년부터 집 팔 때</div><div class="t">"얼마나 살았나"<br>로 공제가 갈립니다</div><div class="series">세법 개정 series 4편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 님</div><div class="say">10년 가진 집,<br>세만 줬는데<br><span class="mk">공제 줄어요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2029년부터는<br><span class="hl">거주기간만</span> 봐요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">무엇이 바뀌나? →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2029년 이후 양도</div><div class="h1" style="margin-top:8px">공제율 한눈에</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1세대 1주택<br><span style="color:#1f8a57">거주 10년 80%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">그 밖의 주택<br><span style="color:#1b5fa8">거주 15년 30%</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">토지·상가<br><span style="color:#c0392b">보유 6~30% 그대로</span></div></div>
</div>
{FT(3, True, '소득세법 제95조(2028.1.1.)')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">세만 주고 10년 보유한 집,<br>2029년에 팔아도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제 20%를 받는다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 살지 않았다면<br><b style="font-weight:900">공제 0원</b>이에요(2028년은 10%).</div>
{FT(4, True, '소득세법 제95조②')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1주택·10년 보유·거주 2년 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년 양도</small><b style="color:#2fa36b;font-size:54px">5,815만</b></div><div class="op">vs</div><div class="bx"><small>2029년 양도</small><b style="color:#ff5c8a;font-size:54px">1억 746만</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>약 4,931만 원</b><span>과세분 양도차익 4억 원 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">10년 거주</b>했다면<br>언제 팔아도 80%</div>
{FT(5, True, '소득세법 제55조·제95조')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">미리</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">양도 시기 비교<br><span style="color:#1f8a57">2027년 말 vs 2028년</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">거주 증빙<br><span style="color:#1b5fa8">주민등록 초본</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">비사업용 토지<br><span style="color:#c0392b">2028년부터 공제 배제</span></div></div>
</div>
{FT(6, True, '소득세법 제95조④, 부칙 제11조')}</div>''',
CTA('집 파실 시기,', '<span class="hl">미리</span> 따져 보세요!', '2026.12.25'),
]
