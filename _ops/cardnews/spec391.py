import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 391
SLUG = 'bonus-issue-deemed-dividend'
CAT = '종합소득세'
DATE = '2026-12-25'
TITLE = '회사가 무상증자를 하면 주주는 세금을 낼까요 — 이익잉여금을 자본에 넣어 받은 무상주는 "의제배당"(액면가로 배당소득 14% 원천징수), 주식발행초과금 등 자본준비금 전입은 과세 제외'
DESC = '소득세법 제17조제2항제2호와 시행령 제27조에 따라 법인이 잉여금을 자본에 전입해 주주가 받는 무상주는 액면가액으로 의제배당(배당소득)이 됩니다. 다만 주식발행액면초과액 등 법인세법 제17조제1항의 자본준비금(일부 제외)과 재평가적립금(토지 재평가차액 상당액 제외)을 전입한 무상주는 제외하고, 이때는 신·구 주식의 1주당 장부가액을 나눠 계산합니다. 자기주식을 가진 상태에서 자본준비금을 전입해 다른 주주 지분이 늘면 그 증가분은 의제배당입니다(제17조제2항제5호). 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제17조제2항제2호·제5호, 시행령 제27조제1항·제2항·제4항, 법인세법 제17조제1항'
TAGS = ['무상증자', '의제배당', '배당소득', '가족법인', '이익잉여금', '부산세무사']
ALTS = ['무상증자 의제배당 (표지)', '무상증자 의제배당 (상담 질문)', '무상증자 의제배당 (과세 여부)', '무상증자 의제배당 (O·X 퀴즈)', '무상증자 의제배당 (세금 예시)', '무상증자 의제배당 (주의할 점)', '무상증자 의제배당 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
가족법인을 운영하시면서 자본금을 늘리려고 <b>무상증자</b>를 검토하시는 대표님이 많습니다. 돈을 내지 않고 주식이 늘어나니 세금과 상관없어 보이지만, 회사가 쌓아 둔 <b>이익잉여금</b>을 자본에 넣어 무상주를 나눠 주면 주주가 <b>배당을 받은 것으로 보아(의제배당)</b> 배당소득세가 나옵니다. 어떤 잉여금을 쓰느냐에 따라 결과가 달라집니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>이익잉여금</b>을 자본에 넣어 받은 무상주는 <b>액면가액</b>만큼 <b>의제배당</b>(배당소득)이며, 회사는 지급할 때 <b>14% 원천징수</b>(지방소득세 별도)를 합니다.</li><li><b>주식발행초과금 등 자본준비금</b>(일부 제외)이나 재평가적립금(토지 재평가차액 상당액 제외)을 전입한 무상주는 <b>의제배당에서 제외</b>됩니다.</li><li>회사가 <b>자기주식</b>을 가진 상태에서 자본준비금을 전입해 다른 주주의 <b>지분율이 늘면</b>, 늘어난 지분 상당액은 의제배당입니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제17조제2항제2호·제5호, 시행령 제27조제1항·제2항·제4항, 소득세법 제129조제1항제2호 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지와 제가 6:4로 가진 가족법인에 이익잉여금이 1억 원쯤 쌓였는데, 자본금을 늘리려고 무상증자를 하려 합니다. 돈이 오가지 않으니 세금은 없겠지요?"</div>

<h2>1. 무상증자, 과세될까요?</h2>
<div class="tbl"><table>
<tr><th>자본에 전입하는 재원</th><th>주주 과세</th><th>근거</th></tr>
<tr><td><b>이익잉여금</b>(이익준비금·임의적립금·미처분이익잉여금 등)</td><td><b>의제배당</b> — 무상주 <b>액면가액</b>이 배당소득</td><td>소득세법 제17조②2호 본문, 시행령 제27조①1호가목</td></tr>
<tr><td>자본준비금 중 법인세법 제17조①의 금액(<b>주식발행액면초과액</b>·감자차익 등, 일부 제외)</td><td><b>제외</b>(과세 안 함)</td><td>소득세법 제17조②2호가목, 시행령 제27조④</td></tr>
<tr><td>「자산재평가법」상 재평가적립금</td><td>제외. 단 <b>토지 재평가차액 상당액</b>은 의제배당</td><td>소득세법 제17조②2호나목</td></tr>
<tr><td>자기주식 보유 상태에서 위 제외 재원 전입</td><td>다른 주주 <b>지분율이 늘어난 만큼</b> 의제배당</td><td>소득세법 제17조②5호</td></tr>
</table></div>
<p class="small">※ 과세가 제외되는 무상주를 받으면 신·구 주식의 1주당 장부가액은 "구주식 1주당 장부가액 ÷ (1 + 구주식 1주당 신주 배정 수)"로 나눠 계산합니다(시행령 제27조②). 나중에 주식을 팔 때 취득가액에 영향을 줍니다.</p>

<h2>2. 세금 예시 (가상 사례)</h2>
<p>사연처럼 이익잉여금 <b>1억 원</b>을 자본에 넣어 1주 액면 <b>5,000원</b>짜리 무상주 <b>2만 주</b>를 발행하고, 아버지 60%·자녀 40% 비율로 나눠 받는다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>아버지(60%)</th><th>자녀(40%)</th></tr>
<tr><td>받는 무상주</td><td>12,000주</td><td>8,000주</td></tr>
<tr><td>의제배당(액면가)</td><td>6,000만 원</td><td>4,000만 원</td></tr>
<tr><td>회사의 원천징수(14%)</td><td>840만 원</td><td><b>560만 원</b></td></tr>
<tr><td>금융소득 종합과세</td><td colspan="2">각자 그 해 이자·배당 합계가 <b>2천만 원을 넘으면</b> 다음 해 5월 종합과세 신고(<a href="/column/60-financial-income-comprehensive-tax.html">칼럼 60</a>)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세(원천징수세액의 10%)는 별도입니다. 무상주는 현금이 들어오지 않는데도 세금이 생기므로, 원천징수할 돈을 미리 준비하셔야 합니다.</p>

<h2>3. 주의할 점</h2>
<ul>
<li>무상증자 재원을 <b>주식발행초과금</b>으로 할지 <b>이익잉여금</b>으로 할지에 따라 주주 세금이 달라집니다. 이사회·주총 결의 전에 재무상태표의 잉여금 구성을 확인하세요.</li>
<li>회사가 <b>자기주식</b>을 갖고 있으면 과세 제외 재원이라도 의제배당이 생길 수 있습니다(<a href="/column/346-treasury-stock-deemed-dividend-2027.html">칼럼 346</a>도 참고).</li>
<li>무상주를 지분율과 다르게 배정하면 다른 주주에게 <b>증여세</b> 문제가 생길 수 있으니 미리 상담하세요(<a href="/column/150-capital-increase-forfeited-shares-gift.html">칼럼 150</a>).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 직전 사업연도 <b>재무상태표·이익잉여금처분계산서</b>로 잉여금 종류를 확인하세요.</li>
<li>☐ 무상증자 <b>이사회·주주총회 의사록</b>에 전입 재원을 분명히 적으세요.</li>
<li>☐ 의제배당이면 회사가 <b>14% 원천징수</b>해 신고·납부해야 합니다. 시기는 미리 세무사와 확인하세요.</li>
<li>☐ 주주별 그 해 <b>금융소득 합계</b>가 2천만 원을 넘는지 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>재무상태표·잉여금 내역</td><td>전입 재원 구분</td></tr>
<tr><td>주주명부·주식변동상황명세서</td><td>지분율·자기주식 보유 여부</td></tr>
<tr><td>정관(액면가)·증자 결의서</td><td>발행 주식 수·액면가액</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">돈이 안 오가는 무상증자</div><div class="t">이익잉여금이면<br>배당소득세!</div><div class="series">종합소득세 절세 series 49편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">배○○ 대표님</div><div class="say">이익잉여금 1억 원으로<br>무상증자하려 해요.<br><span class="mk">세금은 없겠지요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">주주에게<br><span class="hl">의제배당</span>이 생겨요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">과세 여부 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">자본에 넣는 재원에 따라</div><div class="h1" style="margin-top:8px">과세 여부</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">이익잉여금<br><span style="color:#c0392b">의제배당(액면가)</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">주식발행초과금 등<br><span style="color:#1f8a57">자본준비금 → 제외</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">자기주식 보유 시<br><span style="color:#1b5fa8">지분 증가분 과세</span></div></div>
</div>
{FT(3, True, '소득세법 제17조②2호·5호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">무상주는 현금을<br>안 받았으니<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">항상 비과세다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 이익잉여금 전입이면<br><b style="font-weight:900">액면가만큼 배당소득</b>이에요.</div>
{FT(4, True, '소득세법 시행령 제27조①1호가목')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">이익잉여금 1억, 액면 5,000원, 자녀 40% (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">자녀의 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>무상주</small><b style="font-size:54px">8,000주</b></div><div class="op">×</div><div class="bx"><small>액면가</small><b style="font-size:54px">5,000원</b></div></div>
<div class="total" style="top:610px"><small>의제배당 4,000만 원 × 14%</small><b>원천징수 560만 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">금융소득 2천만 원 넘으면<br><b style="color:#e0463c">종합과세</b></div>
{FT(5, True, '소득세법 제129조①2호나목')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">결의 전에</div><div class="h1" style="margin-top:8px">주의할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">재무상태표로<br><span style="color:#1b5fa8">잉여금 종류 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">의사록에<br><span style="color:#1f8a57">전입 재원 명시</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">지분율과 다른 배정<br><span style="color:#c0392b">증여세 주의</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">원천징수할 돈도 미리 준비!</div>
{FT(6, True, '소득세법 제17조②, 시행령 제27조')}</div>""",
CTA('무상증자 전에,', '<span class="hl">재원</span>부터 확인!', '2026.12.25'),
]
