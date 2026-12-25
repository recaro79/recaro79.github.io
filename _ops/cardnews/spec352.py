import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 352
SLUG = 'sme-special-tax-reduction-changes-2027'
CAT = '법인세·종합소득세'
DATE = '2026-12-25'
TITLE = '중소기업 특별세액감면, 2027년 과세연도부터 이렇게 바뀝니다 — 10년 이상 성실 소기업 감면율 10% 가산(110%) 폐지, 수도권 중기업 출판·공연기획 등 15%, 중소기업을 졸업해도 3년간 감면'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제7조로 2027년 1월 1일 이후 개시하는 과세연도부터 중소기업 특별세액감면에서 ① 10년 이상 계속 경영·종합소득금액 1억 원 이하·성실사업자 요건을 갖춘 경우 감면율에 100분의 110을 곱하던 규정(제7조②)이 삭제되고, ② 수도권 중기업의 출판업·공연기획업 등 창작·예술·여가 관련 서비스업 사업장 감면율이 15%가 되며, ③ 최초로 중소기업에 해당하지 않게 된 경우 3년간 5%·2.5%·7.5% 감면하는 규정이 신설됩니다. 2026년 이전 개시 과세연도 소득은 종전 110% 규정(부칙 제2조③). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제7조①③(2027.1.1. 시행), 법률 제22152호 부칙 제2조'
TAGS = ['중소기업특별세액감면', '개인사업자', '법인세', '종합소득세', '2027세법개정', '부산세무사']
ALTS = ['중소기업 특별세액감면 2027 (표지)', '중소기업 특별세액감면 2027 (상담 질문)', '중소기업 특별세액감면 2027 (바뀌는 것)', '중소기업 특별세액감면 2027 (O·X 퀴즈)', '중소기업 특별세액감면 2027 (계산 예시)', '중소기업 특별세액감면 2027 (챙길 것)', '중소기업 특별세액감면 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
제조업·건설업·음식점업 등 감면 업종을 하는 중소기업 사장님이라면 매년 소득세·법인세에서 5~30%를 깎아 주는 <b>중소기업 특별세액감면</b>(기본 내용은 <a href="/column/64-sme-special-tax-reduction.html">칼럼 64</a>)을 받고 계실 겁니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2027년 1월 1일 이후 시작하는 과세연도</b>(개인사업자는 2027년 귀속분, 2028년 5월 신고)부터 이 감면이 일부 달라집니다. 특히 <b>10년 넘게 성실하게 사업해 온 소기업 사장님께 주던 10% 가산</b>이 없어집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>110% 가산 폐지</b>: 10년 이상 계속 경영 + 종합소득금액 1억 원 이하 + 성실사업자 요건을 갖추면 감면율에 110%를 곱하던 규정이 삭제됩니다(2026년 귀속분까지는 종전대로).</li><li><b>수도권 중기업</b>의 출판업·공연기획업 등 창작·예술·여가 관련 서비스업(시행령으로 정함) 사업장 감면율 <b>15%</b>(종전 출판업 10%).</li><li><b>중소기업 졸업 후 3년</b>: 2027년 이후 최초로 중소기업에서 벗어나도 3년간 <b>5%·2.5%·7.5%</b>(종전 감면 구분별) 감면이 신설됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제7조①②③, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제2조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"15년째 공장을 하고 있어서 감면을 10% 더 받았는데, 내년에도 받을 수 있나요?"</div>

<h2>1. 감면율 표 — 2027년 이후 개시 과세연도</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>사업장</th><th>감면율</th></tr>
<tr><td rowspan="3">소기업</td><td>수도권 — 도매·소매업, 의료업</td><td>10%</td></tr>
<tr><td>수도권 — 그 밖의 감면 업종</td><td>20%</td></tr>
<tr><td>수도권 외 — 도매·소매업, 의료업 / 그 밖의 감면 업종</td><td>10% / 30%</td></tr>
<tr><td rowspan="2">중기업</td><td>수도권 — 출판업·공연기획업 등 창작·예술·여가 관련 서비스업</td><td><b>15%</b>(종전 출판업 10%)</td></tr>
<tr><td>수도권 외 — 도매·소매업, 의료업 / 그 밖의 감면 업종</td><td>5% / 15%</td></tr>
</table></div>
<p class="small">※ 통관 대리 및 관련 서비스업은 일부 구분에서 감면율의 50%만 적용합니다. 감면 한도는 연 1억 원(상시근로자가 줄면 1명당 500만 원씩 차감)으로 같습니다. 내국법인 본점이 수도권에 있으면 모든 사업장을 수도권으로 봅니다.</p>

<h2>2. 110% 가산 폐지와 졸업 후 3년 감면</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>2026년 이전 개시 과세연도</th><th>2027년 이후 개시 과세연도</th></tr>
<tr><td>장수 성실 소기업 가산</td><td>10년 이상 계속 경영, 종합소득금액 1억 원 이하, 성실사업자 요건 → 감면율 × 110%</td><td><b>삭제</b></td></tr>
<tr><td>중소기업 졸업 후</td><td>—</td><td>최초로 중소기업에 해당하지 않게 된 과세연도 개시일부터 3년 이내 끝나는 과세연도까지: 수도권 중기업 출판·공연기획 등 구분 <b>5%</b>, 수도권 외 도매업등 <b>2.5%</b>, 수도권 외 그 밖의 업종 <b>7.5%</b></td></tr>
</table></div>
<p class="small">※ 졸업 후 감면은 2027년 1월 1일 이후 개시하는 과세연도에 최초로 중소기업에 해당하지 않게 되는 경우부터 적용합니다(부칙 제2조②). 2026년 이전에 개시한 과세연도에 발생한 소득은 110% 가산 규정을 종전대로 적용합니다(부칙 제2조③).</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>수도권 외 지역에서 15년째 제조업을 하는 개인 소기업 사장님(종합소득금액 1억 원 이하, 성실사업자 요건 충족)의 감면 대상 산출세액이 <b>1,500만 원</b>이라고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>감면세액</th></tr>
<tr><td>2026년 귀속(2027년 5월 신고)</td><td>1,500만 × 30% × 110%</td><td>495만 원</td></tr>
<tr><td>2027년 귀속(2028년 5월 신고)</td><td>1,500만 × 30%</td><td><b>450만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 감면세액이 45만 원 줄어듭니다. 실제로는 감면 대상 소득 비율, 최저한세, 농어촌특별세, 다른 공제와의 중복 배제 등에 따라 달라집니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 2026년 귀속 신고(2027년 5월·법인은 2027년 3월)까지는 <b>110% 가산</b>을 빠뜨리지 말고 적용하세요.</li>
<li>☐ 회사가 커져 중소기업 기준을 벗어날 예정이라면 <b>졸업 후 3년 감면</b>과 중소기업 유예기간을 함께 확인하세요.</li>
<li>☐ 출판·공연기획 등 업종의 수도권 중기업은 2027년분부터 감면율이 올라갑니다.</li>
<li>☐ 상시근로자 수가 줄면 감면 한도가 줄어드니 인원 계획도 함께 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증·업종코드</td><td>감면 업종·사업장 소재지</td></tr>
<tr><td>최근 3년 결산서·신고서</td><td>매출액·중소기업 해당 여부</td></tr>
<tr><td>상시근로자 명부</td><td>감면 한도</td></tr>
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
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">중소기업 사장님</div><div class="t">특별세액감면<br>2027년 달라져요</div><div class="series">세법 개정 series 24편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">윤○○ 사장님</div><div class="say">15년째 공장,<br>10% 더 받던 감면<br><span class="mk">내년에도요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년분부터<br><span class="hl">가산 폐지</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 개시 과세연도부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">장수 성실 소기업<br><span style="color:#c0392b">110% 가산 폐지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">수도권 중기업 출판 등<br><span style="color:#1b5fa8">15%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">중소기업 졸업 후<br><span style="color:#1f8a57">3년간 감면 신설</span></div></div>
</div>
{FT(3, True, '조특법 제7조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2027년 5월 신고하는<br>2026년 소득도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">가산이 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2026년 귀속분은<br><b style="font-weight:900">110% 그대로</b>예요.</div>
{FT(4, True, '부칙 제2조③')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">지방 제조 소기업, 산출세액 1,500만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">감면세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 귀속</small><b style="color:#2fa36b;font-size:58px">495만</b></div><div class="op">→</div><div class="bx"><small>2027년 귀속</small><b style="color:#ff5c8a;font-size:58px">450만</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 감면</small><b>45만 원</b><span>30% × 110% → 30%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">10년 이상·성실사업자<br><b style="color:#e0463c">요건 충족 가정</b></div>
{FT(5, True, '조특법 제7조①②')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">사장님 체크</div><div class="h1" style="margin-top:8px">이것만 챙기세요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2026년 귀속 신고<br><span style="color:#1f8a57">110% 가산 적용</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">중소기업 졸업 예정<br><span style="color:#1b5fa8">3년 감면 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상시근로자 감소<br><span style="color:#c0392b">한도 축소 주의</span></div></div>
</div>
{FT(6, True, '조특법 제7조, 부칙 제2조')}</div>""",
CTA('중소기업 감면,', '<span class="hl">2026년분</span>부터 꼼꼼히!', '2026.12.25'),
]
