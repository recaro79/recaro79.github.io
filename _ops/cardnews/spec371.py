import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 371
SLUG = 'freelancer-withholding-2-2-percent-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '프리랜서 3.3% 원천징수, 2027년 1월 지급분부터 2.2%로 낮아집니다 — 사업소득 원천징수세율 3%→2%, 의료보건 용역·보험설계사·방문판매원·음료배달원은 3% 그대로, 최종 세금은 5월 신고로 정산'
DESC = '2026년 12월 22일 공포된 개정 소득세법(법률 제22151호) 제129조①3호로 2027년 1월 1일 이후 지급하는 원천징수대상 사업소득(프리랜서·강사 등 인적용역)의 원천징수세율이 100분의 3에서 100분의 2로 낮아집니다(부칙 제16조). 지방소득세(소득세의 10%, 지방세법 제103조의13)를 더하면 3.3%에서 2.2%. 대통령령으로 정하는 의료보건 용역, 보험모집인·방문판매원·음료품 계약배달원은 3%, 외국인 직업운동가는 20% 유지. 원천징수는 미리 내는 세금이라 최종 세액은 5월 종합소득세 신고로 정산합니다. 2026-12-25 공포 법령 기준.'
OGDESC = '소득세법 제129조①3호(2027.1.1. 시행), 법률 제22151호 부칙 제16조, 지방세법 제103조의13'
TAGS = ['프리랜서', '3.3%', '원천징수', '사업소득', '2027세법개정', '부산세무사']
ALTS = ['프리랜서 원천징수 2.2% (표지)', '프리랜서 원천징수 2.2% (상담 질문)', '프리랜서 원천징수 2.2% (바뀌는 것)', '프리랜서 원천징수 2.2% (O·X 퀴즈)', '프리랜서 원천징수 2.2% (계산 예시)', '프리랜서 원천징수 2.2% (3% 유지 업종)', '프리랜서 원천징수 2.2% (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
강사·디자이너·작가처럼 사업자등록 없이 일하고 대가를 받는 프리랜서분들은 그동안 <b>3.3%</b>(소득세 3% + 지방소득세 0.3%)를 떼고 받으셨습니다(<a href="/column/124-freelancer-3-3-income-tax.html">칼럼 124</a>). <b>2026년 12월 22일 공포된 개정 소득세법</b>으로 <b>2027년 1월 1일 이후 지급하는 대가</b>부터는 원칙적으로 <b>2.2%</b>(소득세 2% + 지방소득세 0.2%)만 뗍니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>원천징수대상 사업소득의 원천징수세율이 <b>3%에서 2%</b>로 낮아집니다. 지방소득세까지 <b>3.3% → 2.2%</b>이고, <b>2027년 1월 1일 이후 지급분</b>부터 적용됩니다.</li><li><b>의료보건 용역</b>(시행령으로 정함), <b>보험설계사·방문판매원·음료 계약배달원</b>은 <b>3%(3.3%) 그대로</b>, 외국인 프로선수는 20% 그대로입니다.</li><li>원천징수는 <b>미리 내는 세금</b>일 뿐이라 1년 세금 총액은 같고, 덜 뗀 만큼 <b>5월 신고 때 환급이 줄거나 추가 납부</b>가 생길 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제129조①3호, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제16조, 지방세법 제103조의13 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"학원 강의료를 받을 때마다 3.3%를 떼였는데, 내년부터는 덜 뗀다면서요? 그럼 세금이 줄어드는 건가요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 12월 31일까지 지급</th><th>2027년 1월 1일 이후 지급</th></tr>
<tr><td>원천징수대상 사업소득(일반 프리랜서·강사 등)</td><td>소득세 3% + 지방소득세 0.3% = <b>3.3%</b></td><td>소득세 2% + 지방소득세 0.2% = <b>2.2%</b></td></tr>
<tr><td>대통령령으로 정하는 의료보건 용역</td><td>3.3%</td><td><b>3.3% 유지</b></td></tr>
<tr><td>보험모집인(실적 수당)·방문판매원·후원방문판매원·음료품 계약배달원</td><td>3.3%</td><td><b>3.3% 유지</b></td></tr>
<tr><td>외국인 직업운동가(프로스포츠구단 계약)</td><td>20%</td><td>20% 유지</td></tr>
</table></div>
<p class="small">※ 기준은 용역을 제공한 날이 아니라 <b>대가를 지급하는 날</b>입니다(부칙 제16조). 2026년 12월에 일하고 2027년 1월에 받으면 2.2%입니다. 3%가 유지되는 "의료보건 용역"의 구체적 범위는 시행령으로 정하는데, 2026-12-25 현재 개정 시행령은 아직 나오지 않았습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>2027년에 강의료로 <b>3,000만 원</b>을 받는 강사님이 다른 소득 없이 5월에 신고한 결과 소득세 결정세액이 <b>70만 원</b>이라고 가정하면(지방소득세 제외),</p>
<div class="tbl"><table>
<tr><th>구분</th><th>3% 원천징수(종전)</th><th>2% 원천징수(2027년 지급분)</th></tr>
<tr><td>1년 동안 미리 낸 소득세</td><td>90만 원</td><td>60만 원</td></tr>
<tr><td>5월 신고 결정세액</td><td>70만 원</td><td>70만 원</td></tr>
<tr><td>5월 정산</td><td><b>20만 원 환급</b></td><td><b>10만 원 추가 납부</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 결정세액은 경비(단순경비율·장부), 공제, 다른 소득에 따라 달라집니다. 매달 손에 쥐는 돈은 늘지만 1년 세금 총액은 원천징수율과 상관없이 같습니다.</p>

<h2>3. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>프리랜서</b>: 2027년 지급분부터 2.2%인지 지급명세를 확인하고, 5월 추가 납부에 대비해 덜 뗀 금액(약 1%)을 따로 모아 두세요.</li>
<li>☐ <b>지급하는 사장님</b>: 2027년 1월 지급분부터 원천징수율을 2%(지방소득세 0.2%)로 바꾸세요. 업종이 의료보건·보험모집·방문판매·음료배달이면 3%를 유지합니다.</li>
<li>☐ 원천징수를 잘못하면 원천징수 등 납부지연가산세가 붙을 수 있으니 급여·지급 프로그램 설정을 1월 전에 확인하세요.</li>
<li>☐ 5월 종합소득세 신고 때 환급·추가 납부 여부는 경비 처리 방식에 따라 달라집니다(<a href="/column/90-estimated-income-expense-rate.html">칼럼 90</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업소득 원천징수영수증·지급명세서</td><td>지급일·원천징수세율</td></tr>
<tr><td>용역 계약서</td><td>용역 종류(3% 유지 업종 여부)</td></tr>
<tr><td>경비 증빙(카드·영수증)</td><td>5월 신고 시 경비 처리</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">프리랜서 원천징수</div><div class="t">3.3% →<br>2.2%로 낮아져요</div><div class="series">종합소득세 절세 series 44편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">강사님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 강사님</div><div class="say">내년부터 덜 뗀다면<br>세금이<br><span class="mk">줄어드는 건가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">미리 내는 돈만 줄고<br><span class="hl">5월에 정산</span>해요</div></div>
<img class="ch" src="ch/smile-wave.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027년 1월 1일 지급분부터</div><div class="h1" style="margin-top:8px">이렇게 바뀝니다</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">소득세 3% →<br><span style="color:#c0392b">2%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지방소득세 0.3% →<br><span style="color:#1b5fa8">0.2%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">합계 3.3% →<br><span style="color:#1f8a57">2.2%</span></div></div>
</div>
{FT(3, True, '소득세법 제129조①3호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 12월에 일하고<br>2027년 1월에 받으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">3.3%를 뗀다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 기준은 <b style="font-weight:900">지급하는 날</b>이라<br>2027년 1월 지급분은 2.2%예요.</div>
{FT(4, True, '부칙 제16조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">강의료 3,000만 원, 결정세액 70만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">5월 정산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>3% 원천징수</small><b style="color:#2fa36b;font-size:50px">20만 환급</b></div><div class="op">vs</div><div class="bx"><small>2% 원천징수</small><b style="color:#ff5c8a;font-size:50px">10만 납부</b></div></div>
<div class="total" style="top:610px"><small>1년 세금 총액은</small><b>70만 원 똑같아요</b><span>지방소득세 제외</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">덜 뗀 약 1%는<br><b style="color:#e0463c">5월 대비 저축</b>하세요</div>
{FT(5, True, '소득세법 제129조①3호')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이런 분은</div><div class="h1" style="margin-top:8px">3.3% 그대로</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">의료보건 용역<br><span style="color:#1f8a57">시행령으로 범위 정함</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">보험설계사<br><span style="color:#1b5fa8">모집 실적 수당</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">방문판매·음료배달<br><span style="color:#c0392b">판매 실적 수당</span></div></div>
</div>
{FT(6, True, '소득세법 제129조①3호 가·나목')}</div>""",
CTA('프리랜서 5월 신고,', '<span class="hl">미리</span> 준비하세요!', '2026.12.25'),
]
