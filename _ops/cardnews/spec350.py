import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 350
SLUG = 'childbirth-support-pregnancy-tax-free-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '2027년부터 회사 출산지원금, 임신 중에 받아도 비과세입니다 — 임신기간부터 출생 후 2년까지 두 차례 전액 비과세, 보육수당 월 20만 원은 위탁아동도, 퇴직 임원의 자사 제품 할인도 일정 금액까지 비과세'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제12조로 2027년 1월 1일 이후 지급분부터 근로자 출산지원금 비과세 기간이 "자녀 출생일 이후 2년 이내"에서 "출산 전 임신기간과 출생일부터 2년까지"로 넓어지고(최대 두 차례 전액), 6세 이하 자녀 보육수당(1명당 월 20만 원) 비과세 대상에 가정위탁 아동이 포함되며, 퇴직한 임원·종업원이 받는 자사 재화·용역 할인금액도 요건을 갖추면 대통령령으로 정하는 금액까지 비과세됩니다. 부칙 제2조②·제3조. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제12조3호머목1)2)·5호아목4)·5호차목(2027.1.1. 시행), 법률 제22151호 부칙 제2조②·제3조'
TAGS = ['출산지원금비과세', '보육수당', '근로소득', '비과세급여', '2027세법개정', '부산세무사']
ALTS = ['출산지원금 비과세 2027 (표지)', '출산지원금 비과세 2027 (상담 질문)', '출산지원금 비과세 2027 (바뀌는 것)', '출산지원금 비과세 2027 (O·X 퀴즈)', '출산지원금 비과세 2027 (계산 예시)', '출산지원금 비과세 2027 (챙길 것)', '출산지원금 비과세 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
직원에게 주는 <b>출산지원금</b>은 자녀 출생일 이후 2년 안에 두 번까지 금액 제한 없이 비과세된다는 내용을 <a href="/column/188-employee-childbirth-support-tax-free.html">칼럼 188</a>에서 정리해 드렸습니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2027년 1월 1일 이후 지급분</b>부터는 <b>아이가 태어나기 전, 임신 중에 지급한 출산지원금</b>도 비과세 기간에 들어갑니다. 보육수당 비과세 대상도 넓어지고, 퇴직한 임원·직원이 받는 자사 제품 할인에 대한 비과세 규정도 새로 생겼습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>출산지원금</b>: 비과세 기간이 "출생일 이후 2년 이내" → <b>"출산 전 임신기간 + 출생일부터 2년까지"</b>. 최대 두 차례, 금액 제한 없이 전액 비과세(대표와 특수관계인 직원 제외)는 그대로.</li><li><b>보육수당</b>(6세 이하 자녀 1명당 월 20만 원 이내): 비과세 대상 자녀에 <b>가정위탁 아동(위탁아동)</b>도 포함. 종교인 보육 관련 지급액도 같음.</li><li><b>퇴직한 임원·종업원</b>이 받는 자사 재화·용역 <b>할인금액</b>: 재판매 금지, 퇴직자 공통 기준 요건을 갖추면 대통령령으로 정하는 금액까지 비과세.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제12조제3호머목1)2)·제5호아목4)·제5호차목, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제2조②·제3조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"직원이 임신했다고 해서 미리 출산축하금을 주려는데, 태어나기 전에 줘도 비과세가 되나요?"</div>

<h2>1. 출산지원금 — 비과세 기간이 임신기간까지</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 지급분까지</th><th>2027년 1월 1일 이후 지급분</th></tr>
<tr><td>비과세 기간</td><td>자녀 출생일 이후 2년 이내</td><td><b>출산 전 임신기간</b>과 출생일부터 2년까지</td></tr>
<tr><td>횟수·금액</td><td colspan="2">사용자로부터 최대 두 차례, 전액 비과세(같음)</td></tr>
<tr><td>제외</td><td colspan="2">사용자와 대통령령으로 정하는 특수관계에 있는 근로자(같음)</td></tr>
</table></div>
<p class="small">※ 2027년 1월 1일 이후 "소득을 지급받는 경우"부터 적용됩니다(부칙 제2조②). 2026년 12월 31일까지 출생 전에 지급한 금액은 종전 규정에 따라 비과세 기간 밖입니다. 두 차례의 구체적인 기준 등은 시행령으로 정합니다.</p>

