import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 355
SLUG = 'real-estate-tax-calendar-2027-2028'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '집·땅을 언제 팔면 좋을까요? 2027·2028년 부동산 세금 달력 — 다주택 중과 완화(2027 +5%p→2028 +10%p), 10년 거주 1주택 기본공제 2,500만 원, 2028년 장특공 거주 중심·비사업용 토지 +20%p, 종부세 1주택 14억 원까지 한 장에'
DESC = '2026년 12월 22일 공포된 개정 소득세법·조세특례제한법·종합부동산세법의 부동산 관련 개정 사항을 시행 시점별로 모았습니다. 2027년 1월 1일 이후 양도분: 다주택 중과 대상 중 시행령 주택 +5%p(+10%p), 장기거주주택 양도소득 기본공제 2,500만 원, 공공매입임대 건설용 토지 감면 15%. 2027년 종부세: 1세대 1주택 실거주 공제 14억 원 등. 2028년 1월 1일 이후 양도분: 중과 +10%p(+15%p), 장기보유특별공제 거주기간 중심 개편, 비사업용 토지 +20%p·장특공 배제, 주택→상가 용도변경 보유기간. 2028년 토지분 종부세 45억 원 초과 4%. 각 항목은 개별 칼럼 링크로 확인. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제95조·제103조·제104조, 조특법 제97조의10, 종부세법 제8조·제13조·제14조 등(2026.12.22. 공포 개정)'
TAGS = ['부동산세금', '양도소득세', '종합부동산세', '다주택중과', '2027세법개정', '부산세무사']
ALTS = ['부동산 세금 달력 (표지)', '부동산 세금 달력 (상담 질문)', '부동산 세금 달력 (2027년)', '부동산 세금 달력 (O·X 퀴즈)', '부동산 세금 달력 (계산 예시)', '부동산 세금 달력 (2028년)', '부동산 세금 달력 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
<b>2026년 12월 22일 공포된 개정 세법</b>에는 부동산 세금이 바뀌는 내용이 유난히 많습니다. 그런데 바뀌는 시점이 <b>2027년 1월 1일</b>인 것과 <b>2028년 1월 1일</b>인 것이 섞여 있어서, "그래서 언제 파는 게 좋으냐"는 질문을 많이 받습니다. 그동안 하나씩 정리해 드린 내용을 <b>시점별 달력</b>으로 한 장에 모았습니다. 자세한 요건은 각 칼럼 링크에서 확인하시고, 실제 매도 시점은 꼭 개별 계산 후 정하시기 바랍니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2027년 1월 1일 이후 양도</b>: 시행령으로 정하는 다주택 중과 대상 주택 <b>+5%p(3주택 이상 등 +10%p)</b>, 10년 이상 거주 1주택 기본공제 <b>2,500만 원</b>.</li><li><b>2028년 1월 1일 이후 양도</b>: 중과 <b>+10%p(+15%p)</b>, 장기보유특별공제 <b>거주기간 중심</b>(2028년은 경과 규정), 비사업용 토지 <b>+20%p·장특공 배제</b>.</li><li><b>종부세</b>: 2027년분 1세대 1주택 실거주 공제 <b>14억 원</b>, 2028년분 토지 종합합산 45억 원 초과 <b>4%</b>.</li></ol>
<div class="small" style="margin-top:8px">(2026. 12. 22. 공포 소득세법(제22151호)·조세특례제한법(제22152호)·종합부동산세법(제22153호) 및 각 부칙 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"집 두 채 중 하나를 팔려는데, 올해 팔까요, 내년에 팔까요, 내후년에 팔까요?"</div>

<h2>1. 2027년 1월 1일부터</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>바뀌는 내용</th><th>자세히</th></tr>
<tr><td>다주택 중과</td><td>중과 대상 중 시행령으로 정하는 주택: 2027년 양도 <b>기본세율 +5%p</b>(3주택 이상 등 +10%p). 2026. 5. 10.~12. 31. 양도분도 2027년 이후 신고하면 같은 세율</td><td><a href="/column/327-multi-home-surcharge-relief-2027.html">칼럼 327</a></td></tr>
<tr><td>장기거주주택 기본공제</td><td>1세대 1주택·거주 10년 이상·양도가액 30억 원 이하: 양도소득 기본공제 <b>2,500만 원</b>(종전 250만 원)</td><td><a href="/column/333-long-residence-house-basic-deduction-25m-2027.html">칼럼 333</a></td></tr>
<tr><td>공공매입임대 건설용 토지</td><td>양도세 감면 <b>15%</b>(종전 10%), 2028년 말까지, 연 2억·5년 3억 원 한도</td><td><a href="/column/348-public-purchase-rental-land-sale-reduction-2028.html">칼럼 348</a></td></tr>
<tr><td>등록 임대주택 1채 임대소득</td><td>소득세 감면 1호 75%→50%, 30%→20% (2027년 소득분)</td><td><a href="/column/345-small-rental-house-reduction-one-unit-2027.html">칼럼 345</a></td></tr>
<tr><td>종부세(2027년 6월 1일 기준)</td><td>1세대 1주택 실거주 공제 <b>14억 원</b>(비거주 12억), 부부 공동명의 실거주 9억·비거주 6억 원, 장기보유 공제 → 거주기간 공제</td><td><a href="/column/328-comprehensive-real-estate-tax-2027-residence.html">칼럼 328</a></td></tr>
<tr><td>수도권 집 팔고 지방 이주</td><td>수도권 1주택 1세대가 2027~2028년 양도 후 6개월 안 이주: 60세 이상 50%(2028년 30%), 지방 주택 취득·이주 25%(15%)</td><td><a href="/column/361-capital-area-house-sale-relocation-reduction-2027.html">칼럼 361</a></td></tr>
<tr><td>공공주택 현물보상분양권</td><td>요건을 갖추면 조합원입주권으로 보아 1세대1주택 비과세·장기보유 공제</td><td><a href="/column/365-public-housing-in-kind-compensation-right-2027.html">칼럼 365</a></td></tr>
<tr><td>지방 세컨드홈 특례</td><td>2029년 말 취득분까지 연장, 대상 지역 추가</td><td><a href="/column/330-second-home-special-extended-2029.html">칼럼 330</a></td></tr>
</table></div>

<h2>2. 2028년 1월 1일부터</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>바뀌는 내용</th><th>자세히</th></tr>
<tr><td>다주택 중과</td><td>시행령 대상 주택 2028년 양도 <b>+10%p</b>(+15%p)</td><td><a href="/column/327-multi-home-surcharge-relief-2027.html">칼럼 327</a></td></tr>
<tr><td>장기보유특별공제(주택)</td><td>"얼마나 살았나" 중심으로 개편. 1세대 1주택은 2029년 양도부터 거주기간만(10년 80%), 2028년 한 해는 경과 규정</td><td><a href="/column/332-long-term-residence-deduction-2028.html">칼럼 332</a></td></tr>
<tr><td>비사업용 토지</td><td>개인 기본세율 <b>+20%p</b>(종전 +10%p)·장특공 배제, 법인 추가 법인세 20%</td><td><a href="/column/334-non-business-land-surcharge-2028.html">칼럼 334</a></td></tr>
<tr><td>조정지역 매입임대 아파트</td><td>적용기간(원칙 2028년) 중 양도 시 중과 +10%p(+15%p)·장특공 적용, 공공임대 공급 사업자에게 양도 시 2027년 25%·2028년 15% 감면</td><td><a href="/column/362-regulated-area-rental-apartment-special-2028.html">칼럼 362</a></td></tr>
<tr><td>주택 → 상가 용도변경</td><td>보유기간 = 실제 거주기간 + 상가로 가진 기간(2027년 이후 용도변경, 2028년 이후 양도)</td><td><a href="/column/339-house-to-commercial-conversion-holding-period-2028.html">칼럼 339</a></td></tr>
<tr><td>토지분 종부세(2028년분)</td><td>종합합산 과세표준 45억 원 초과 구간 <b>3% → 4%</b></td><td><a href="/column/351-land-comprehensive-real-estate-tax-2028.html">칼럼 351</a></td></tr>
</table></div>
<p class="small">※ 다주택 중과 완화 대상 주택, 장기거주 기간 계산 등 상당수 세부 요건은 시행령으로 정합니다. 이 글을 쓰는 2026년 12월 25일 현재 관련 시행령 개정은 공포되지 않았으므로, 매도 전 시행령 내용을 꼭 확인하세요.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>보유·거주 모두 10년 넘은 집 한 채(양도가액 30억 원 이하, 고가주택이라 일부 과세)를 팔아 과세되는 양도소득금액이 넉넉히 나오고, 한계세율이 24% 구간이라고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년에 양도</th><th>2027년에 양도</th></tr>
<tr><td>양도소득 기본공제</td><td>250만 원</td><td>2,500만 원</td></tr>
<tr><td>늘어나는 공제</td><td>—</td><td>2,250만 원</td></tr>
<tr><td>줄어드는 세금(지방소득세 포함, 약)</td><td>—</td><td><b>약 594만 원</b> (2,250만 × 24% × 1.1)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 2,250만 원은 그 장기거주주택의 양도소득금액에서만 빼 주므로, 양도소득금액이 그보다 작으면 효과도 작아집니다. 장기보유특별공제는 2028년부터 바뀌므로 2027년과 2028년 양도를 따로 비교해 보셔야 합니다.</p>

<h2>4. 매도 시점을 정하기 전에</h2>
<ul class="check">
<li>☐ <b>양도일</b>은 원칙적으로 잔금일(잔금 전 등기하면 등기접수일)입니다. 해가 바뀌는 시점의 잔금일을 꼭 확인하세요.</li>
<li>☐ 다주택자라면 <b>시행령으로 정할 중과 완화 대상 주택</b>에 내 집이 들어가는지 확인하세요.</li>
<li>☐ 1주택자라면 <b>거주기간</b>이 2028년 이후 공제에 결정적입니다. 실제 거주 증빙을 챙기세요.</li>
<li>☐ 종부세는 매년 <b>6월 1일</b> 소유자에게 나옵니다. 매도·증여 시점과 함께 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보유 부동산 목록·등기부등본</td><td>주택 수·취득일</td></tr>
<tr><td>주민등록초본(주소 이력)</td><td>거주기간</td></tr>
<tr><td>취득·필요경비 증빙</td><td>양도차익</td></tr>
<tr><td>매매 예정 계약 조건</td><td>잔금일·양도가액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sky">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#e0f0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">언제 팔면 좋을까요?</div><div class="t">2027·2028<br>부동산 세금 달력</div><div class="series">양도세 절세 series 40편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">집주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 님</div><div class="say">올해? 내년?<br>내후년?<br><span class="mk">언제 팔까요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년·2028년<br><span class="hl">바뀌는 게 달라요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">달력 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1.부터</div><div class="h1" style="margin-top:8px">이렇게 바뀌어요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">다주택 중과(시행령 대상)<br><span style="color:#c0392b">+5%p(+10%p)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">10년 거주 1주택<br><span style="color:#1b5fa8">기본공제 2,500만</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">종부세 1주택 실거주<br><span style="color:#1f8a57">공제 14억 원</span></div></div>
</div>
{FT(3, True, '소득세법 제103조·제104조, 종부세법 제8조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">계약서 쓴 날이<br>12월이면 올해<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">양도다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 원칙은<br><b style="font-weight:900">잔금일</b>(먼저 등기하면 등기일)이에요.</div>
{FT(4, True, '소득세법 제98조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10년 거주 1주택, 24% 구간 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">기본공제 효과</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 양도</small><b style="color:#2fa36b;font-size:58px">250만</b></div><div class="op">→</div><div class="bx"><small>2027년 양도</small><b style="color:#ff5c8a;font-size:58px">2,500만</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 세금</small><b>약 594만 원</b><span>2,250만 × 24% × 1.1</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도가액<br><b style="color:#e0463c">30억 원 이하</b></div>
{FT(5, True, '소득세법 제103조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2028.1.1.부터</div><div class="h1" style="margin-top:8px">이렇게 바뀌어요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">다주택 중과(시행령 대상)<br><span style="color:#c0392b">+10%p(+15%p)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">장기보유특별공제<br><span style="color:#1b5fa8">거주기간 중심</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">비사업용 토지<br><span style="color:#1f8a57">+20%p·장특공 배제</span></div></div>
</div>
{FT(6, True, '소득세법 제95조·제104조')}</div>""",
CTA('부동산 매도 시점,', '<span class="hl">잔금일</span>부터 계산하세요!', '2026.12.25'),
]
