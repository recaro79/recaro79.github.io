import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 270
SLUG = 'small-rental-house-tax-reduction'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '소형 주택을 임대사업자로 등록해 세놓고 계신다면 — 소득세 감면 1호 75%·2호 이상 50%(장기일반민간임대), 국민주택규모·기준시가 6억 원·임대료 5% 이내, 2028년까지 연장, 10년 못 채우면 추징'
DESC = '세무서 사업자등록과 민간임대주택법상 임대사업자 등록을 하고 국민주택규모 이하, 임대개시일 기준시가 6억 원 이하, 임대료 증가율 5% 이내 요건을 갖춘 주택을 임대하면 그 임대소득에 대한 소득세를 감면합니다. 장기일반·공공지원민간임대주택은 1호 75%, 2호 이상 50%(그 밖의 임대주택은 30%·20%)이고, 2028년 12월 31일 이전에 끝나는 과세연도까지 적용합니다. 10년(그 밖의 임대주택 4년)을 채우지 못하면 감면세액과 이자상당액을 추징합니다. 조세특례제한법 제96조, 시행령 제96조, 소득세법 제64조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '조세특례제한법 제96조·시행령 제96조, 소득세법 제64조의2'
TAGS = ['소형주택임대감면', '임대사업자', '장기일반민간임대', '주택임대소득', '세액감면', '부산세무사']
ALTS = ['소형주택 임대 세액감면 (표지)', '소형주택 임대 세액감면 (상담 질문)', '소형주택 임대 세액감면 (요건)', '소형주택 임대 세액감면 (O·X 퀴즈)', '소형주택 임대 세액감면 (계산)', '소형주택 임대 세액감면 (추징)', '소형주택 임대 세액감면 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
빌라·오피스텔 같은 소형 주택을 세놓고 계신 분들이 <b>"임대사업자로 등록하면 세금이 얼마나 줄어드나요?"</b>라고 자주 물으십니다. 등록 임대주택은 필요경비·공제가 커질 뿐 아니라, 요건을 갖추면 <b>소득세 자체를 최대 75% 감면</b>받을 수 있습니다. 이 감면은 2025년 말 법 개정으로 <b>2028년까지 연장</b>되었습니다. 오늘은 요건과 계산 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>세무서 사업자등록 + 구청 임대사업자 등록</b>을 하고, 국민주택규모 이하·임대개시일 <b>기준시가 6억 원 이하</b>·<b>임대료 증가율 5% 이내</b> 주택을 임대하면 감면 대상입니다.</li><li>감면율은 장기일반·공공지원민간임대주택 <b>1호 75%, 2호 이상 50%</b>(그 밖의 임대주택은 30%·20%)이며, <b>2028년 12월 31일</b> 이전에 끝나는 과세연도까지 적용합니다.</li><li>장기일반민간임대주택 등은 <b>10년</b>(그 밖은 4년)을 채우지 못하면 감면세액(4년 이상 10년 미만은 60%)과 이자상당액을 추징합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제96조, 시행령 제96조, 소득세법 제64조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"빌라 한 채를 월세 100만 원에 놓고 있는데, 임대사업자 등록을 하면 세금이 얼마나 줄어드나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>서○○ 님(가칭)은 기준시가 2억 원인 빌라(전용 59㎡) 한 채를 <b>연 1,200만 원</b>에 임대하고 있습니다. 다른 종합소득금액은 2천만 원 이하이고, 주택임대소득은 <b>분리과세</b>를 선택합니다. 장기일반민간임대주택으로 등록한 경우와 등록하지 않은 경우를 비교해 보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 감면 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>사업자</td><td>세무서 사업자등록 + 민간임대주택법상 임대사업자 등록(또는 공공주택사업자 지정)</td><td>조특령 제96조①</td></tr>
<tr><td>주택 유형</td><td>장기일반·공공지원민간임대주택, 기존 단기민간임대주택(2020.7.11. 이후 등록 신청분 제외), 공공건설·매입임대주택</td><td>같은 조 ②1호</td></tr>
<tr><td>규모</td><td>국민주택규모 이하(다가구는 가구당 전용면적 기준, 주거용 오피스텔 포함). 부수토지가 도시지역 5배·그 밖 10배를 넘으면 제외</td><td>같은 항 2호</td></tr>
<tr><td>가격</td><td>임대개시일 당시 주택+토지 <b>기준시가 6억 원 이하</b></td><td>같은 항 3호</td></tr>
<tr><td>임대료</td><td>임대보증금·임대료 <b>증가율 5% 이하</b>, 증액 후 1년 안 재증액 금지</td><td>같은 항 4호</td></tr>
</table></div>
<p>임대주택 수는 <b>과세연도 종료일 현재</b> 기준으로 세며(같은 조 ④), 과세연도 매월 말 기준으로 1호 이상 임대한 달이 12분의 9 이상이어야 그 해 임대한 것으로 봅니다(같은 조 ③1호). 2020년 7월 11일 이후 등록 신청한 <b>아파트 매입임대</b>는 대상에서 빠집니다.</p>

<div class="tbl"><table>
<tr><th>감면율</th><th>1호 임대</th><th>2호 이상 임대</th></tr>
<tr><td>장기일반·공공지원민간임대주택</td><td><b>75%</b></td><td><b>50%</b></td></tr>
<tr><td>그 밖의 임대주택</td><td>30%</td><td>20%</td></tr>
</table></div>

<h2>2. 서○○ 님 사례 계산(분리과세)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>등록 안 함</th><th>장기일반 등록 + 감면</th></tr>
<tr><td>임대수입</td><td>12,000,000</td><td>12,000,000</td></tr>
<tr><td>필요경비</td><td>△6,000,000(50%)</td><td>△7,200,000(60%)</td></tr>
<tr><td>추가 공제</td><td>△2,000,000</td><td>△4,000,000</td></tr>
<tr><td>× 14%</td><td>560,000</td><td>112,000</td></tr>
<tr><td>세액감면</td><td>-</td><td>△84,000(75%)</td></tr>
<tr><td><b>소득세</b></td><td><b>560,000</b></td><td><b>28,000</b></td></tr>
</table></div>
<p>분리과세 주택임대소득 계산과 감면 차감 방식은 소득세법 제64조의2에 따른 것입니다(<a href="/column/23-housing-rental-income-tax.html">칼럼 23</a>). 감면을 받으려면 종합소득세 신고 때 <b>세액감면신청서</b>와 임대사업자 등록증, 임대조건 신고증명서, 표준임대차계약서 사본을 함께 내야 합니다(조특령 제96조⑧). 지방소득세는 별도입니다.</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 세무서 사업자등록과 구청 임대사업자 등록을 <b>둘 다</b> 했다(<a href="/column/239-housing-rental-business-registration-penalty.html">칼럼 239</a>).</li>
<li>☐ 임대료를 올릴 때 <b>5% 상한</b>과 1년 재증액 금지를 지켰다.</li>
<li>☐ 장기일반민간임대주택이면 <b>10년</b>(기존 단기는 4년) 의무기간을 관리하고 있다. 공실 3개월 이내는 임대기간으로 봅니다.</li>
<li>☐ 임대 중인 주택이 있는 상태에서 내 집을 팔 때 비과세 특례도 함께 검토했다(<a href="/column/110-rental-owner-residence-exemption.html">칼럼 110</a>).</li>
</ul>
<p>등록 임대는 의무가 많은 대신 혜택도 큽니다. 내 주택이 요건에 맞는지 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대사업자 등록증·사업자등록증</td><td>등록 요건·임대주택 유형</td></tr>
<tr><td>표준임대차계약서·임대조건 신고증명서</td><td>임대료 5% 요건</td></tr>
<tr><td>주택 기준시가·건축물대장</td><td>6억 원·국민주택규모</td></tr>
<tr><td>연간 임대수입 내역</td><td>분리과세·감면 계산</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-piggy.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">소형주택 등록 임대</div><div class="t">임대소득세<br>최대 75% 감면</div><div class="series">종합소득세 절세 series 25편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">서○○ 님</div><div class="say">빌라 월세 100만 원,<br><span class="mk">등록</span>하면<br>얼마나 줄어요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">56만 원이<br><span class="hl">2만 8천 원</span>으로요</div></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 요건
f'''<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">모두 갖춰야 해요</div><div class="h1" style="margin-top:8px">감면 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">세무서 + 구청<br><span style="color:#c0392b">두 곳 모두 등록</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">국민주택규모 이하<br><span style="color:#1b5fa8">기준시가 6억 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">임대료 인상<br><span style="color:#1f8a57">5% 이내</span></div></div>
</div>
{FT(3, True, '조특법 시행령 제96조①②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">소형주택 임대 감면은<br>2025년으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">끝났다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 법 개정으로<br><b style="font-weight:900">2028년 12월 31일까지</b> 연장됐어요.</div>
{FT(4, True, '조특법 제96조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">빌라 1채 · 연 임대료 1,200만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">분리과세 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>미등록</small><b style="color:#ff5c8a">56만</b></div><div class="op">→</div><div class="bx"><small>등록·감면</small><b style="color:#2fa36b">2.8만</b></div></div>
<div class="total" style="top:610px"><small>경비 60% · 공제 400만 · 감면 75%</small><b>약 53만 원 절세</b><span>장기일반민간임대 1호 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 다른 종합소득 2천만 이하<br>· 지방소득세 별도</div>
{FT(5, True, '소득세법 제64조의2, 조특법 제96조①1호')}</div>''',
# 6 추징
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">의무기간을 못 채우면</div><div class="h1" style="margin-top:8px">감면 추징</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">장기일반 10년 미만<br><span style="color:#c0392b">감면세액 추징</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">4년 이상 10년 미만<br><span style="color:#1b5fa8">감면세액의 60%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">자동말소 등<br><span style="color:#1f8a57">추징 제외</span></div></div>
</div>
{FT(6, True, '조특법 제96조②, 시행령 제96조⑤⑥')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '임대 주택이 있다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">감면</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
