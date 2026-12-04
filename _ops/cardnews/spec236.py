import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 236
SLUG = 'corporate-liquidation-tax-deemed-dividend'
CAT = '법인세'
DATE = '2026-12-04'
TITLE = '법인을 정리(해산·청산)하신다면 — 법인은 청산소득 법인세(잔여재산가액 − 자기자본), 주주는 출자금보다 더 받은 몫이 의제배당, 잔여재산가액 확정일이 속하는 달 말일부터 3개월 안 신고'
DESC = '내국법인이 해산(합병·분할 제외)하면 잔여재산가액에서 해산등기일 현재 자기자본(자본금+잉여금, 이월결손금은 잉여금 한도에서 상계)을 뺀 청산소득에 일반 법인세율로 법인세를 내고, 잔여재산가액확정일이 속하는 달의 말일부터 3개월 이내에 신고합니다. 주주가 분배받은 잔여재산이 주식 취득가액을 넘는 금액은 의제배당으로 배당소득세 대상입니다. 법인세법 제55조·제79조·제83조·제84조, 소득세법 제17조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '법인세법 제79조·제83조·제84조, 소득세법 제17조제2항제3호'
TAGS = ['법인청산', '청산소득', '의제배당', '법인해산', '법인세', '부산세무사']
ALTS = ['법인 청산 세금 (표지)', '법인 청산 세금 (상담 질문)', '법인 청산 세금 (두 번의 세금)', '법인 청산 세금 (O·X 퀴즈)', '법인 청산 세금 (세금 계산)', '법인 청산 세금 (확인할 점)', '법인 청산 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이 되면 "사업을 접으려는데 법인은 어떻게 정리하나요?", "법인에 남은 돈을 가져오면 세금이 얼마나 나오나요?" 하는 상담이 늘어납니다. 법인을 해산·청산할 때는 <b>법인 단계</b>에서 한 번(청산소득 법인세), <b>주주 단계</b>에서 한 번(의제배당 소득세) 세금을 따져 봐야 합니다. 오늘은 그 구조를 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인은 <b>잔여재산가액 − 해산등기일 현재 자기자본(자본금+잉여금)</b>을 청산소득으로 보고, 일반 법인세율(10~25%)로 법인세를 냅니다.</li><li>주주가 받은 잔여재산이 <b>주식 취득에 쓴 금액</b>을 넘으면 그 차액이 <b>의제배당</b>(배당소득)입니다.</li><li>청산소득 법인세는 <b>잔여재산가액확정일이 속하는 달의 말일부터 3개월 이내</b>에 신고하며, 청산소득이 없어도 신고해야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제55조·제79조·제83조·제84조, 소득세법 제17조제2항제3호 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"법인을 정리하고 남은 4억 원을 제가 가져가면 세금이 어떻게 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>신○○ 대표님(가칭)은 지분 100%를 가진 ㈜○○을 정리하려고 하십니다. 처음 출자한 자본금은 <b>5천만 원</b>, 해산등기일 현재 장부상 자기자본(자본금+이익잉여금)은 <b>3억 5천만 원</b>입니다. 법인이 가진 토지는 팔지 않고 그대로 대표님께 분배할 예정인데, 시가로 따지면 빚을 모두 갚고 남는 잔여재산이 <b>4억 원</b>입니다. 이월결손금은 없습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 법인 단계 — 청산소득 법인세</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>청산소득</td><td><b>잔여재산가액 − 해산등기일 현재 자기자본 총액</b>(자본금 또는 출자금 + 잉여금)</td><td>법인세법 제79조제1항</td></tr>
<tr><td>이월결손금</td><td>자기자본에서 상계(잉여금 한도), 초과분은 없는 것으로 봄</td><td>같은 조 제4항</td></tr>
<tr><td>청산 중 영업·자산 매각 소득</td><td>청산소득이 아니라 그 사업연도의 일반 소득으로 과세</td><td>같은 조 제6항</td></tr>
<tr><td>세율</td><td>일반 법인세율(2억 원 이하 10%, 200억 원 이하 20% 등)</td><td>제83조, 제55조제1항</td></tr>
<tr><td>신고기한</td><td><b>잔여재산가액확정일이 속하는 달의 말일부터 3개월</b> 이내(청산소득이 없어도 신고)</td><td>제84조제1항·제3항</td></tr>
</table></div>

<h2>2. 주주 단계 — 의제배당</h2>
<p>해산한 법인의 주주가 잔여재산을 분배받아 받은 금전·재산의 가액이 <b>그 주식을 취득하기 위해 사용한 금액</b>을 넘으면 그 차액을 배당으로 봅니다(소득세법 제17조제2항제3호). 취득에 쓴 금액이 분명하지 않으면 <b>액면가액</b>을 취득가액으로 봅니다(같은 조 제4항). 의제배당은 배당소득이므로 14%(지방소득세 포함 15.4%)로 원천징수되고, 그해 이자·배당 등 금융소득이 2천만 원을 넘으면 종합소득에 합산됩니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>).</p>

