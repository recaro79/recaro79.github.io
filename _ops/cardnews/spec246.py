import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 246
SLUG = 'tax-invoice-late-issuance-penalty'
CAT = '부가가치세'
DATE = '2026-12-04'
TITLE = '세금계산서, 하루 늦어도 가산세입니다 — 월합계는 다음 달 10일까지, 늦게 발급하면 1%, 확정신고기한까지 안 하면 2%, 전자 전송 지연 0.3%, 12월 거래는 1월 11일(2027년)까지'
DESC = '세금계산서는 공급시기에 발급하되, 월합계 등은 공급일이 속하는 달의 다음 달 10일(공휴일·토요일이면 다음 영업일)까지 발급할 수 있습니다. 발급시기가 지난 뒤 그 과세기간 확정신고기한까지 발급하면 공급가액의 1%, 그때까지도 발급하지 않으면 2%(전자 발급 의무자가 종이로 발급한 경우 등은 1%) 가산세입니다. 전자세금계산서 발급명세를 늦게 전송하면 0.3%, 확정신고기한까지 전송하지 않으면 0.5%입니다. 부가가치세법 제32조·제34조·제60조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '부가가치세법 제34조·제60조제2항'
TAGS = ['세금계산서', '지연발급가산세', '미발급가산세', '월합계세금계산서', '부가가치세', '부산세무사']
ALTS = ['세금계산서 가산세 (표지)', '세금계산서 가산세 (상담 질문)', '세금계산서 가산세 (가산세율)', '세금계산서 가산세 (O·X 퀴즈)', '세금계산서 가산세 (계산)', '세금계산서 가산세 (12월 일정)', '세금계산서 가산세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말에는 거래가 몰려 <b>세금계산서 발급을 깜빡하는</b> 일이 자주 생깁니다. "어차피 1월에 부가세 신고할 때 맞추면 되지 않나요?" 하고 생각하기 쉽지만, 세금계산서는 <b>발급 기한</b>이 따로 있고 늦으면 공급가액 기준으로 가산세가 붙습니다. 오늘은 발급 기한과 가산세를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>세금계산서는 <b>공급시기</b>에 발급합니다. 월합계·기간합계 등은 <b>공급일이 속하는 달의 다음 달 10일</b>(토·공휴일이면 다음 영업일)까지 발급할 수 있습니다.</li><li>기한이 지난 뒤 그 과세기간 <b>확정신고기한까지 발급하면 1%</b>, 그때까지도 <b>발급하지 않으면 2%</b>가 가산세입니다.</li><li>전자세금계산서 <b>발급명세를 늦게 전송하면 0.3%</b>, 확정신고기한까지 전송하지 않으면 <b>0.5%</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제32조·제34조·제60조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"12월에 납품한 5천만 원어치 세금계산서를 아직 못 끊었는데, 1월에 끊으면 문제가 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>부품 납품업을 하는 이○○ 사장님(가칭)은 2026년 12월에 거래처에 <b>공급가액 5천만 원</b>어치를 납품하고, 평소처럼 월합계 세금계산서를 끊으려 했는데 연말 업무에 밀려 아직 발급하지 못하셨습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 발급 기한</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>발급 기한</th><th>근거</th></tr>
<tr><td>원칙</td><td>재화·용역의 <b>공급시기</b></td><td>부가가치세법 제34조제1항</td></tr>
<tr><td>월합계·기간합계·거래일자 작성</td><td>공급일이 속하는 달의 <b>다음 달 10일</b>(토요일·공휴일이면 다음 영업일)</td><td>같은 조 제3항</td></tr>
<tr><td>2026년 12월 공급분(월합계)</td><td><b>2027년 1월 11일(월)</b>까지 — 1월 10일이 일요일</td><td>같은 항</td></tr>
</table></div>

<h2>2. 가산세</h2>
<div class="tbl"><table>
<tr><th>위반 내용</th><th>가산세(공급가액 기준)</th><th>근거</th></tr>
<tr><td>발급시기가 지난 후 확정신고기한까지 발급(<b>지연발급</b>)</td><td><b>1%</b></td><td>제60조제2항제1호</td></tr>
<tr><td>확정신고기한까지 발급하지 않음(<b>미발급</b>)</td><td><b>2%</b>(전자 의무자의 종이 발급, 다른 사업장 명의 발급은 1%)</td><td>같은 항 제2호</td></tr>
<tr><td>전자세금계산서 발급명세 <b>지연전송</b>(확정신고기한까지 전송)</td><td>0.3%</td><td>같은 항 제3호</td></tr>
<tr><td>발급명세 <b>미전송</b></td><td>0.5%</td><td>같은 항 제4호</td></tr>
<tr><td>필요적 기재사항 누락·오류(착오·과실)</td><td>1%</td><td>같은 항 제5호</td></tr>
<tr><td>실제 거래 없이 발급(가공)</td><td>4%</td><td>같은 조 제3항제1호</td></tr>
</table></div>
<p>세금계산서를 늦게 <b>받은</b> 쪽도 매입세액 공제를 받을 때 일정한 경우 0.5% 가산세가 붙을 수 있으니(같은 조 제7항제1호), 거래처와 함께 기한을 챙기시는 것이 좋습니다.</p>

<h2>3. 이○○ 사장님 사례</h2>
<div class="tbl"><table>
<tr><th>발급 시점</th><th>가산세</th></tr>
<tr><td>2027년 1월 11일까지(월합계 기한 내)</td><td><b>0원</b></td></tr>
<tr><td>1월 12일 ~ 1월 25일(2기 확정신고기한) 사이 발급</td><td>5천만 원 × 1% = <b>50만 원</b></td></tr>
<tr><td>1월 25일까지도 발급하지 않음</td><td>5천만 원 × 2% = <b>100만 원</b></td></tr>
</table></div>
<p>하루 차이로 50만 원이 달라질 수 있습니다. 거래처도 매입세액 공제에 문제가 생길 수 있어 거래 관계에도 좋지 않습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 2026년 2기 확정신고기한(2027년 1월 25일, 월요일)을 기준으로 했습니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 12월 거래처별 납품·용역 내역을 정리하고 <b>1월 11일</b>까지 월합계 세금계산서를 발급했다.</li>
<li>☐ 전자세금계산서는 발급 후 <b>전송</b>까지 완료되었는지 홈택스에서 확인했다.</li>
<li>☐ 거래처에서 받을 세금계산서도 빠진 것이 없는지 확인했다.</li>
<li>☐ 거래처 사업자등록번호·공급가액 등 <b>필요적 기재사항</b>을 다시 확인했다.</li>
</ul>
<p>연말 세금계산서는 한 번에 정리하는 것이 가장 안전합니다. 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>12월 거래명세서·납품 확인서</td><td>공급시기·공급가액</td></tr>
<tr><td>홈택스 전자세금계산서 발급 내역</td><td>발급·전송 여부</td></tr>
<tr><td>거래처 사업자등록증</td><td>필요적 기재사항</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.04 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9fe0ff;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">연말 거래 많은 사장님</div><div class="t">세금계산서<br>하루 늦어도 가산세</div><div class="series">부가세·기타 series 10편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">이○○ 사장님</div><div class="say">12월 거래 계산서,<br><span class="mk">1월에</span> 끊어도<br>되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">월합계면<br><span class="hl">1월 11일</span>까지예요!</div></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">가산세는? →</div>
{FT(2, False)}</div>''',
# 3 숫자 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">공급가액 기준</div><div class="h1" style="margin-top:8px">가산세율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">1%</div><div class="tx">지연발급<br><span style="color:#1b5fa8">확정신고기한까지 발급</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">2%</div><div class="tx">미발급<br><span style="color:#c0392b">기한까지 발급 안 함</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">0.3</div><div class="tx">전자 지연전송<br><span style="color:#1f8a57">미전송은 0.5%</span></div></div>
</div>
{FT(3, True, '부가가치세법 제60조②')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">부가세 신고 전에만<br>발급하면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">가산세가 없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 발급 기한이 지나면<br>신고 전이라도 <b style="font-weight:900">1% 지연발급</b>이에요.</div>
{FT(4, True, '부가가치세법 제60조②1호')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">12월 공급가액 5천만 원 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">가산세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>1/12~1/25 발급</small><b style="color:#ff5c8a">50만</b></div><div class="op">vs</div><div class="bx"><small>미발급</small><b style="color:#ff5c8a">100만</b></div></div>
<div class="total" style="top:610px"><small>1월 11일까지 발급하면</small><b>가산세 0원</b><span>월합계 세금계산서 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 확정신고기한 2027.1.25.<br>· 받는 쪽도 가산세 가능</div>
{FT(5, True, '부가가치세법 제34조·제60조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">2026년 12월 거래분</div><div class="h1" style="margin-top:8px">꼭 지킬 날짜</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">2027년 1월 11일<br><span style="color:#1f8a57">월합계 발급 기한</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">발급 다음 날까지<br><span style="color:#1b5fa8">전자 발급명세 전송</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">2027년 1월 25일<br><span style="color:#c0392b">2기 확정신고</span></div></div>
</div>
{FT(6, True, '부가가치세법 제32조·제34조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '연말 마감 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">발급 기한</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
