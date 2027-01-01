import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 444
SLUG = 'joint-rental-business-loan-interest-expense'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '가족과 함께 상가·임대주택을 사면서 대출을 받으셨다면 — 각자 출자금을 마련하려고 빌린 돈의 이자는 공동사업 경비가 아닙니다, 공동사업을 위해 빌린 돈 이자는 경비, 본인이 사는 부분 이자는 면적 비율만큼 제외'
DESC = '거주자가 부동산임대업의 공동사업에 출자하기 위하여 차입한 금액의 지급이자는 공동사업장의 필요경비가 아닙니다(국세청 소득세과-326, 재소득46073-90, 조심2010서0898). 출자를 위한 차입금 외에 공동사업을 위하여 차입한 차입금의 이자는 필요경비이며, 어느 쪽인지는 동업계약 내용과 출자금의 실제 사용내역으로 판단합니다(서면인터넷방문상담1팀-794). 임대주택을 지으려고 빌린 돈은 준공일까지 이자를 건물값에 더하고(소득세법 시행령 제75조②), 준공 후 남은 차입금 이자는 필요경비이나 본인이 거주하는 부분 상당액은 제외합니다(서면-2026-소득-2613). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제27조·제33조①5호·10호·13호·제43조, 시행령 제55조①13호·제75조·제78조, 국세청 소득세과-326, 서면-2026-소득-2613'
TAGS = ['종합소득세', '공동사업', '임대사업', '대출이자', '필요경비', '부산세무사']
ALTS = ['공동사업 대출이자 경비 (표지)', '공동사업 대출이자 (상담 질문)', '대출이자 경비 되는 것과 안 되는 것 (목록)', '출자금 대출이자 O·X 퀴즈', '본인 거주 부분 이자 제외 (숫자 타일)', '출자금 대출이자 예시 (계산 예시)', '공동사업 대출이자 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부부나 형제가 함께 상가·다가구주택을 사서 <b>공동으로 임대사업</b>을 하시는 경우가 많습니다. 이때 각자 집을 담보로 대출을 받아 돈을 보태셨다면 "그 대출 이자도 임대소득에서 경비로 빼 주느냐"는 질문을 자주 받습니다. 결론부터 말씀드리면 <b>누가, 무엇을 위해 빌렸느냐</b>에 따라 달라집니다. 국세청 해석으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>공동사업자가 <b>각자 출자금을 마련하려고 빌린 돈의 이자</b>는 공동사업장의 <b>필요경비가 아닙니다</b>(국세청 소득세과-326, 재소득46073-90).</li><li>출자 목적이 아니라 <b>공동사업을 위해 빌린 돈의 이자</b>는 필요경비입니다. 어느 쪽인지는 <b>동업계약서와 돈의 실제 사용내역</b>으로 판단합니다(서면인터넷방문상담1팀-794).</li><li>다가구주택을 지어 일부에 <b>직접 사신다면</b>, 준공 후 대출 이자 중 <b>본인 거주 부분 상당액은 빼고</b> 임대 면적 해당분만 경비입니다(서면-2026-소득-2613).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제27조·제33조①·제43조, 시행령 제55조①13호·제75조·제78조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아내와 반반으로 10억 원짜리 상가를 샀습니다. 각자 살고 있는 아파트를 담보로 2억 원씩 빌려 보탰고, 나머지는 상가를 담보로 대출받았어요. 이자를 전부 임대소득 경비로 넣어도 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 시행령 제55조①13호</td><td>총수입금액을 얻기 위하여 <b>직접 사용된 부채</b>에 대한 지급이자는 필요경비</td></tr>
<tr><td>소득세법 제43조①</td><td>공동사업은 <b>공동사업장을 1거주자로 보아</b> 소득금액을 계산한 뒤 손익분배비율대로 나눔</td></tr>
<tr><td>소득세법 제33조①5호·13호</td><td>가사 관련 경비, 업무와 직접 관련 없는 지출은 필요경비가 아님</td></tr>
<tr><td>소득세법 제33조①10호, 시행령 제75조</td><td>사업용 자산의 건설에 쓴 차입금 이자는 <b>준공된 날까지 건물값(자본적 지출)</b>에 더하고, 준공 후 남은 차입금 이자는 필요경비</td></tr>
</table></div>

<h2>2. 국세청·심판원은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석·결정</th><th>내용</th></tr>
<tr><td>재소득46073-90<br>(2000.5.1.)</td><td>거주자가 부동산임대업의 공동사업에 <b>출자하기 위하여 차입한 금액의 지급이자</b>는 공동사업장의 필요경비에 해당하지 않음</td></tr>
<tr><td>소득세과-326<br>(2009.1.28.)</td><td>부부가 공동으로 임대업을 하며 취득자금을 조달한 사안에서 같은 취지로 회신</td></tr>
<tr><td>서면인터넷방문상담1팀-794<br>(2008.6.10.)</td><td>출자를 위한 차입금 외에 <b>공동사업을 위하여 차입한 차입금의 이자</b>는 필요경비. 출자용인지 사업용인지는 <b>동업계약 내용과 출자금의 실제 사용내역</b> 등으로 판단(서면1팀-1170 인용)</td></tr>
<tr><td>조심2010서0898<br>(2010.12.7.)</td><td>지분비율에 따라 출자해야 할 <b>자신의 출자지분에 상응하는 자금</b>을 대출받은 것은 공동사업과 무관한 개인 채무로 보아 이자 필요경비 불산입 처분 정당(기각)</td></tr>
<tr><td>서면-2026-소득-2613<br>(2026.10.15.)</td><td>다가구주택 신축 후 일부에 본인이 거주하는 경우, 준공 후 남은 차입금 이자 중 <b>본인 거주 부분 상당액은 필요경비 아님</b>, 임대 사용면적 해당분만 필요경비. 일부 상환 시 <b>사용면적 비율대로 상환</b>한 것으로 봄</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>대출</th><th>연 이자(가정)</th><th>경비 여부</th></tr>
<tr><td>부부가 각자 아파트 담보로 빌려 <b>출자금</b>으로 낸 4억 원(연 4.5%)</td><td>1,800만 원</td><td><b>경비 아님</b></td></tr>
<tr><td>동업계약에 따라 <b>공동사업장이 사업을 위해</b> 빌린 돈</td><td>—</td><td>경비(출자용이 아님이 확인되어야 함)</td></tr>
</table></div>
<p>다가구주택 3가구를 대출 3억 원(연 4%, 이자 1,200만 원)으로 지은 뒤 1가구에 직접 사신다면, 세 가구 면적이 같다고 가정할 때 <b>800만 원만 경비</b>이고 <b>400만 원(3분의 1)</b>은 빠집니다. 대출을 일부 갚아도 거주 부분부터 갚은 것으로 볼 수 없고 <b>면적 비율대로</b> 갚은 것으로 봅니다.</p>
<p class="small">※ 가상 사례입니다. 대출 이자가 경비가 되는지는 대출 명의보다 <b>실제로 무엇에 쓰였는지</b>가 중요합니다. 같은 대출이라도 동업계약 내용과 자금 흐름에 따라 결론이 달라질 수 있습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>동업계약서</b>에 각자의 출자금액과, 공동사업장이 별도로 빌릴 차입금을 구분해 적어 두시면 나중에 판단 근거가 됩니다.</li>
<li>건물을 <b>새로 짓는 중</b>이라면 준공일까지의 이자는 그해 경비가 아니라 <b>건물값</b>에 더합니다(시행령 제75조②, <a href="/column/394-construction-loan-interest-capitalization.html">칼럼 394</a>).</li>
<li>사업용 자산보다 부채가 많은 <b>초과인출금</b>이 있으면 그 부분 이자도 경비에서 빠집니다(<a href="/column/47-household-expense-disallowance.html">칼럼 47</a>).</li>
<li>가족과 공동사업을 하실 때 손익분배비율에 관한 주의점은 <a href="/column/70-joint-business-income-split.html">칼럼 70</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>동업계약서</b>(출자금액·손익분배비율·차입 약정)</li>
<li>☐ 대출 약정서(차입자 명의·담보·대출 목적)</li>
<li>☐ 대출금이 실제로 쓰인 <b>계좌 흐름</b>(매매대금·공사비 지급 내역)</li>
<li>☐ 본인 거주 부분이 있다면 <b>가구별 면적</b>이 나온 건축물대장</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>동업계약서</td><td>출자금과 사업 차입금 구분</td></tr>
<tr><td>대출 약정서·이자 내역</td><td>명의·목적·연간 이자</td></tr>
<tr><td>건축물대장·임대차계약서</td><td>임대 면적과 본인 거주 면적</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">함께 산 상가, 대출 이자</div><div class="t">출자금 대출 이자는<br>경비 아니에요</div><div class="series">종합소득세 절세 series 61편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">아내와 상가를 사면서<br>각자 2억씩 빌려 보탰어요.<br><span class="mk">이자, 경비 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">출자금 마련 대출은<br><span class="hl">경비가 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">구분 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">임대사업 대출 이자</div><div class="h1" style="margin-top:8px">경비가 될까요?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">각자 출자금 마련 대출<br><span style="color:#c0392b">경비 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">공동사업을 위해 빌린 돈<br><span style="color:#1f8a57">경비 인정</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">짓는 중(준공 전) 이자<br><span style="color:#1b5fa8">건물값에 더함</span></div></div>
</div>
{FT(3, True, '국세청 소득세과-326, 소득세법 시행령 제75조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">내 지분만큼 출자하려고<br>내 집 담보로 빌린 돈,<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">이자는 경비?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 공동사업과 무관한<br><b style="font-weight:900">개인 채무</b>로 봐요</div>
{FT(4, True, '조세심판원 조심2010서0898')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">다가구 3가구 중 1가구 거주 (가상)</div><div class="h1" style="margin-top:8px">이자 1,200만 원</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">임대 2가구분</div><div class="amt" style="font-size:54px">800만</div></div>
 <div class="tile t-red"><div class="who">본인 거주분</div><div class="amt" style="font-size:54px">400만</div></div>
 <div class="tile t-green"><div class="who">경비</div><div class="amt" style="font-size:54px">O</div></div>
 <div class="tile t-red"><div class="who">경비</div><div class="amt" style="font-size:54px">X</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">가구 면적이 같다고 가정, 상환도 면적 비율대로</div>
{FT(5, True, '국세청 서면-2026-소득-2613')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부부가 각자 2억씩 빌려 출자 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">빠지는 이자는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>출자용 대출</small><b style="font-size:54px">4억</b></div><div class="op">×</div><div class="bx"><small>연 이자율</small><b style="font-size:54px">4.5%</b></div></div>
<div class="total" style="top:610px"><small>경비로 못 넣는 이자</small><b>연 1,800만 원</b><span>공동사업장이 빌린 돈은 따로 판단</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">동업계약서에<br><b style="color:#e0463c">출자금·차입금 구분</b></div>
{FT(6, True, '국세청 재소득46073-90, 소득세과-326')}</div>""",
CTA('함께 임대사업을 하신다면,', '<span class="hl">대출 구조</span>부터 점검하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
