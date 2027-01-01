import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 449
SERIES = '32'
SLUG = 'executive-retirement-pay-interim-settlement-reasons'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '대표님·임원 퇴직금을 중간에 정산받으시려면 — 무주택 세대주의 집 구입, 3개월 이상 치료·요양, 재해 같은 정해진 사유만 손금, 전세자금·연봉제 전환 정산은 실제 퇴직 때까지 업무무관 가지급금'
DESC = '법인이 임원에게 지급하는 퇴직급여는 현실적으로 퇴직하는 경우에만 손금이며(법인세법 시행령 제44조①), 임원의 중간정산은 정관 또는 정관에서 위임된 퇴직급여지급규정에 따라 1년 이상 무주택 세대주의 주택 구입(3개월 내 취득), 본인·배우자·부양가족의 3개월 이상 질병 치료·요양, 천재지변 등 재해 사유로 지급한 경우에만 현실적인 퇴직으로 봅니다(같은 조 ②5호, 시행규칙 제22조③). 그 밖의 정산금은 실제 퇴직할 때까지 업무무관 가지급금으로 봅니다(시행규칙 제22조②, 국세청 법인세과-175, 서면-2016-법인-4473). 2027-01-01 현행 법령 기준.'
OGDESC = '법인세법 시행령 제44조①②④·제89조③, 시행규칙 제22조②③·제43조②, 국세청 법인세과-175·법인세과-591·서면-2016-법인-4473·서면-2025-법인-2286'
TAGS = ['법인세', '임원퇴직금', '중간정산', '가지급금', '퇴직급여지급규정', '부산세무사']
ALTS = ['임원 퇴직금 중간정산 (표지)', '중간정산 문의 (상담 질문)', '임원 중간정산 인정 사유 (목록)', '전세자금 중간정산 O·X 퀴즈', '현실적인 퇴직으로 보는 경우 (숫자 타일)', '가지급금 인정이자 예시 (계산 예시)', '임원 퇴직금 중간정산 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
법인을 운영하시는 대표님께서 "회사에 쌓인 내 퇴직금을 지금 미리 받을 수 없느냐"고 물으시는 경우가 많습니다. 직원은 「근로자퇴직급여 보장법」에 따라 중간정산을 받을 수 있지만, <b>대표이사·임원</b>은 세법이 정한 사유와 절차를 갖추지 않으면 회사 비용(손금)으로 인정되지 않고 오히려 <b>가지급금</b>이 됩니다. 어떤 경우에 되고 안 되는지 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>임원 퇴직금은 <b>현실적으로 퇴직할 때</b> 지급해야 손금입니다. 중간정산은 <b>정관(또는 정관이 위임한 퇴직급여지급규정)</b>에 근거를 두고 <b>정해진 사유</b>가 있을 때만 퇴직으로 봅니다(법인세법 시행령 제44조①②5호).</li><li>인정 사유는 ① <b>1년 이상 무주택 세대주</b>인 임원의 주택 구입(중간정산일부터 <b>3개월 안</b>에 취득) ② 임원·배우자·생계를 같이 하는 부양가족의 <b>3개월 이상 질병 치료·요양</b> ③ <b>천재지변 등 재해</b> 세 가지뿐입니다(시행규칙 제22조③).</li><li>그 밖의 이유(전세자금, 연봉제 전환 등)로 받은 정산금은 <b>실제 퇴직할 때까지 업무무관 가지급금</b>으로 보아 인정이자 등 불이익이 생깁니다(시행규칙 제22조②, 국세청 법인세과-175).</li></ol>
<div class="small" style="margin-top:8px">(법인세법 시행령 제44조·제89조③, 시행규칙 제22조·제43조② / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"회사를 운영한 지 10년이 넘어 퇴직금이 꽤 쌓였습니다. 아이 학교 때문에 전세로 이사를 가야 하는데, 퇴직금 2억 원을 중간정산으로 먼저 받아도 괜찮을까요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>법인세법 시행령 제44조①</td><td>임원·직원의 퇴직급여는 <b>현실적으로 퇴직</b>하는 경우에 지급하는 것만 손금</td></tr>
<tr><td>같은 조 ②1호</td><td>직원이 그 법인의 <b>임원으로 취임</b>한 때(퇴직급여를 실제로 지급한 경우)는 현실적인 퇴직</td></tr>
<tr><td>같은 조 ②3호</td><td>직원: 「근로자퇴직급여 보장법」 제8조②에 따라 중간정산하여 지급한 때</td></tr>
<tr><td>같은 조 ②5호</td><td>임원: <b>정관 또는 정관에서 위임된 퇴직급여지급규정</b>에 따라 장기 요양 등 정해진 사유로 그때까지의 퇴직급여를 중간정산하여 지급한 때</td></tr>
<tr><td>시행규칙 제22조③</td><td>① 중간정산일 현재 <b>1년 이상 주택을 소유하지 않은 세대의 세대주</b>인 임원이 주택을 구입하려는 경우(중간정산일부터 <b>3개월 내 취득</b>) ② 임원(배우자·생계를 같이 하는 부양가족 포함)이 <b>3개월 이상 질병 치료·요양</b>이 필요한 경우 ③ <b>천재·지변</b>, 그 밖에 이에 준하는 재해를 입은 경우</td></tr>
<tr><td>시행규칙 제22조②</td><td>현실적으로 퇴직하지 않은 임원·직원에게 지급한 퇴직급여는 <b>현실적으로 퇴직할 때까지 업무무관 가지급금</b>(시행령 제53조①)으로 봄</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>법인세과-175<br>(2011.3.9.)</td><td>임원 중간정산은 시행규칙 제22조③ 사유로 정관(또는 위임 규정)에 따라 지급하는 경우에만 인정되며, <b>임원의 전세자금 마련은 중간정산 사유가 아님</b></td></tr>
<tr><td>서면-2016-법인-4473<br>(2016.11.22.)</td><td>지급 사유가 시행령 제44조②의 중간정산 사유(당시 4호)에 해당하지 않으면 그 지급액은 임원이 <b>실제 퇴직할 때까지 업무무관 가지급금</b>(서면2팀-364 인용)</td></tr>
<tr><td>법인세과-591<br>(2012.9.28.)</td><td>연봉제 전환으로 퇴직금을 정산해 준 뒤 다시 퇴직금 규정을 만들어 지급하면, 당초 정산금과 그 후 퇴직금 명목 지급액은 <b>실제 퇴직 때까지 가지급금</b></td></tr>
<tr><td>서면-2025-법인-2286<br>(2025.7.17.)</td><td>무주택 여부를 따질 때, 세대주인 임원이 가진 <b>소수지분 공동상속주택</b>(소득세법 시행령 제155조③ 단서에 해당하지 않는 것)은 소유 주택으로 보지 않음</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>세무 처리</th></tr>
<tr><td>정관 위임 규정에 중간정산 조항이 있고, <b>1년 이상 무주택 세대주</b>인 대표가 주택을 사려고 중간정산 → <b>3개월 안에 취득</b></td><td><b>현실적인 퇴직</b> → 한도(시행령 제44조④) 안에서 손금</td></tr>
<tr><td>같은 대표가 <b>전세자금</b> 마련을 이유로 2억 원 중간정산</td><td>손금 아님 → 실제 퇴직 때까지 <b>업무무관 가지급금</b></td></tr>
</table></div>
<p>두 번째 경우 가지급금 2억 원에 당좌대출이자율 <b>연 4.6%</b>(시행규칙 제43조②)를 적용한다고 가정하면, 대표가 회사에 이자를 내지 않을 때 <b>1년에 920만 원</b>이 인정이자로 법인 소득에 더해지고 대표의 상여로 처분됩니다. 가지급금이 있는 동안 회사의 차입금 이자 일부도 손금에서 빠질 수 있습니다.</p>
<p class="small">※ 가상 사례입니다. 인정이자율은 원칙적으로 가중평균차입이자율이고 당좌대출이자율(연 4.6%)은 정해진 경우나 선택 시 적용합니다(시행령 제89조③). 실제 금액은 회사의 차입금·이자율·기간에 따라 달라집니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>중간정산 근거가 <b>정관 또는 정관에서 위임한 퇴직급여지급규정</b>에 있어야 합니다. 규정 없이 이사회 결의만으로 지급하면 위험합니다.</li>
<li>주택 구입 사유는 <b>중간정산일 현재 1년 이상 무주택 세대의 세대주</b>여야 하고, <b>3개월 안에 실제로 취득</b>해야 합니다. 계약서·등기 서류를 꼭 보관하세요.</li>
<li>중간정산을 한 번 받았다면 다음 정산 기간은 <b>직전 정산기간이 끝난 다음 날부터</b> 계산합니다(시행령 제44조②3호 괄호).</li>
<li>중간정산이라도 <b>임원 퇴직금 한도</b>(정관 규정 금액, 없으면 1년 총급여×10%×근속연수)는 그대로 적용됩니다(<a href="/column/27-executive-retirement-pay.html">칼럼 27</a>, <a href="/column/439-executive-retirement-pay-articles-board-delegation.html">칼럼 439</a>).</li>
<li>이미 가지급금이 생겼다면 인정이자와 정리 방법은 <a href="/column/10-provisional-payment-interest.html">칼럼 10</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 정관과 <b>임원 퇴직급여지급규정</b>(중간정산 조항 포함 여부)</li>
<li>☐ 주민등록등본·주택 소유 현황(1년 이상 무주택 세대주 확인)</li>
<li>☐ 주택 매매계약서·등기사항증명서(<b>3개월 내 취득</b> 확인)</li>
<li>☐ 요양 사유라면 <b>3개월 이상 치료·요양</b>이 필요하다는 진단서</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>정관·퇴직급여지급규정</td><td>중간정산 근거 조항과 한도</td></tr>
<tr><td>임원 급여·근속 내역</td><td>취임일, 직원 근무기간, 과거 정산 이력</td></tr>
<tr><td>사유 증빙</td><td>무주택·주택 취득 서류, 진단서, 재해 확인서</td></tr>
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
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">대표님 퇴직금 미리 받기</div><div class="t">중간정산,<br>사유가 정해져 있어요</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 대표님</div><div class="say">전세금이 필요한데<br>퇴직금 2억을 미리<br><span class="mk">받아도 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">전세자금은<br><span class="hl">중간정산 사유가 아니에요</span></div></div>
<img class="ch" src="ch/wow-none.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">되는 사유 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">임원 중간정산</div><div class="h1" style="margin-top:8px">인정되는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">1년 이상 무주택 세대주<br><span style="color:#1f8a57">집 구입(3개월 내 취득)</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">본인·가족 치료·요양<br><span style="color:#1b5fa8">3개월 이상 필요</span></div></div>
 <div class="row"><div class="ic" style="background:#f08c2e">③</div><div class="tx">천재지변 등<br><span style="color:#c0392b">재해를 입은 경우</span></div></div>
</div>
{FT(3, True, '법인세법 시행규칙 제22조③')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">연봉제로 바꾸면서<br>그동안 퇴직금을 정산,<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">회사 비용 될까요?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 실제 퇴직 때까지<br><b style="font-weight:900">업무무관 가지급금</b>이에요</div>
{FT(4, True, '국세청 법인세과-591, 서면-2016-법인-4473')}</div>""",
f"""<div class="c bg-pink">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">이럴 땐 퇴직으로 봐요</div><div class="h1" style="margin-top:8px">현실적인 퇴직</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">직원→임원 취임</div><div class="amt" style="font-size:50px">O</div></div>
 <div class="tile t-green"><div class="who">규정 + 정해진 사유</div><div class="amt" style="font-size:50px">O</div></div>
 <div class="tile t-red"><div class="who">전세자금 마련</div><div class="amt" style="font-size:50px">X</div></div>
 <div class="tile t-red"><div class="who">연봉제 전환 정산</div><div class="amt" style="font-size:50px">X</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">퇴직급여를 실제로 지급한 경우 기준</div>
{FT(5, True, '법인세법 시행령 제44조②, 법인세과-175')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">사유 없이 2억 원 정산 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">가지급금 인정이자</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>가지급금</small><b style="font-size:54px">2억</b></div><div class="op">×</div><div class="bx"><small>당좌대출이자율</small><b style="font-size:54px">4.6%</b></div></div>
<div class="total" style="top:610px"><small>1년 인정이자(익금·대표 상여)</small><b>연 920만 원</b><span>이자를 안 냈을 때, 실제 퇴직 때까지</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">정관·규정부터<br><b style="color:#e0463c">중간정산 조항 확인</b></div>
{FT(6, True, '법인세법 시행규칙 제22조②·제43조②')}</div>""",
CTA('임원 퇴직금 중간정산 전에,', '<span class="hl">정관·규정</span>부터 점검하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