<h2>2. 보육수당·퇴직자 할인</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>개정 내용</th><th>적용</th></tr>
<tr><td>보육수당(근로자)</td><td>6세 이하 자녀 1명당 월 20만 원 이내 비과세 — 자녀에 <b>위탁아동</b>(「아동복지법」에 따른 가정위탁 아동, 제50조①3호마목) 포함</td><td>2027년 이후 지급분</td></tr>
<tr><td>보육 관련 지급액(종교인)</td><td>같은 방식으로 위탁아동 포함</td><td>2027년 이후 지급분</td></tr>
<tr><td>퇴직 임원등 할인</td><td>퇴직한 임원·종업원이 본인 소비 목적으로 받는 자사 재화·용역 할인 — 재판매 금지 기간, 퇴직자 공통 기준 요건을 갖추면 시행령 금액까지 비과세</td><td>2027년 이후 제공·구입분(그 전에 계약·계약금 지급이 확인되면 제외)</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>총급여 5천만 원인 직원(대표와 특수관계 없음)에게 회사가 <b>출산 전 임신 중</b>에 출산지원금 <b>1,000만 원</b>을 지급한다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 12월에 지급</th><th>2027년 1월 이후 지급</th></tr>
<tr><td>비과세 여부</td><td>출생 전 지급이라 비과세 기간 밖 → 근로소득 과세</td><td><b>비과세</b>(두 차례 중 한 차례)</td></tr>
<tr><td>늘어나는 세금(약)</td><td>1,000만 원 × 16.5% ≈ <b>165만 원</b></td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 세율 15% 구간(지방소득세 포함 16.5%)이 유지된다고 단순 가정했으며, 실제 금액은 다른 공제에 따라 달라집니다. 출산 후 2년 안에 한 번 더 비과세로 지급할 수 있습니다.</p>

<h2>4. 사장님이 챙기실 것</h2>
<ul class="check">
<li>☐ 출산지원금 지급 규정(사내 기준)에 <b>임신 중 지급</b>을 넣을지 검토하세요.</li>
<li>☐ 지급 시 임신·출생 사실을 확인할 수 있는 서류를 보관하세요.</li>
<li>☐ 대표의 친족 등 <b>특수관계 직원</b>은 비과세 대상에서 빠집니다.</li>
<li>☐ 위탁아동을 키우는 직원의 보육수당도 2027년분부터 월 20만 원까지 비과세로 처리하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사내 출산지원 규정</td><td>지급 시기·횟수·금액</td></tr>
<tr><td>직원 가족관계·임신 확인 서류</td><td>비과세 요건</td></tr>
<tr><td>급여대장</td><td>비과세 항목 구분</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.35"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">회사 출산지원금</div><div class="t">2027년부터<br>임신 중에도 비과세</div><div class="series">세법 개정 series 22편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 대표님</div><div class="say">태어나기 전에<br>축하금 줘도<br><span class="mk">비과세인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 지급분부터<br><span class="hl">비과세</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 지급분부터</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">출산지원금<br><span style="color:#c0392b">임신기간 + 출생 후 2년</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">보육수당 월 20만<br><span style="color:#1b5fa8">위탁아동 포함</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">퇴직자 자사 할인<br><span style="color:#1f8a57">일정액 비과세</span></div></div>
</div>
{FT(3, True, '소득세법 제12조3호머목·5호차목')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">대표님 자녀 직원의<br>출산지원금도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">비과세다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 특수관계 직원은<br><b style="font-weight:900">비과세에서 제외</b>돼요.</div>
{FT(4, True, '소득세법 제12조3호머목1)')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">임신 중 1,000만 원 지급 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">직원 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 지급</small><b style="color:#ff5c8a;font-size:58px">약 165만</b></div><div class="op">→</div><div class="bx"><small>2027년 지급</small><b style="color:#2fa36b;font-size:58px">0원</b></div></div>
<div class="total" style="top:610px"><small>출생 후 2년 안에</small><b>한 번 더</b><span>최대 두 차례 전액 비과세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">15% 구간 가정<br><b style="color:#e0463c">지방소득세 포함</b></div>
{FT(5, True, '소득세법 제12조3호머목1)')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">사장님 체크</div><div class="h1" style="margin-top:8px">이것만 챙기세요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">사내 규정<br><span style="color:#1f8a57">임신 중 지급 반영</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">증빙<br><span style="color:#1b5fa8">임신·출생 확인 서류</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">특수관계 직원<br><span style="color:#c0392b">비과세 제외</span></div></div>
</div>
{FT(6, True, '소득세법 제12조, 부칙 제2조②')}</div>""",
CTA('출산지원금,', '<span class="hl">지급 시기</span>부터 챙기세요!', '2026.12.25'),
]
