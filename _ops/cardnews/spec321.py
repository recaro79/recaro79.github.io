import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 321
SLUG = 'cash-receipt-mandatory-industries-2027'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '2027년 1월 1일부터 현금영수증 의무발행업종이 늘어납니다 — 보육시설 운영업(인가 어린이집 제외)·그 외 기타 숙박업 추가, 10만 원 이상 현금은 손님이 원하지 않아도 발급, 안 하면 미발급액의 20% 가산세'
DESC = '2026년 2월 27일 공포된 소득세법 시행령 개정으로 2027년 1월 1일부터 현금영수증 의무발행업종에 보육시설 운영업(「영유아보육법」 제13조에 따라 인가받은 경우 제외)과 그 외 기타 숙박업이 추가됩니다(시행령 별표 3의3, 부칙 제1조1호). 의무발행업종 사업자는 현금영수증가맹점에 가입해야 하고, 건당 10만 원 이상 현금 거래는 상대방이 요청하지 않아도 5일 안에 발급해야 하며(소득세법 제162조의3①④, 시행령 제210조의3⑬), 발급하지 않으면 미발급액의 20%(10일 안 자진 발급·신고 시 10%) 가산세가 붙습니다(제81조의9②3호). 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제81조의9②·제162조의3, 시행령 제210조의3·별표 3의3(2027.1.1. 시행)'
TAGS = ['현금영수증', '의무발행업종', '2027세법', '숙박업', '보육시설', '부산세무사']
ALTS = ['현금영수증 의무발행업종 추가 (표지)', '현금영수증 의무발행업종 추가 (상담 질문)', '현금영수증 의무발행업종 추가 (새 업종)', '현금영수증 의무발행업종 추가 (O·X 퀴즈)', '현금영수증 의무발행업종 추가 (가산세 계산)', '현금영수증 의무발행업종 추가 (지켜야 할 것)', '현금영수증 의무발행업종 추가 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
새해가 되면 달라지는 세법 중에 사장님들께 바로 영향을 주는 것이 있습니다. <b>2027년 1월 1일부터 현금영수증 의무발행업종이 늘어납니다.</b> 이 업종이 되면 <b>10만 원 이상 현금</b>을 받았을 때 손님이 원하지 않아도 현금영수증을 발급해야 하고, 놓치면 <b>20% 가산세</b>가 붙습니다. 이번에 새로 들어가는 업종과 준비할 일을 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>2027년 1월 1일부터 <b>보육시설 운영업</b>(「영유아보육법」에 따라 <b>인가받은 어린이집은 제외</b>)과 <b>그 외 기타 숙박업</b>이 현금영수증 의무발행업종에 추가됩니다.</li><li>의무발행업종은 <b>현금영수증가맹점에 가입</b>하고, 건당 <b>10만 원 이상</b> 현금 거래는 상대방이 요청하지 않아도 <b>5일 안에</b> 발급해야 합니다(신분 정보가 없으면 무기명 발급).</li><li>발급하지 않으면 <b>미발급액의 20%</b>, 착오로 놓쳤더라도 <b>10일 안에</b> 자진 발급·신고하면 <b>10%</b> 가산세입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제81조의9②·제162조의3, 같은 법 시행령 제210조의3·별표 3의3, 대통령령 제36129호 부칙 제1조1호 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작은 숙박업을 하는데 손님 대부분이 계좌이체나 현금으로 냅니다. 내년부터 현금영수증을 꼭 끊어 줘야 한다는데 맞나요?"</div>

<h2>1. 2027년 1월 1일부터 추가되는 업종</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>새로 추가되는 업종</th><th>비고</th></tr>
<tr><td>보건업 및 사회복지 서비스업</td><td><b>보육시설 운영업</b></td><td>「영유아보육법」 제13조에 따라 <b>인가받은 경우는 제외</b></td></tr>
<tr><td>숙박 및 음식점업</td><td><b>그 외 기타 숙박업</b></td><td>업종 구분은 한국표준산업분류 기준</td></tr>
</table></div>
<p class="small">※ 근거: 소득세법 시행령 별표 3의3(2026. 2. 27. 개정), 시행일은 대통령령 제36129호 부칙 제1조1호에 따라 2027년 1월 1일입니다. 우리 가게가 해당하는지는 <b>사업자등록증의 업종(업종코드)</b>으로 확인하시는 것이 정확합니다. 기존 의무발행업종 전체와 기본 내용은 <a href="/column/135-mandatory-cash-receipt-penalty.html">칼럼 135</a>를 참고하세요.</p>

<h2>2. 의무발행업종이 되면 지켜야 할 것</h2>
<div class="tbl"><table>
<tr><th>의무</th><th>내용</th><th>근거</th></tr>
<tr><td>가맹점 가입</td><td>요건에 해당하는 날부터 <b>60일 이내</b> 현금영수증가맹점 가입(카드단말기 등에 발급장치 설치)</td><td>법 제162조의3①</td></tr>
<tr><td>10만 원 이상 현금</td><td>건당 거래금액(부가세 포함) <b>10만 원 이상</b>을 현금(계좌이체 포함)으로 받으면 상대방이 요청하지 않아도 발급. 사업자에게 세금계산서·계산서를 발급한 경우는 제외</td><td>법 제162조의3④</td></tr>
<tr><td>발급 시기</td><td>대금을 받은 날부터 <b>5일 이내</b>, 상대방 정보를 모르면 <b>무기명</b>(국세청 지정번호)으로 발급 가능</td><td>시행령 제210조의3⑬</td></tr>
<tr><td>미가입 가산세</td><td>가입하지 않거나 늦게 가입하면 미가입 기간 수입금액의 <b>1%</b>(일수 비율)</td><td>법 제81조의9②1호</td></tr>
<tr><td>미발급 가산세</td><td>미발급액의 <b>20%</b>, 착오·누락으로 받은 날부터 <b>10일 안</b>에 자진 신고·발급하면 <b>10%</b></td><td>법 제81조의9②3호</td></tr>
</table></div>

<h2>3. 가산세 계산 예시</h2>
<p>2027년에 숙박 손님에게 30만 원을 계좌이체로 받고 현금영수증을 발급하지 않았다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>가산세(원)</th></tr>
<tr><td>미발급</td><td>30만 원 × 20%</td><td><b>60,000</b></td></tr>
<tr><td>10일 안 자진 발급</td><td>30만 원 × 10%</td><td>30,000</td></tr>
<tr><td>바로 발급(5일 이내)</td><td>—</td><td><b>0</b></td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 가산세는 종합소득 산출세액이 없어도 부과됩니다(제81조의9③).</p>

<h2>4. 연말에 미리 준비하세요</h2>
<ul class="check">
<li>☐ 사업자등록증의 <b>업종</b>이 새로 추가되는 업종에 해당하는지 확인했다.</li>
<li>☐ <b>현금영수증가맹점</b>(카드단말기 발급 기능·홈택스 발급)에 가입했는지 확인했다.</li>
<li>☐ 계좌이체로 받는 예약금·숙박비도 <b>10만 원 이상이면 발급</b>하도록 직원과 공유했다.</li>
<li>☐ 놓친 건은 <b>10일 안에</b> 자진 발급하는 절차를 정해 두었다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증</td><td>업종·업종코드</td></tr>
<tr><td>카드단말기·POS 계약 내용</td><td>현금영수증 발급 기능</td></tr>
<tr><td>최근 입금 통장 내역</td><td>현금·계좌이체 매출 규모</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2027년 1월 1일부터</div><div class="t">현금영수증<br>의무업종 추가</div><div class="series">종합소득세 절세 series 38편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 사장님</div><div class="say">숙박비를 이체로 받는데<br>내년부터 <span class="mk">현금영수증</span><br>꼭 해야 하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">해당 업종이면<br><span class="hl">10만 원 이상 의무</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">새 업종 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1. 추가</div><div class="h1" style="margin-top:8px">새 의무발행업종</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">보육시설 운영업<br><span style="color:#1f8a57">인가 어린이집은 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">그 외 기타 숙박업<br><span style="color:#1b5fa8">업종코드로 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기존 업종은<br><span style="color:#c0392b">그대로 의무</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 별표 3의3')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">손님이 필요 없다고<br>하면 현금영수증을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 끊어도 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 10만 원 이상이면 <b style="font-weight:900">5일 안</b><br>무기명으로라도 발급해야 해요.</div>
{FT(4, True, '소득세법 제162조의3④, 시행령 제210조의3⑬')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">30만 원 이체를 받고 미발급 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">가산세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>미발급 20%</small><b style="color:#ff5c8a;font-size:60px">6만 원</b></div><div class="op">→</div><div class="bx"><small>10일 안 발급</small><b style="color:#2fa36b;font-size:60px">3만 원</b></div></div>
<div class="total" style="top:610px"><small>바로 발급하면</small><b>가산세 0원</b><span>산출세액이 없어도 가산세는 부과</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">계좌이체도</b><br>현금 거래예요</div>
{FT(5, True, '소득세법 제81조의9②3호·③')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">해당 업종이면</div><div class="h1" style="margin-top:8px">지켜야 할 것</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">현금영수증가맹점<br><span style="color:#1f8a57">60일 안 가입</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">10만 원 이상 현금<br><span style="color:#1b5fa8">5일 안 발급</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">놓쳤다면<br><span style="color:#c0392b">10일 안 자진 발급</span></div></div>
</div>
{FT(6, True, '소득세법 제81조의9②·제162조의3①④')}</div>''',
CTA('새해가 오기 전에', '<span class="hl">업종</span> 확인!'),
]
