import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 241
SLUG = 'overseas-financial-account-reporting'
CAT = '국제조세·기타'
DATE = '2026-12-04'
TITLE = '해외 계좌 잔액이 한 번이라도 5억 원을 넘었다면 — 해외금융계좌 신고는 다음 해 6월 1일~30일, 매월 말일 잔액 합계로 판단, 해외 거래소 가상자산 포함, 미신고 과태료 20% 이하'
DESC = '거주자와 내국법인은 해당 연도 매월 말일 중 어느 하루라도 해외금융계좌 잔액 합계가 5억 원을 넘으면 다음 해 6월 1일부터 30일까지 해외금융계좌정보를 신고해야 합니다. 현금·상장주식·채권·펀드·보험·해외 가상자산사업자에 맡긴 가상자산이 포함되고, 공동명의 계좌는 각자 전액을 보유한 것으로 봅니다. 신고하지 않거나 적게 신고하면 그 금액의 20% 이하 과태료가 부과됩니다. 국제조세조정에 관한 법률 제52조·제53조·제90조, 같은 법 시행령 제92조·제93조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '국제조세조정에 관한 법률 제53조·제90조, 같은 법 시행령 제92조·제93조'
TAGS = ['해외금융계좌', '해외계좌신고', '5억원', '해외주식', '가상자산', '부산세무사']
ALTS = ['해외금융계좌 신고 (표지)', '해외금융계좌 신고 (상담 질문)', '해외금융계좌 신고 (포함 자산)', '해외금융계좌 신고 (O·X 퀴즈)', '해외금융계좌 신고 (판단 예시)', '해외금융계좌 신고 (확인할 점)', '해외금융계좌 신고 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
해외에서 일하셨거나 자녀 유학, 해외 투자로 <b>외국 은행·증권사 계좌</b>를 가지고 계신 분들이 늘었습니다. 이런 분들이 꼭 아셔야 할 제도가 <b>해외금융계좌 신고</b>입니다. 세금을 더 내는 제도는 아니지만, <b>신고하지 않으면 과태료가 큽니다.</b> 올해 말 잔액을 정리하시기 전에 기준을 쉽게 알려 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>올해 <b>매월 말일 중 어느 하루</b>라도 해외금융계좌 잔액 합계가 <b>5억 원을 넘으면</b> 다음 해 <b>6월 1일~30일</b>에 신고합니다.</li><li>예금뿐 아니라 <b>해외 증권계좌의 주식·채권·펀드, 보험</b>, 해외 가상자산사업자에 맡긴 <b>가상자산</b>도 포함됩니다. 공동명의 계좌는 각 명의자가 <b>전액</b>을 가진 것으로 봅니다.</li><li>신고하지 않거나 적게 신고하면 미신고·과소신고 금액의 <b>20% 이하</b> 과태료가 부과됩니다.</li></ol>
<div class="small" style="margin-top:8px">(국제조세조정에 관한 법률 제52조·제53조·제90조, 시행령 제92조·제93조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"미국에서 일할 때 만든 은행 계좌와 증권 계좌가 아직 있는데, 저도 신고해야 하나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>서○○ 님(가칭)은 몇 년 전 미국 근무를 마치고 귀국해 부산에 사십니다. 미국 은행 예금 <b>30만 달러</b>와 미국 증권사 계좌의 주식 <b>10만 달러어치</b>를 그대로 가지고 계십니다. 2026년 중 어느 달 말일에 두 계좌 합계가 환율 1,400원 기준으로 <b>5억 6천만 원</b>이 되었습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 누가, 언제 신고하나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>신고 의무자</td><td><b>거주자·내국법인</b>(신고대상 연도 종료일 기준 판정)</td><td>법 제53조제1항, 시행령 제92조제2항</td></tr>
<tr><td>기준 금액</td><td>매월 말일 중 어느 하루의 잔액 합계가 <b>5억 원 초과</b></td><td>법 제53조제1항, 시행령 제92조제3항</td></tr>
<tr><td>신고 기한</td><td><b>다음 해 6월 1일 ~ 30일</b></td><td>법 제53조제1항</td></tr>
<tr><td>환산</td><td>그날의 기준환율 또는 재정환율로 원화 환산</td><td>시행령 제93조제1항</td></tr>
<tr><td>공동명의·차명</td><td>공동명의자 각자, 명의자와 실질 소유자 모두 <b>잔액 전부</b>를 보유한 것으로 봄</td><td>법 제53조제2항, 시행령 제92조제6항</td></tr>
</table></div>

<h2>2. 잔액에 포함되는 자산</h2>
<div class="tbl"><table>
<tr><th>자산</th><th>매월 말일 평가</th></tr>
<tr><td>현금(예금)</td><td>말일 종료시각 잔액</td></tr>
<tr><td>상장주식·예탁증서, 상장채권</td><td>수량 × 말일 최종 가격</td></tr>
<tr><td>집합투자증권(펀드)</td><td>수량 × 말일 기준가격</td></tr>
<tr><td>보험상품</td><td>말일 현재 납입금액(순수 보장성 보험 등은 제외)</td></tr>
<tr><td>해외 가상자산사업자에 보관된 가상자산</td><td>수량 × 말일 최종 가격</td></tr>
</table></div>
<p>거래가 없는 계좌나 연도 중 해지한 계좌도 포함합니다(시행령 제93조제2항). 해외금융계좌는 <b>국외에 있는</b> 금융회사·가상자산사업자 계좌를 말하므로(법 제52조), 국내 증권사 계좌로 산 해외주식은 원칙적으로 여기에 해당하지 않습니다.</p>

<h2>3. 서○○ 님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>미국 은행 예금(30만 달러 × 1,400원)</td><td>420,000,000</td></tr>
<tr><td>미국 증권계좌 주식(10만 달러 × 1,400원)</td><td>140,000,000</td></tr>
<tr><td>해당 월말 잔액 합계</td><td><b>560,000,000</b> (5억 원 초과)</td></tr>
<tr><td>신고 기한</td><td><b>2027년 6월 1일 ~ 6월 30일</b></td></tr>
<tr><td>신고하지 않으면 과태료</td><td>미신고 금액의 20% 이하(최대 1억 1,200만 원)</td></tr>
</table></div>
<p>한 해 중 단 한 번이라도 월말 잔액이 5억 원을 넘었다면, 연말에 잔액이 줄었더라도 신고 대상입니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 환율은 이해를 돕기 위한 가정이며, 실제로는 매월 말일의 기준환율 또는 재정환율을 적용합니다. 과태료 최고액은 법률상 상한(20%)으로 계산했습니다. 해외 계좌에서 생긴 이자·배당·양도소득은 별도로 종합소득세·양도소득세 신고 대상입니다(<a href="/column/182-overseas-stock-capital-gains-tax.html">칼럼 182</a>).</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 가족 구성원별로 가진 <b>해외 계좌 목록</b>(은행·증권·보험·가상자산)을 만들었다.</li>
<li>☐ 2026년 <b>12번의 월말</b> 잔액을 계좌별 명세서로 확인했다.</li>
<li>☐ <b>공동명의 계좌</b>는 각자 전액으로 계산했다.</li>
<li>☐ 5억 원을 넘은 달이 있으면 <b>2027년 6월</b> 신고 일정을 잡았다.</li>
<li>☐ 해외 계좌의 이자·배당·매매차익을 <b>5월 신고</b>에 반영했다.</li>
</ul>
<p>해외 계좌는 은행마다 명세서 형식이 달라 정리에 시간이 걸립니다. 미리 준비하시도록 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>해외 은행·증권 월별 명세서(Statement)</td><td>매월 말일 잔액</td></tr>
<tr><td>해외 가상자산 거래소 잔고 내역</td><td>가상자산 평가액</td></tr>
<tr><td>계좌 명의 자료(공동명의 여부)</td><td>보유자 판단</td></tr>
<tr><td>해외 소득(이자·배당·매매) 내역</td><td>종합소득·양도소득 신고</td></tr>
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
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">해외 계좌 잔액 5억 원 넘으면</div><div class="t">내년 6월<br>해외계좌 신고!</div><div class="series">부가세·기타 series 5편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">귀국자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">서○○ 님</div><div class="say">미국 계좌가 남아<br>있는데 <span class="mk">신고</span>해야<br>하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">월말 합계 <span class="hl">5억 초과</span>면<br>6월에 신고예요!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">무엇이 포함? →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">잔액에 들어가는 것</div><div class="h1" style="margin-top:8px">포함 자산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">해외 은행 예금<br><span style="color:#1b5fa8">현금 잔액</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">해외 증권계좌<br><span style="color:#1f8a57">주식·채권·펀드</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">해외 거래소<br><span style="color:#c0392b">가상자산·보험 등</span></div></div>
</div>
{FT(3, True, '국조법 시행령 제93조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">연말 잔액이<br>5억 원 아래면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고 안 해도 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">매월 말일 중 한 번</b>이라도<br>5억 원을 넘었으면 신고해요.</div>
{FT(4, True, '국조법 제53조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">예금 30만 달러 + 주식 10만 달러 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">신고 대상 판단</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>예금</small><b style="color:#16213e">4.2억</b></div><div class="op">+</div><div class="bx"><small>주식</small><b style="color:#16213e">1.4억</b></div></div>
<div class="total" style="top:610px"><small>월말 합계 5.6억 → 신고 대상</small><b>2027년 6월</b><span>미신고 시 과태료 20% 이하</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 환율 1달러 = 1,400원<br>· 거주자 기준</div>
{FT(5, True, '국조법 제53조·제90조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">연말에 미리 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">12번의 월말 잔액<br><span style="color:#1f8a57">계좌별 명세서</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공동명의 계좌<br><span style="color:#1b5fa8">각자 전액 계산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">해지한 계좌도<br><span style="color:#c0392b">올해 보유분 포함</span></div></div>
</div>
{FT(6, True, '국조법 제53조②, 시행령 제93조②')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '해외 계좌가 있다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">신고</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
