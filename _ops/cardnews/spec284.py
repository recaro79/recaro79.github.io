import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 284
SLUG = 'tax-exempt-business-status-report'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '병의원·학원·주택임대 사장님, 2월 10일 사업장현황신고 챙기세요 — 면세 개인사업자의 1년 수입금액 신고, 의료업·수의업·약국은 미신고 시 수입금액의 0.5% 가산세'
DESC = '부가가치세가 면제되는 개인사업자(병·의원, 학원, 주택임대업, 농·축·수산물 판매 등)는 1년 수입금액과 결제수단별 내역, 계산서·카드 수취 내역을 다음 해 2월 10일까지 사업장현황신고로 신고합니다. 2026년분은 2027년 2월 10일(수)까지입니다. 의료업·수의업·약국은 신고하지 않거나 적게 신고하면 그 수입금액의 0.5%가 가산세로 붙고, 종이 계산서 합계표를 내지 않으면 별도 가산세가 있습니다. 소득세법 제78조·제81조의3·제81조의10·제163조, 시행령 제141조·제147조의2 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제78조·제81조의3·제163조, 시행령 제141조·제147조의2'
TAGS = ['사업장현황신고', '면세사업자', '병의원세무', '학원세무', '2월10일', '부산세무사']
ALTS = ['사업장현황신고 (표지)', '사업장현황신고 (상담 질문)', '사업장현황신고 (신고 대상)', '사업장현황신고 (O·X 퀴즈)', '사업장현황신고 (가산세 계산)', '사업장현황신고 (신고 내용)', '사업장현황신고 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
1월에 부가세 신고를 마치면 한숨 돌리시지만, <b>부가세가 면제되는 사장님</b>들께는 2월에 챙기실 신고가 하나 더 있습니다. 바로 <b>사업장현황신고</b>입니다. 병·의원, 학원, 주택임대 사장님이라면 오늘 내용을 꼭 확인해 주세요.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부가세 <b>면세 개인사업자</b>는 1년 수입금액을 <b>다음 해 2월 10일까지</b> 사업장현황신고로 신고합니다(2026년분은 <b>2027년 2월 10일</b>).</li><li><b>의료업·수의업·약국</b>은 신고하지 않거나 적게 신고하면 그 수입금액의 <b>0.5%</b>가 가산세로 붙습니다.</li><li>신고한 수입금액은 <b>5월 종합소득세</b>의 기초가 되므로 정확하게 맞추는 것이 중요합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제78조·제81조의3·제81조의10·제163조, 시행령 제141조·제147조의2 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부가세 신고 대상이 아니라고 들었는데, 2월에 또 신고할 게 있나요?"</div>

<h2>1. 누가 신고하나요?</h2>
<p>소득세법 제78조는 개인 <b>사업자</b>(그해 폐업·휴업한 사업자 포함)에게 사업장의 현황을 <b>다음 연도 2월 10일까지</b> 사업장 관할 세무서에 신고하도록 정합니다. 다만 부가가치세 과세사업자가 부가세 신고를 했다면 사업장현황신고를 한 것으로 봅니다. 그래서 실제로 신고하셔야 하는 분은 주로 <b>부가세 면세 개인사업자</b>입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>사업장현황신고</th></tr>
<tr><td>면세 개인사업자(병·의원, 학원, 주택임대업, 농·축·수산물 판매 등)</td><td><b>신고 대상</b></td></tr>
<tr><td>과세·면세 겸업 사업자</td><td>부가세 신고 때 면세 수입금액을 신고하면 그 면세분은 신고한 것으로 봄</td></tr>
<tr><td>부가세 과세사업자</td><td>부가세 신고로 갈음</td></tr>
<tr><td>사업자가 사망·출국해 소득세 과세표준을 이미 신고하는 경우</td><td>신고한 것으로 봄</td></tr>
<tr><td>납세조합 가입자, 보험모집인, 음료품 계약배달 판매원 등</td><td>신고하지 않을 수 있음(시행령 제141조④)</td></tr>
</table></div>
<p class="small">※ 사업장이 두 곳 이상이면 <b>사업장마다</b> 신고합니다(시행령 제141조③).</p>

<h2>2. 무엇을 신고하나요?</h2>
<ul class="check">
<li>☐ 사업자 인적 사항</li>
<li>☐ <b>업종별 수입금액</b></li>
<li>☐ 수입금액의 <b>결제수단별 내역</b>(카드·현금영수증·현금 등)</li>
<li>☐ 계산서·세금계산서·신용카드매출전표·현금영수증 <b>수취 내역</b>(경비 쪽)</li>
</ul>
<p>국세청장이 필요하다고 인정하는 업종은 수입금액 명세서 등 관련 자료를 함께 붙입니다(시행령 제141조①). 또 종이 계산서를 주고받았다면 <b>매출·매입처별 계산서합계표</b>도 같은 기한까지 제출합니다. 전자계산서를 발급·전송한 분은 합계표를 내지 않아도 됩니다(법 제163조⑤, 시행령 제212조①).</p>

<h2>3. 안 하면 어떻게 되나요?</h2>
<p><b>의료업·수의업·약국</b>(시행령 제147조의2)은 사업장현황신고를 하지 않거나 수입금액을 적게 신고하면, 신고하지 않은(적게 신고한) <b>수입금액의 0.5%</b>를 가산세로 냅니다. 이 가산세는 종합소득세 <b>산출세액이 없어도</b> 붙습니다(법 제81조의3).</p>
<div class="tbl"><table>
<tr><th>사례(가상)</th><th>가산세</th></tr>
<tr><td>의원 수입금액 5억 원, 신고하지 않음</td><td>5억 원 × 0.5% = <b>250만 원</b></td></tr>
<tr><td>실제 5억 원인데 4억 원으로 신고</td><td>1억 원 × 0.5% = <b>50만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산했습니다.</p>
<p>또 종이 계산서합계표를 기한까지 내지 않으면 공급가액의 0.5%(기한 후 1개월 안에 내면 0.3%) 가산세가 있습니다(법 제81조의10①2호, 대통령령으로 정하는 소규모사업자 제외). 그 밖의 업종은 사업장현황신고 불성실 가산세는 없지만, 세무서가 수입금액을 조사·확인할 수 있고(시행령 제141조⑤), 무엇보다 이 신고 수입금액이 <b>5월 종합소득세 신고의 출발점</b>이 됩니다.</p>

<h2>4. 미리 준비하실 것</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>카드 매출·현금영수증 내역(홈택스 조회)</td><td>결제수단별 수입금액</td></tr>
<tr><td>현금 매출 장부·통장 입금 내역</td><td>현금 수입 누락 여부</td></tr>
<tr><td>국민건강보험공단 지급 내역(병·의원·약국)</td><td>급여 수입금액</td></tr>
<tr><td>주택 임대차계약서</td><td>월세·보증금(주택임대업)</td></tr>
<tr><td>계산서·세금계산서·카드 매입 내역</td><td>경비 수취 내역</td></tr>
</table></div>
<p>사업장현황신고는 홈택스에서 직접 하실 수 있지만, 5월 종합소득세 장부와 숫자가 맞아야 나중에 설명할 일이 줄어듭니다. 1월 중에 자료를 보내 주시면 2월 10일 전에 함께 정리해 드리겠습니다. 주택임대 소득 과세는 <a href="/column/23-housing-rental-income-tax.html">칼럼 23</a>, 2기 부가세 확정신고는 <a href="/column/272-vat-second-half-final-return-2027.html">칼럼 272</a>를 참고해 주세요.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">병의원·학원·주택임대 사장님</div><div class="t">2월 10일<br>사업장현황신고</div><div class="series">종합소득세 절세 series 31편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">원장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">박○○ 원장님</div><div class="say">부가세 면세인데<br><span class="mk">2월에 또</span><br>신고가 있나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">네, 1년 수입을<br><span class="hl">2월 10일까지</span></div></div>
<img class="ch" src="ch/wink-wave.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">대상 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">누가 신고하나요?</div><div class="h1" style="margin-top:8px">신고 대상</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">면세 개인사업자<br><span style="color:#1f8a57">병의원·학원·주택임대</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">과세사업자<br><span style="color:#1b5fa8">부가세 신고로 갈음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사업장 2곳 이상<br><span style="color:#c0392b">사업장마다 신고</span></div></div>
</div>
{FT(3, True, '소득세법 제78조①, 시행령 제141조③')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">세금이 0원이면<br>의원 현황신고<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">가산세도 없다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 산출세액이 없어도<br><b style="font-weight:900">수입금액의 0.5%</b> 가산세가 붙어요.</div>
{FT(4, True, '소득세법 제81조의3②')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">의료업·수의업·약국 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">미신고 가산세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>미신고 수입금액</small><b style="color:#2fa36b">5억</b></div><div class="op">×</div><div class="bx"><small>가산세율</small><b style="color:#ff5c8a">0.5%</b></div></div>
<div class="total" style="top:610px"><small>사업장현황신고 불성실 가산세</small><b>250만 원</b><span>4억으로 적게 신고 → 1억 × 0.5% = 50만 원</span></div>
<img class="ch" src="ch/smile-calc-sweat.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">대상 업종</b><br>· 의료업 · 수의업<br>· 약국</div>
{FT(5, True, '소득세법 제81조의3①, 시행령 제147조의2')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이렇게 적어요</div><div class="h1" style="margin-top:8px">신고 내용</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">업종별 수입금액<br><span style="color:#1f8a57">결제수단별 내역</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">경비 수취 내역<br><span style="color:#1b5fa8">계산서·카드·현금영수증</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">종이 계산서 합계표<br><span style="color:#c0392b">전자 전송분은 제외</span></div></div>
</div>
{FT(6, True, '소득세법 제78조②·제163조⑤, 시행령 제141조②')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '2월 10일 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">현황신고</span> 준비!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
