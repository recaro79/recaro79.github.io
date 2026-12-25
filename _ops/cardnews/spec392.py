import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 392
SLUG = 'pre-ipo-shares-gift-valuation-public-offering-price'
CAT = '증여세'
DATE = '2026-12-25'
TITLE = '상장을 앞둔 회사 주식을 자녀에게 증여하신다면 — 상장 준비 기간 주식은 공모가격과 원래 평가액 중 큰 금액으로 평가합니다, 2027년부터는 해외 증시 상장을 신청한 주식도 같은 특례'
DESC = '상속세 및 증여세법 제63조제2항과 시행령 제57조에 따라 평가기준일 현재 기업공개를 위한 유가증권 신고(신고 없이 상장신청을 하면 상장신청) 직전 3개월(상속은 6개월)부터 최초 상장 전까지의 주식은 금융위원회 기준에 따른 공모가격과 원래 방법으로 평가한 가액 중 큰 금액으로 평가합니다. 2026.12.22. 개정으로 2027.1.1. 이후 상속·증여분부터 해외 증권시장에 상장신청을 한 법인의 주식도 이 특례 대상이 됩니다(제63조제2항제4호, 평가방법은 시행령으로 정할 예정). 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제63조제2항, 시행령 제57조제1항·제2항, 2026.12.22. 개정 제63조제2항제4호·부칙 제8조'
TAGS = ['상장전주식증여', '공모가격', '비상장주식평가', '해외상장', '세법개정2027', '부산세무사']
ALTS = ['상장 준비 주식 증여 평가 (표지)', '상장 준비 주식 증여 평가 (상담 질문)', '상장 준비 주식 증여 평가 (특례 기간)', '상장 준비 주식 증여 평가 (O·X 퀴즈)', '상장 준비 주식 증여 평가 (세금 예시)', '상장 준비 주식 증여 평가 (2027 개정)', '상장 준비 주식 증여 평가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사가 상장을 준비하면 "상장되기 전에 자녀에게 주식을 미리 넘겨 두자"는 생각을 많이 하십니다. 그런데 세법은 <b>상장 직전 일정 기간</b>에 증여하는 주식을 일반 비상장주식처럼 평가하지 않고, <b>공모가격과 비교해 더 큰 금액</b>으로 평가합니다. 2027년부터는 <b>해외 증시 상장</b>을 신청한 회사 주식에도 같은 규정이 적용됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>기업공개를 위한 <b>유가증권 신고(또는 상장신청) 직전 3개월(상속은 6개월)부터 상장 전까지</b> 증여하는 주식은 특례로 평가합니다.</li><li>평가액은 <b>공모가격</b>과 <b>원래 방법(비상장주식 보충적 평가 등)으로 평가한 가액</b> 중 <b>큰 금액</b>입니다.</li><li>2027.1.1. 이후 상속·증여분부터 <b>해외 증권시장에 상장신청</b>한 법인의 주식도 특례 대상에 추가됩니다(구체적 평가방법은 시행령으로 정할 예정).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제63조제2항, 시행령 제57조제1항·제2항, 2026.12.22. 개정 제63조제2항제4호·부칙 제8조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제가 대주주인 회사가 내년 코스닥 상장을 준비하고 있습니다. 지금 비상장주식 평가액으로 자녀에게 주식을 증여하면 세금이 적게 나오지 않을까요?"</div>

<h2>1. 언제부터 특례로 평가하나요?</h2>
<div class="tbl"><table>
<tr><th>대상 주식</th><th>특례 기간</th><th>평가액</th><th>근거</th></tr>
<tr><td>유가증권시장·코스닥 등 <b>기업공개 준비 중</b>인 주식</td><td>유가증권 신고(신고 없이 상장신청하면 상장신청) 직전 <b>3개월(증여)·6개월(상속)</b>부터 최초 상장 전까지</td><td><b>공모가격</b>과 원래 평가액 중 <b>큰 금액</b></td><td>상증법 제63조②1호, 시행령 제57조①</td></tr>
<tr><td>대통령령으로 정하는 증권시장 거래를 위해 상장신청한 비상장법인 주식</td><td>유가증권 신고(또는 등록신청) 직전 3개월(증여)·6개월(상속)부터</td><td>공모가격과 비상장주식 보충적 평가액 중 큰 금액</td><td>상증법 제63조②2호, 시행령 제57조②</td></tr>
<tr><td><b>해외 증권시장</b>에 상장신청한 비상장법인 주식(신설)</td><td colspan="2">2027.1.1. 이후 상속·증여분부터 특례 대상. 기간·평가방법은 <b>시행령으로 정할 예정</b></td><td>상증법 제63조②4호(2026.12.22. 신설), 부칙 제8조</td></tr>
</table></div>
<p class="small">※ 최대주주 등의 주식은 위 평가액에 20%를 가산할 수 있습니다(중소기업 주식 등은 제외, 상증법 제63조③). 비상장주식 원래 평가 방법은 <a href="/column/63-unlisted-stock-valuation.html">칼럼 63</a>을 보세요.</p>

<h2>2. 세금 비교 (가상 사례)</h2>
<p>성인 자녀에게 주식 <b>1만 주</b>를 증여하는데, 비상장주식 보충적 평가액은 1주 <b>1만 2천 원</b>, 결정된 공모가격은 1주 <b>2만 원</b>이라고 가정합니다(10년 내 다른 증여 없음, 할증 없음).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>특례 기간 전 증여(보충적 평가)</th><th>특례 기간 중 증여(공모가격)</th></tr>
<tr><td>증여재산가액</td><td>1억 2,000만 원</td><td>2억 원</td></tr>
<tr><td>증여재산공제</td><td>− 5,000만 원</td><td>− 5,000만 원</td></tr>
<tr><td>과세표준</td><td>7,000만 원</td><td>1억 5,000만 원</td></tr>
<tr><td>산출세액</td><td>700만 원</td><td>2,000만 원</td></tr>
<tr><td>신고세액공제 3% 후</td><td><b>679만 원</b></td><td><b>1,940만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 특례 기간 전에 증여하더라도, 증여일부터 5년 안에 상장되어 값이 크게 오르면 그 이익을 다시 증여세로 정산할 수 있습니다(상장 시세차익 증여, <a href="/column/210-pre-ipo-stock-gift-listing-gain.html">칼럼 210</a>).</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>"상장 직전에 싸게 넘기기"는 <b>특례 평가</b>와 <b>상장 시세차익 증여</b> 두 규정으로 대부분 막혀 있습니다. 증여 시점은 <b>상장 일정</b>을 확인한 뒤 정하세요.</li>
<li>해외 증시 상장을 추진하는 회사는 2027년부터 <b>국내 상장과 같은 방식</b>으로 볼 수 있으니, 시행령이 나오면 기간과 평가방법을 다시 확인해야 합니다.</li>
<li>상속이 생기면 특례 기간이 <b>6개월</b>로 더 깁니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 회사의 <b>유가증권 신고(상장신청) 예정일</b>을 확인하세요.</li>
<li>☐ 증여일 기준 <b>비상장주식 평가</b>(최근 3년 손익·순자산)를 미리 계산하세요.</li>
<li>☐ 공모가격이 정해졌다면 그 <b>결정 근거 자료</b>를 받아 두세요.</li>
<li>☐ 증여 후 5년 안 상장 가능성이 있으면 <b>정산 증여세</b>도 함께 계산하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>상장 추진 일정·주관사 자료</td><td>유가증권 신고·상장신청 시기</td></tr>
<tr><td>최근 3년 재무제표·주주명부</td><td>보충적 평가액·최대주주 여부</td></tr>
<tr><td>공모가격 결정 자료</td><td>공모가격</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#bfe3ff;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상장 앞둔 회사 주식 증여</div><div class="t">공모가격과 비교해<br>큰 금액으로</div><div class="series">증여세 절세 series 21편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">문○○ 대표님</div><div class="say">내년 상장 준비 중이에요.<br>지금 비상장 가격으로<br><span class="mk">증여하면 싸지 않나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">상장 직전이면<br><span class="hl">공모가격</span>과 비교해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">특례 기간 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">기업공개 준비 주식</div><div class="h1" style="margin-top:8px">특례 평가</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">유가증권 신고 직전<br><span style="color:#1b5fa8">3개월(상속 6개월)부터</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">최초 상장 전까지<br><span style="color:#1f8a57">증여·상속분</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">공모가격 vs 원래 평가<br><span style="color:#c0392b">큰 금액</span></div></div>
</div>
{FT(3, True, '상증법 제63조②, 시행령 제57조①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">상장 한 달 전 증여도<br>비상장주식 평가액으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">신고하면 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 특례 기간이면<br><b style="font-weight:900">공모가격과 비교해 큰 금액</b>이에요.</div>
{FT(4, True, '상증법 시행령 제57조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">1만 주, 보충적 1.2만 원 vs 공모가 2만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>특례 전</small><b style="font-size:54px">679만</b></div><div class="op">vs</div><div class="bx"><small>특례 기간 중</small><b style="color:#e0463c;font-size:54px">1,940만</b></div></div>
<div class="total" style="top:610px"><small>평가액 차이</small><b>8,000만 원</b><span>신고세액공제 3% 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">특례 전 증여도<br><b style="color:#e0463c">5년 안 상장 시 정산</b></div>
{FT(5, True, '상증법 제41조의3·제56조·제69조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027년 1월 1일부터</div><div class="h1" style="margin-top:8px">해외 상장도 특례</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">해외 증권시장에<br><span style="color:#1b5fa8">상장신청한 회사 주식</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2027년 이후<br><span style="color:#1f8a57">상속·증여분부터</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">기간·평가방법은<br><span style="color:#c0392b">시행령으로 정할 예정</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">증여 시점은 상장 일정부터 확인!</div>
{FT(6, True, '상증법 제63조②4호, 부칙 제8조')}</div>""",
CTA('상장 전 주식 증여,', '<span class="hl">시점</span>이 중요합니다!', '2026.12.25'),
]