<h2>3. 신○○ 대표님 사례</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>잔여재산가액</td><td>400,000,000</td></tr>
<tr><td>해산등기일 현재 자기자본</td><td>△350,000,000</td></tr>
<tr><td>청산소득</td><td>50,000,000</td></tr>
<tr><td>청산소득 법인세(× 10%)</td><td><b>5,000,000</b></td></tr>
<tr><td>대표님께 분배되는 잔여재산(4억 − 500만)</td><td>395,000,000</td></tr>
<tr><td>주식 취득가액(출자금)</td><td>△50,000,000</td></tr>
<tr><td>의제배당</td><td><b>345,000,000</b></td></tr>
<tr><td>배당소득 원천징수(× 14%, 지방소득세 별도)</td><td>48,300,000</td></tr>
</table></div>
<p>의제배당 3억 4,500만 원은 금융소득 2천만 원을 넘으므로 다음 해 5월 종합소득세 신고 때 다른 소득과 합산되어 최종 세금이 정해집니다. 그래서 <b>배당을 미리 나눠 받을지, 청산 시점을 어느 해로 할지</b>에 따라 전체 세금이 달라질 수 있습니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 청산소득 법인세 외의 지방소득세, 해산 전 사업연도 법인세, 종합과세 시 최종 세액은 반영하지 않았습니다. 토지 등 부동산을 현물로 분배받으면 취득세 등이 별도로 들 수 있습니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 해산등기일 현재 <b>재무상태표</b>와 이월결손금을 확인했다.</li>
<li>☐ 자산을 <b>팔아서</b> 나눌지, <b>그대로(현물로)</b> 나눌지 세금을 비교했다.</li>
<li>☐ 주주별 <b>주식 취득가액</b>(출자 증빙·양수 계약서)을 정리했다.</li>
<li>☐ 의제배당이 생기는 <b>해의 다른 소득</b>과 금융소득 종합과세를 함께 계산했다.</li>
<li>☐ 잔여재산가액 확정일과 <b>3개월 신고기한</b>을 일정표에 넣었다.</li>
</ul>
<p>법인 정리는 순서와 시점에 따라 세금 차이가 큽니다. 해산 결의 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>최근 재무제표·법인세 신고서</td><td>자기자본·이월결손금</td></tr>
<tr><td>법인 등기사항증명서·주주명부</td><td>주주·지분</td></tr>
<tr><td>자산 목록(부동산·주식 등)과 시가 자료</td><td>잔여재산가액</td></tr>
<tr><td>주식 취득 증빙(출자·양수 계약서)</td><td>의제배당 계산</td></tr>
<tr><td>미지급 채무·세금 내역</td><td>청산 절차</td></tr>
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
<div class="cv-txt"><div class="kick">법인을 정리하신다면</div><div class="t">청산할 때<br>세금은 두 번 따져요</div><div class="series">법인세 절세 series 10편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">신○○ 대표님</div><div class="say">법인 정리하고<br>남은 4억, <span class="mk">세금</span>은<br>어떻게 되나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">법인세 한 번,<br><span class="hl">배당소득세</span> 한 번!</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">구조 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">법인 청산 세금 구조</div><div class="h1" style="margin-top:8px">두 번의 세금</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">법인: 청산소득<br><span style="color:#1b5fa8">잔여재산 − 자기자본</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">주주: 의제배당<br><span style="color:#c0392b">받은 재산 − 출자금</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">신고기한<br><span style="color:#1f8a57">확정일 달 말일 + 3개월</span></div></div>
</div>
{FT(3, True, '법인세법 제79조·제84조, 소득세법 제17조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">청산소득이 없으면<br>청산소득 법인세<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고도 안 해도 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 청산소득이 없어도<br><b style="font-weight:900">신고는 해야 해요.</b></div>
{FT(4, True, '법인세법 제84조③')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">잔여재산 4억 · 자기자본 3.5억 · 출자금 5천만</div><div class="h1" style="font-size:62px;margin-top:6px">세금 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>청산소득 법인세</small><b style="color:#16213e">500만</b></div><div class="op">→</div><div class="bx"><small>의제배당</small><b style="color:#ff5c8a">3.45억</b></div></div>
<div class="total" style="top:610px"><small>배당소득 원천징수 14%</small><b>4,830만 원</b><span>금융소득 2천만 원 초과 → 종합과세</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 대표 지분 100%, 이월결손금 없음<br>· 지방소득세 별도</div>
{FT(5, True, '법인세법 제79조·제83조, 소득세법 제17조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">해산 결의 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">자기자본·결손금<br><span style="color:#1f8a57">해산등기일 기준</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">매각 vs 현물 분배<br><span style="color:#1b5fa8">세금 비교</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">청산 시점<br><span style="color:#c0392b">종합과세 연도 고려</span></div></div>
</div>
{FT(6, True, '법인세법 제79조, 소득세법 제17조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '법인 정리 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
