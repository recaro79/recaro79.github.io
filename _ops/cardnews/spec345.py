import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 345
SLUG = 'small-rental-house-reduction-one-unit-2027'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '등록 임대주택 1채만 세놓고 계신다면, 2027년 소득분부터 소득세 감면율이 줄어듭니다 — 장기일반민간임대 1호 75%→50%, 그 밖의 임대주택 1호 30%→20%, 2호 이상은 50%·20% 그대로, 2026년 소득분은 종전대로'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제96조로 소형주택 임대사업자 세액감면의 1호·2호 이상 구분이 없어져, 2027년 1월 1일 이후 임대사업에서 발생하는 소득부터 임대주택 수와 관계없이 장기일반·공공지원민간임대주택은 50%, 그 밖의 임대주택은 20%를 감면합니다. 1호만 임대하는 경우 75%→50%, 30%→20%로 줄어듭니다. 2026년 이전 발생 소득은 종전 규정(부칙 제56조). 감면 기한 2028년 12월 31일 이전 끝나는 과세연도, 의무임대기간 4년·10년은 그대로. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제96조①(2027.1.1. 시행), 법률 제22152호 부칙 제56조'
TAGS = ['임대사업자', '소형주택임대', '세액감면', '장기일반민간임대주택', '2027세법개정', '부산세무사']
ALTS = ['소형주택 임대 감면 2027 (표지)', '소형주택 임대 감면 2027 (상담 질문)', '소형주택 임대 감면 2027 (감면율 비교)', '소형주택 임대 감면 2027 (O·X 퀴즈)', '소형주택 임대 감면 2027 (계산 예시)', '소형주택 임대 감면 2027 (챙길 것)', '소형주택 임대 감면 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
임대사업자로 등록한 소형 주택을 세놓으면 소득세를 깎아 주는 <b>소형주택 임대사업자 세액감면</b>(요건과 계산은 <a href="/column/270-small-rental-house-tax-reduction.html">칼럼 270</a>)이 <b>2027년 1월 1일 이후 발생하는 임대소득</b>부터 달라집니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>"1호 임대"와 "2호 이상 임대"의 구분이 없어지고</b>, 감면율이 2호 이상 수준으로 하나가 되었습니다. 그래서 <b>등록 임대주택이 1채뿐인 분</b>의 감면이 줄어듭니다. 2026년 소득분(2027년 5월 신고)은 지금 규정 그대로입니다(부칙 제56조).</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>장기일반·공공지원민간임대주택</b>: 1호 75%, 2호 이상 50% → 2027년 소득분부터 <b>호수와 관계없이 50%</b>.</li><li><b>그 밖의 임대주택</b>(기존 단기민간임대 등): 1호 30%, 2호 이상 20% → <b>호수와 관계없이 20%</b>.</li><li>감면 기한(<b>2028년 12월 31일 이전에 끝나는 과세연도</b>까지), 의무임대기간(4년·장기일반 등 10년)과 추징 규정은 그대로입니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제96조①②, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제56조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"빌라 한 채를 장기일반임대로 등록해서 75% 감면받고 있는데, 내년에도 그대로인가요?"</div>

<h2>1. 감면율이 이렇게 바뀝니다</h2>
<div class="tbl"><table>
<tr><th>임대주택 유형</th><th>2026년 소득분까지</th><th>2027년 소득분부터</th></tr>
<tr><td>장기일반·공공지원민간임대주택 1호</td><td>75%</td><td><b>50%</b></td></tr>
<tr><td>장기일반·공공지원민간임대주택 2호 이상</td><td>50%</td><td>50% (같음)</td></tr>
<tr><td>그 밖의 임대주택 1호</td><td>30%</td><td><b>20%</b></td></tr>
<tr><td>그 밖의 임대주택 2호 이상</td><td>20%</td><td>20% (같음)</td></tr>
</table></div>
<p class="small">※ 개정 조문은 종전 제1항 제1호(1호 임대)·제2호(2호 이상 임대)를 삭제하고, 본문에서 "소득세 또는 법인세의 100분의 20(장기일반민간임대주택등의 경우에는 100분의 50)"으로 정했습니다. 감면 대상 주택의 요건(국민주택규모 이하, 임대개시일 기준시가 6억 원 이하, 임대료 증가율 5% 이내 등)은 시행령에 있으며, 이 글 작성일 현재 이 부분 시행령 개정은 공포되지 않았습니다.</p>

<h2>2. 그대로인 것</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>근거</th></tr>
<tr><td>감면 기한</td><td>2028년 12월 31일 이전에 끝나는 과세연도까지</td><td>조특법 제96조①</td></tr>
<tr><td>의무임대기간</td><td>4년(장기일반·공공지원민간임대주택 10년) 이상 임대하지 않으면 감면세액 납부</td><td>같은 조 ②</td></tr>
<tr><td>이자상당액</td><td>감면세액을 납부할 때 이자상당가산액 함께 납부(부득이한 사유 제외)</td><td>같은 조 ③</td></tr>
<tr><td>감면 신청</td><td>종합소득세(법인세) 신고 때 세액감면 신청</td><td>같은 조 ④</td></tr>
<tr><td>분리과세 시 계산</td><td>등록 임대주택 필요경비 60%·추가공제 400만 원, 14% 세액에서 감면세액 차감</td><td>소득세법 제64조의2</td></tr>
</table></div>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>칼럼 270의 사례와 같이 기준시가 2억 원 빌라(전용 59㎡) <b>한 채</b>를 장기일반민간임대주택으로 등록해 <b>연 1,200만 원</b>에 임대하고, 다른 종합소득금액이 2천만 원 이하로 <b>분리과세</b>를 선택한다고 가정하겠습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년 소득분</th><th>2027년 소득분</th></tr>
<tr><td>임대수입</td><td>12,000,000</td><td>12,000,000</td></tr>
<tr><td>필요경비(60%)</td><td>△7,200,000</td><td>△7,200,000</td></tr>
<tr><td>추가 공제</td><td>△4,000,000</td><td>△4,000,000</td></tr>
<tr><td>× 14%</td><td>112,000</td><td>112,000</td></tr>
<tr><td>세액감면</td><td>△84,000 (75%)</td><td>△56,000 (50%)</td></tr>
<tr><td>소득세</td><td>28,000</td><td><b>56,000</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 같은 주택이 장기일반이 아닌 그 밖의 임대주택이라면 감면이 33,600원(30%)에서 22,400원(20%)으로 줄어 소득세가 78,400원에서 89,600원이 됩니다. 지방소득세는 별도이며, 종합과세를 선택하거나 다른 소득이 많은 경우에는 금액이 달라집니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 감면율이 줄어도 <b>의무임대기간은 그대로</b>입니다. 감면이 줄었다고 중도에 등록을 말소하거나 팔면 이미 감면받은 세액과 이자상당액을 낼 수 있으니 먼저 상담하세요.</li>
<li>☐ 2026년 소득분은 2027년 5월 종합소득세 신고 때 <b>종전 감면율(1호 75%·30%)</b>로 신청하세요.</li>
<li>☐ 임대료 5% 상한, 기준시가 6억 원 등 요건은 계속 지켜야 합니다.</li>
<li>☐ 감면 기한이 2028년 12월 31일 이전에 끝나는 과세연도까지이므로, 2029년 이후 연장 여부는 앞으로의 개정을 지켜보셔야 합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대사업자 등록증·사업자등록증</td><td>임대주택 유형(장기일반·단기 등)</td></tr>
<tr><td>표준임대차계약서·임대조건 신고증명서</td><td>임대료 5% 요건</td></tr>
<tr><td>연간 임대수입 내역</td><td>분리과세·감면 계산</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">등록 임대주택 1채라면</div><div class="t">임대소득 감면<br>2027년부터 줄어요</div><div class="series">세법 개정 series 17편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">임대사업자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">서○○ 님</div><div class="say">빌라 한 채<br>75% 감면,<br><span class="mk">내년에도요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년 소득분부터<br><span class="hl">50%</span>로 줄어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">감면율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">호수 구분이 없어져요</div><div class="h1" style="margin-top:8px">감면율 비교</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">장기일반 1호<br><span style="color:#c0392b">75% → 50%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">그 밖의 임대 1호<br><span style="color:#1b5fa8">30% → 20%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2호 이상<br><span style="color:#1f8a57">50%·20% 그대로</span></div></div>
</div>
{FT(3, True, '조특법 제96조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">감면율이 줄었으니<br>의무임대기간도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">짧아진다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 4년·10년<br><b style="font-weight:900">그대로</b>예요.</div>
{FT(4, True, '조특법 제96조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">빌라 1채 연 1,200만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">분리과세 소득세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년분</small><b style="color:#2fa36b;font-size:58px">2.8만</b></div><div class="op">→</div><div class="bx"><small>2027년분</small><b style="color:#ff5c8a;font-size:58px">5.6만</b></div></div>
<div class="total" style="top:610px"><small>감면 전 세액</small><b>112,000원</b><span>감면 75% → 50%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">장기일반 등록<br><b style="color:#e0463c">1채 기준 예시</b></div>
{FT(5, True, '조특법 제96조①, 소득세법 제64조의2')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이것만 챙기세요</div><div class="h1" style="margin-top:8px">임대사업자 체크</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2026년분<br><span style="color:#1f8a57">종전 감면율로 신청</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">중도 말소·매도<br><span style="color:#1b5fa8">추징 먼저 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">임대료 증액<br><span style="color:#c0392b">5% 이내 유지</span></div></div>
</div>
{FT(6, True, '조특법 제96조, 부칙 제56조')}</div>""",
CTA('임대주택 감면,', '<span class="hl">2027년분</span>부터 달라져요!', '2026.12.25'),
]
