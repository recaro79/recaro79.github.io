import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 252
SLUG = 'youth-future-savings-tax-free'
CAT = '종합소득세'
DATE = '2026-12-04'
TITLE = '청년도약계좌 다음은 청년미래적금 — 19~34세(병역기간 최대 6년 제외), 총급여 7,500만 원 이하 등, 연 600만 원·3년 적금 이자 비과세, 2028년 말까지 가입, 3년 안 해지하면 추징'
DESC = '가입일 현재 19세 이상 34세 이하(병역 이행 기간은 6년 한도로 빼고 계산)인 청년으로서 직전 연도 총급여 7,500만 원 이하 또는 종합소득금액 6,300만 원 이하 등 요건을 갖춘 거주자가 2028년 12월 31일까지 청년미래적금(1인 1계좌, 연 600만 원 한도, 계약기간 3년)에 가입하면 이자소득에 소득세를 매기지 않습니다. 3년 안에 해지하면 비과세 세액을 추징하고(사망·해외이주 등 예외), 청년도약계좌는 2025년 말로 신규 가입이 끝났으며 해지 후 요건을 갖춰 청년미래적금에 가입하면 추징하지 않습니다. 조세특례제한법 제91조의22·제91조의25, 같은 법 시행령 제93조의11 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '조세특례제한법 제91조의22·제91조의25, 같은 법 시행령 제93조의11'
TAGS = ['청년미래적금', '청년도약계좌', '비과세', '청년', '이자소득', '부산세무사']
ALTS = ['청년미래적금 비과세 (표지)', '청년미래적금 비과세 (상담 질문)', '청년미래적금 비과세 (가입 요건)', '청년미래적금 비과세 (O·X 퀴즈)', '청년미래적금 비과세 (세금 계산)', '청년미래적금 비과세 (계좌 요건)', '청년미래적금 비과세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
사회초년생 자녀를 둔 부모님이나 직원 복지를 고민하시는 사장님들께서 <b>"청년도약계좌는 이제 못 드나요?"</b> 하고 물으십니다. 세법상 청년도약계좌 비과세는 <b>2025년 12월 31일 가입분까지</b>였고, 2026년부터는 <b>청년미래적금</b>이 새로 생겼습니다. 오늘은 청년미래적금의 <b>세금 혜택(이자 비과세)</b>과 가입 요건을 세법 기준으로 정리해 드리겠습니다. 정부 지원금 등 금융상품 조건은 판매 금융회사 안내를 꼭 함께 확인해 주세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>가입일 현재 <b>19~34세</b>(병역 이행 기간은 최대 6년까지 빼고 계산) 청년이 요건을 갖춰 <b>2028년 12월 31일까지</b> 가입하면 <b>이자소득 비과세</b>입니다.</li><li>소득 요건은 직전 연도 <b>총급여 7,500만 원 이하</b> 또는 <b>종합소득금액 6,300만 원 이하</b>이고, 요건을 갖춘 소상공인·중소기업 취업 청년도 대상입니다.</li><li><b>1인 1계좌, 연 600만 원 한도, 계약기간 3년</b>이며, 3년 안에 해지하면 비과세 세액을 추징합니다(사망·해외이주 등 예외).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제91조의22·제91조의25, 시행령 제93조의11 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"군대 2년 다녀온 36살인데 청년미래적금에 가입할 수 있나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부산의 중소기업에 다니는 배○○ 님(가칭)은 만 36세이고, 군 복무를 2년 하셨습니다. 작년 총급여는 4,200만 원입니다. 청년미래적금에 연 600만 원씩 3년 동안 넣어 볼 생각입니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 가입 요건(세법)</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>나이</td><td>가입일 현재 <b>19세 이상 34세 이하</b>. 병역을 이행했으면 그 기간(<b>6년 한도</b>)을 빼고 계산</td><td>시행령 제93조의11제1항</td></tr>
<tr><td>소득(①)</td><td>직전 연도 <b>총급여 7,500만 원 이하</b>(근로소득만 있는 경우 등, 비과세소득만 있는 경우 제외)</td><td>조특법 제91조의25제1항제1호</td></tr>
<tr><td>소득(②)</td><td>직전 연도 종합소득금액 <b>6,300만 원 이하</b></td><td>같은 항 제2호</td></tr>
<tr><td>그 밖(③·④)</td><td>대통령령 요건을 갖춘 <b>소상공인</b>, 중소기업 취업 근로자</td><td>같은 항 제3호·제4호</td></tr>
<tr><td>가입 기한</td><td><b>2028년 12월 31일</b>까지</td><td>같은 항</td></tr>
</table></div>
<p>배○○ 님은 36세지만 병역 2년을 빼면 <b>34세</b>로 나이 요건을 충족하고, 총급여도 7,500만 원 이하이므로 세법상 비과세 요건을 갖출 수 있습니다.</p>

<h2>2. 계좌 요건과 추징</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>계좌</td><td>1명당 <b>1개</b>, 납입 <b>연 600만 원</b> 이하, 계약기간 <b>3년</b></td><td>제91조의25제2항</td></tr>
<tr><td>비과세 대상</td><td>계좌에서 생긴 <b>이자소득</b></td><td>같은 조 제1항</td></tr>
<tr><td>추징</td><td>최초 계약일부터 3년이 되는 날 이전 해지 시 비과세 세액 추징(사망·해외이주 등 부득이한 사유 제외)</td><td>같은 조 제3항</td></tr>
<tr><td>청년도약계좌</td><td>신규 가입은 2025년 12월 31일까지. 해지 후 요건을 갖춰 청년미래적금에 가입하면 추징하지 않음</td><td>제91조의22제1항·제3항제2호</td></tr>
</table></div>

<h2>3. 세금은 얼마나 줄까요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>일반 적금(원)</th><th>청년미래적금(원)</th></tr>
<tr><td>3년간 이자(가정)</td><td>700,000</td><td>700,000</td></tr>
<tr><td>이자소득세(14%)</td><td>98,000</td><td><b>0</b></td></tr>
<tr><td>지방소득세(1.4%)</td><td>9,800</td><td><b>0</b></td></tr>
<tr><td>세금 합계</td><td>107,800</td><td><b>0</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다. 이자 70만 원은 이해를 돕기 위한 가정이며, 실제 금리·정부 기여금 등 상품 조건은 판매 금융회사 안내를 확인하셔야 합니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ <b>병역 기간</b>을 빼고 계산한 나이가 34세 이하인지 확인했다(병적증명서).</li>
<li>☐ 직전 연도 <b>총급여·종합소득금액</b>으로 소득 요건을 확인했다.</li>
<li>☐ 3년 동안 유지할 수 있는 금액으로 납입 계획을 세웠다.</li>
<li>☐ 기존 청년도약계좌가 있다면 <b>전환 요건</b>을 금융회사에 확인했다.</li>
</ul>
<p>사회초년생 자녀의 첫 자산 관리, 세금 혜택부터 챙겨 주세요. 사장님이라면 직원 복지 안내에도 활용하실 수 있습니다. 궁금하신 점은 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>근로소득 원천징수영수증(직전 연도)</td><td>총급여</td></tr>
<tr><td>병적증명서</td><td>나이 계산</td></tr>
<tr><td>기존 청년도약계좌 내역</td><td>전환 여부</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">청년도약계좌 다음은</div><div class="t">청년미래적금<br>이자 비과세</div><div class="series">종합소득세 절세 series 19편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">청년의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">배○○ 님</div><div class="say">군대 2년 다녀온<br>36살, <span class="mk">가입</span><br>될까요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">병역 빼면 34세,<br><span class="hl">가능</span>해요!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">요건 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">세법상 가입 요건</div><div class="h1" style="margin-top:8px">누가 받나요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">19~34세<br><span style="color:#1b5fa8">병역 최대 6년 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">총급여 7,500만 이하<br><span style="color:#1f8a57">종합소득 6,300만 이하</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">가입 기한<br><span style="color:#c0392b">2028년 12월 31일</span></div></div>
</div>
{FT(3, True, '조특법 제91조의25①, 시행령 제93조의11')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">청년도약계좌는<br>2026년에도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">새로 가입된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 비과세 가입은<br><b style="font-weight:900">2025년 12월 31일까지</b>였어요.</div>
{FT(4, True, '조특법 제91조의22①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3년 이자 70만 원 (가정)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 적금</small><b style="color:#ff5c8a">10.8만</b></div><div class="op">→</div><div class="bx"><small>청년미래적금</small><b style="color:#2fa36b">0원</b></div></div>
<div class="total" style="top:610px"><small>이자소득세 15.4%</small><b>전액 비과세</b><span>3년 안 해지하면 추징</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 금리·지원금은 금융회사 확인<br>· 사망·해외이주 등은 예외</div>
{FT(5, True, '조특법 제91조의25①③')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">계좌 규칙</div><div class="h1" style="margin-top:8px">꼭 지킬 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1인 1계좌<br><span style="color:#1f8a57">중복 가입 불가</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">연 600만 원<br><span style="color:#1b5fa8">납입 한도</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">3년 유지<br><span style="color:#c0392b">중도해지 시 추징</span></div></div>
</div>
{FT(6, True, '조특법 제91조의25②③')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '자녀 첫 통장 만들기 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">비과세</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
