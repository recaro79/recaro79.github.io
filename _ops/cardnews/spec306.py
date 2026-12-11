import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 306
SLUG = 'corporate-liquidation-income-tax'
CAT = '법인세'
DATE = '2026-12-11'
TITLE = '운영하지 않는 법인을 정리하신다면 — 해산·청산 때 법인은 청산소득(잔여재산 − 자기자본)에 법인세, 주주는 돌려받은 돈 중 출자금을 넘는 부분이 배당(의제배당 14% 원천징수), 잔여재산가액 확정일부터 3개월 안 신고'
DESC = '법인이 해산하면 해산등기일까지 사업연도를 끊어 법인세를 신고하고, 청산이 끝나면 잔여재산가액에서 해산등기일 현재 자기자본(자본금+잉여금)을 뺀 청산소득에 일반 법인세율을 적용해 잔여재산가액 확정일이 속하는 달의 말일부터 3개월 안에 신고합니다. 주주가 분배받은 잔여재산 중 주식 취득가액을 넘는 금액은 의제배당으로 배당소득(원천징수 14%)입니다. 법인세법 제8조·제79조·제83조·제84조, 소득세법 제17조·제129조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '법인세법 제8조·제79조·제83조·제84조, 소득세법 제17조②3호'
TAGS = ['법인청산', '법인해산', '청산소득', '의제배당', '법인정리', '부산세무사']
ALTS = ['법인 해산·청산 세금 (표지)', '법인 해산·청산 세금 (상담 질문)', '법인 해산·청산 세금 (순서)', '법인 해산·청산 세금 (O·X 퀴즈)', '법인 해산·청산 세금 (계산)', '법인 해산·청산 세금 (신고)', '법인 해산·청산 세금 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
사업을 접었거나 쓰지 않는 법인을 그대로 두시면 매년 신고 부담이 남습니다. 그래서 <b>"법인을 깔끔하게 정리하려면 세금이 얼마나 나오나요?"</b>라는 질문을 받습니다. 법인을 정리(해산·청산)할 때는 <b>법인의 청산소득 법인세</b>와 <b>주주의 배당소득세</b> 두 가지를 함께 보셔야 합니다. 오늘은 그 구조를 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>법인은 <b>청산소득 = 잔여재산가액 − 해산등기일 현재 자기자본(자본금+잉여금)</b>에 일반 법인세율(2억 원 이하 10% 등)로 법인세를 냅니다.</li><li>주주는 돌려받은 잔여재산 중 <b>주식 취득가액을 넘는 금액</b>이 <b>배당소득(의제배당)</b>으로, 14% 원천징수 후 금융소득이 연 2천만 원을 넘으면 종합과세됩니다.</li><li>청산소득 법인세는 <b>잔여재산가액 확정일이 속하는 달의 말일부터 3개월</b> 안에 신고하고, 청산소득이 없어도 신고합니다.</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제8조·제79조·제83조·제84조, 소득세법 제17조②3호·제129조①2호 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 전에 세운 법인을 정리하려고 합니다. 남은 재산을 제가 가져오면 세금이 어떻게 되나요?"</div>

<h2>1. 해산부터 청산까지 세금 순서</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>세금</th><th>근거</th></tr>
<tr><td>① 해산등기</td><td>사업연도 개시일~<b>해산등기일</b>까지를 1사업연도로 보아 일반 법인세 신고</td><td>법인세법 제8조①</td></tr>
<tr><td>② 청산 중</td><td>청산기간에 생긴 각 사업연도 소득은 그 사업연도 소득에 산입</td><td>제79조⑥</td></tr>
<tr><td>③ 잔여재산 확정</td><td><b>청산소득</b> = 잔여재산가액 − 해산등기일 현재 자기자본 총액(이월결손금은 잉여금 범위에서 상계)</td><td>제79조①④</td></tr>
<tr><td>④ 청산소득 법인세</td><td>일반 법인세율(제55조①) 적용, 확정일이 속하는 달의 말일부터 3개월 안 신고</td><td>제83조·제84조</td></tr>
<tr><td>⑤ 주주 분배</td><td>분배받은 금액 − 주식 취득에 쓴 금액 = <b>의제배당</b>(배당소득)</td><td>소득세법 제17조②3호</td></tr>
</table></div>

<h2>2. 계산 예시</h2>
<p>대표님이 100% 주주인 ㈜○○(가칭)의 해산등기일 현재 자본금 1억 원, 이익잉여금 2억 원(자기자본 3억 원)이고, 남은 재산(부동산 처분대금 등)을 모두 정리한 잔여재산가액이 4억 원인 경우입니다. 대표님의 주식 취득가액은 1억 원입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액(원)</th></tr>
<tr><td>청산소득</td><td>4억 − 3억</td><td>100,000,000</td></tr>
<tr><td>청산소득 법인세</td><td>1억 × 10%</td><td>10,000,000</td></tr>
<tr><td>주주 분배액</td><td>4억 − 1천만</td><td>390,000,000</td></tr>
<tr><td>의제배당(배당소득)</td><td>3억 9천만 − 취득가액 1억</td><td>290,000,000</td></tr>
<tr><td>배당소득 원천징수</td><td>2억 9천만 × 14%(지방소득세 10% 별도)</td><td>40,600,000</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 단순화한 가상 사례이며 python으로 계산·검산했습니다. 해산 전 사업연도 법인세, 청산비용 등은 반영하지 않았습니다. 배당소득은 다른 금융소득과 합쳐 연 2천만 원을 넘으면 다음 해 5월 종합과세됩니다(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>).</p>

<h2>3. 확인해 두실 점</h2>
<ul class="check">
<li>☐ 해산등기일 현재 <b>재무상태표</b>(자본금·잉여금·이월결손금)를 정리했다.</li>
<li>☐ 법인 명의 <b>부동산·차량</b>을 처분할 때의 법인세(토지 등 양도소득 추가 법인세 포함)를 미리 계산했다(<a href="/column/118-corporate-land-gain-surcharge.html">칼럼 118</a>).</li>
<li>☐ 대표님 <b>가지급금</b>이 남아 있다면 청산 전에 정리 방법을 검토했다(<a href="/column/10-provisional-payment-interest.html">칼럼 10</a>).</li>
<li>☐ 주주가 받을 배당소득의 <b>종합과세</b> 영향을 계산했다.</li>
<li>☐ 청산소득이 없어도 <b>신고 의무</b>가 있다는 점을 알았다(제84조③).</li>
</ul>
<p>법인 정리는 해산 시기와 재산 처분 순서에 따라 세금이 달라집니다. 정리를 결정하시기 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>최근 재무제표·법인세 신고서</td><td>자기자본·이월결손금</td></tr>
<tr><td>법인 보유 자산 목록(부동산·차량·예금)</td><td>잔여재산가액</td></tr>
<tr><td>주주명부·주식 취득 자료</td><td>의제배당 계산</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">법인 해산·청산</div><div class="t">법인을 정리하면<br>세금은 두 번?</div><div class="series">법인세 절세 series 18편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">㈜○○ 대표님</div><div class="say">법인을 정리하고<br>남은 재산을 가져오면<br><span class="mk">세금</span>은요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">법인 <span class="hl">청산소득세</span> +<br>대표님 배당소득세</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">순서 보기 →</div>
{FT(2, False)}</div>''',
# 3 순서
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">해산부터 청산까지</div><div class="h1" style="margin-top:8px">세금 순서</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">해산등기일까지<br><span style="color:#1f8a57">일반 법인세 신고</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">잔여재산 − 자기자본<br><span style="color:#1b5fa8">청산소득 법인세</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">주주 분배 − 출자금<br><span style="color:#c0392b">의제배당</span></div></div>
</div>
{FT(3, True, '법인세법 제8조·제79조, 소득세법 제17조②3호')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">청산소득이 없으면<br>청산 법인세 신고는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">안 해도 된다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 청산소득이 없어도<br><b style="font-weight:900">신고 의무</b>가 있어요.</div>
{FT(4, True, '법인세법 제84조③')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">자기자본 3억 · 잔여재산 4억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마일까요?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>청산소득 법인세</small><b style="color:#2fa36b;font-size:60px">1,000만</b></div><div class="op">+</div><div class="bx"><small>배당 원천징수</small><b style="color:#ff5c8a;font-size:60px">4,060만</b></div></div>
<div class="total" style="top:610px"><small>의제배당</small><b>2억 9천만 원</b><span>3억 9천만 분배 − 출자금 1억</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">연 2천만 원 넘는</b><br>금융소득은<br>다음 해 종합과세</div>
{FT(5, True, '법인세법 제55조·제79조, 소득세법 제129조')}</div>''',
# 6 신고
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">놓치기 쉬운</div><div class="h1" style="margin-top:8px">신고 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">해산 사업연도<br><span style="color:#1f8a57">종료 후 3개월</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">청산소득 법인세<br><span style="color:#1b5fa8">확정일 달 말일+3개월</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">배당 원천징수<br><span style="color:#c0392b">지급한 다음 달 10일</span></div></div>
</div>
{FT(6, True, '법인세법 제60조·제84조, 소득세법 제128조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '법인 정리 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">순서</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
