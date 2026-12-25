import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 340
SLUG = 'sme-employee-tax-reduction-2029-regional'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '중소기업 취업자 소득세 감면, 2029년 취업분까지 연장되고 지방일수록 더 길어집니다 — 청년 90% 감면 5년(1권역)~10년(4권역), 그 밖의 대상자는 3년간 70%~90%, 연 200만 원 한도는 그대로'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제30조로 중소기업 취업자 소득세 감면의 취업 기한이 2026년 12월 31일에서 2029년 12월 31일로 연장되고, 2027년 1월 1일 이후 발생하는 근로소득부터 사업장 소재 권역(1~4권역, 시행령으로 정함)에 따라 청년은 5·6·7·10년간 90%, 60세 이상·장애인·경력단절 근로자 등은 3년간 70·75·80·90%를 감면합니다(과세기간별 200만 원 한도). 2025년 말 현재 감면기간이 남은 근로자도 2027년 이후 소득부터 새 기간을 적용합니다. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제30조(2027.1.1. 시행), 법률 제22152호 부칙 제12조'
TAGS = ['중소기업취업자감면', '청년소득세감면', '연말정산', '근로소득', '2027세법개정', '부산세무사']
ALTS = ['중소기업 취업자 감면 2027 (표지)', '중소기업 취업자 감면 2027 (상담 질문)', '중소기업 취업자 감면 2027 (바뀌는 것)', '중소기업 취업자 감면 2027 (O·X 퀴즈)', '중소기업 취업자 감면 2027 (권역별 기간)', '중소기업 취업자 감면 2027 (챙길 것)', '중소기업 취업자 감면 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
중소기업에 취업한 청년은 소득세의 90%(연 200만 원 한도)를 5년 동안 감면받습니다(<a href="/column/146-sme-youth-employee-tax-reduction.html">칼럼 146</a>). 이 감면은 지금 법률상 <b>2026년 12월 31일까지 취업</b>한 분만 받을 수 있었는데, <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>2029년 12월 31일 취업분까지 연장</b>되었습니다. 그리고 <b>2027년부터는 회사(사업장)가 있는 지역에 따라</b> 감면기간과 감면율이 달라집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>취업 기한</b>: 2026.12.31. → <b>2029.12.31.</b> 취업분까지 연장.</li><li><b>청년</b>: 90% 감면, 기간은 사업장 권역에 따라 <b>1권역 5년 · 2권역 6년 · 3권역 7년 · 4권역 10년</b>.</li><li><b>60세 이상·장애인·경력단절 근로자 등</b>: 3년간 <b>1권역 70% · 2권역 75% · 3권역 80% · 4권역 90%</b>. 모두 과세기간별 <b>200만 원 한도</b>. 1~4권역은 시행령으로 정합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제30조(2027. 1. 1. 시행), 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제12조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"내년 3월에 중소기업에 입사합니다. 청년 소득세 감면이 올해로 끝난다던데, 저는 못 받나요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>지금</th><th>2027년 1월 1일 이후 발생 소득부터</th></tr>
<tr><td>취업 기한</td><td>2026.12.31.까지 취업</td><td><b>2029.12.31.</b>까지 취업</td></tr>
<tr><td>청년 감면</td><td>5년, 90%</td><td>90%, <b>1권역 5년 / 2권역 6년 / 3권역 7년 / 4권역 10년</b></td></tr>
<tr><td>청년 병역 후 복직</td><td>복직일부터 2년(최초 취업일부터 7년 안)</td><td>복직일부터 2년(최초 취업일부터 권역별 7·8·9·12년 안)</td></tr>
<tr><td>그 밖의 대상자</td><td>3년, 70%</td><td>3년, <b>1권역 70% / 2권역 75% / 3권역 80% / 4권역 90%</b></td></tr>
<tr><td>한도</td><td colspan="2">과세기간별 200만 원 — 같음</td></tr>
</table></div>
<p class="small">※ 권역은 근로자가 근무하는 <b>사업장 소재지</b>로 정하며, 1~4권역(지방우대권역)의 구체적인 지역은 개정 시행령에서 정합니다. 이 글은 시행령이 나오면 지역 구분을 보완하겠습니다. 감면 대상 청년의 나이, 대상 업종·제외 기업(대기업·일부 업종 등) 요건은 지금처럼 시행령에 따릅니다.</p>

<h2>2. 이미 감면받고 계신 분은요?</h2>
<ul class="check">
<li>☐ <b>2026년 이전에 취업</b>했고 <b>2025년 12월 31일 현재 감면기간이 끝나지 않은</b> 분은, 새 감면기간 중 <b>2027년 이후 발생하는 소득</b>에 새 규정을 적용합니다(부칙 제12조②).</li>
<li>☐ 예를 들어 4권역 사업장에 다니는 청년이라면, 감면기간이 최초 취업일부터 10년이 되는 달까지로 늘어날 수 있습니다.</li>
<li>☐ 감면기간은 이직·재취업과 관계없이 <b>최초로 감면받은 취업일</b>부터 셉니다(지금과 같음).</li>
</ul>

<h2>3. 권역별 최대 감면액 (청년, 매년 한도까지 감면받는 경우)</h2>
<div class="tbl"><table>
<tr><th>사업장 권역</th><th>감면기간</th><th>연 한도</th><th>최대 감면 합계</th></tr>
<tr><td>1권역</td><td>5년</td><td>200만 원</td><td>약 1,000만 원</td></tr>
<tr><td>2권역</td><td>6년</td><td>200만 원</td><td>약 1,200만 원</td></tr>
<tr><td>3권역</td><td>7년</td><td>200만 원</td><td>약 1,400만 원</td></tr>
<tr><td>4권역</td><td>10년</td><td>200만 원</td><td><b>약 2,000만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 실제 감면액은 매년 소득세(결정세액)의 90%와 200만 원 중 적은 금액이며, 취업 연도·마지막 연도는 일부 기간만 해당하므로 합계가 더 적을 수 있습니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 감면을 받으려면 <b>회사(원천징수의무자)에 감면 신청서</b>를 내야 합니다. 퇴직했다면 주소지 세무서에 신청할 수 있습니다.</li>
<li>☐ 요건이 안 되는데 감면받으면 덜 낸 세금의 <b>105%</b>를 추가로 냅니다. 회사 업종·규모 요건을 먼저 확인하세요.</li>
<li>☐ 감면 신청을 놓쳤다면 5월 종합소득세 신고나 경정청구로 돌려받을 수 있습니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로계약서·재직증명서</td><td>최초 취업일·사업장 소재지</td></tr>
<tr><td>주민등록등본·병적증명서</td><td>청년 나이·병역 기간</td></tr>
<tr><td>원천징수영수증</td><td>결정세액·기존 감면 내역</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff0b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffffff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">중소기업 취업자 감면</div><div class="t">2029년 취업분까지<br>지방은 최대 10년</div><div class="series">세법 개정 series 12편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">취업 준비생의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 님</div><div class="say">내년 3월 입사,<br>청년 감면<br><span class="mk">끝났나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2029년 취업분까지<br><span class="hl">연장</span>됐어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 소득부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">취업 기한<br><span style="color:#1f8a57">2029.12.31.까지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">청년 90%<br><span style="color:#1b5fa8">권역별 5~10년</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">그 밖의 대상자<br><span style="color:#c0392b">3년 70~90%</span></div></div>
</div>
{FT(3, True, '조특법 제30조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">감면 한도도<br>연 200만 원에서<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">더 늘어났다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 한도는 <b style="font-weight:900">연 200만 원</b><br>그대로, 기간이 늘어요.</div>
{FT(4, True, '조특법 제30조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">청년·매년 한도까지 감면 시</div><div class="h1" style="font-size:62px;margin-top:6px">최대 감면</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1권역 5년</small><b style="color:#ff5c8a;font-size:58px">1,000만</b></div><div class="op">→</div><div class="bx"><small>4권역 10년</small><b style="color:#2fa36b;font-size:58px">2,000만</b></div></div>
<div class="total" style="top:610px"><small>연 한도</small><b>200만 원</b><span>소득세의 90%와 200만 원 중 적은 금액</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">권역 구분은<br><b style="color:#e0463c">시행령으로 정해요</b></div>
{FT(5, True, '조특법 제30조①1호')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">입사하면</div><div class="h1" style="margin-top:8px">챙길 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">감면 신청서<br><span style="color:#1f8a57">회사에 제출</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">회사 요건 확인<br><span style="color:#1b5fa8">업종·규모</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">놓쳤다면<br><span style="color:#c0392b">경정청구</span></div></div>
</div>
{FT(6, True, '조특법 제30조②~⑤')}</div>""",
CTA('중소기업 취업 감면,', '<span class="hl">신청</span>부터 하세요!', '2026.12.25'),
]
