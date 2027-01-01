import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 476
SERIES = '35'
SLUG = 'joint-owned-home-loan-single-borrower-spouse-gift'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '부부 공동명의로 집을 사면서 대출은 남편 명의로만 받으셨다면 — 은행 사정으로 한 사람 명의가 됐어도 실제로 함께 갚는 채무라면 아내 몫 대출은 증여가 아니라는 부산고법 판결이 있습니다'
DESC = '부부가 공동으로 인수한 중도금대출이 은행의 "1부동산 1채무자" 업무처리 때문에 배우자 단독 명의 주택담보대출로 전환된 사안에서, 부산고등법원은 다른 배우자도 단순한 물상보증인이 아니라 실질적 공동채무자로 보아 지분비율(1/2)에 해당하는 대출금은 취득자금 출처가 소명된 것으로 판단하고 증여세 부과를 취소했습니다(부산고법 2023.10.6. 선고 2023누20195). 대출금 1/2을 수증자가 실제 부담할 채무라면 그 부분은 증여가 아니라는 결정도 있습니다(국심2005전3383). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제45조①③·제53조1호, 부산고등법원 2023누20195(1심 부산지법 2022구합22836), 국심2005전3383, 심사-증여-2020-0002'
TAGS = ['증여세', '공동명의', '주택담보대출', '자금출처', '부부증여', '부산세무사']
ALTS = ['공동명의 집 단독 명의 대출 (표지)', '공동명의 대출 문의 (상담 질문)', '남편 명의 대출은 아내 증여 O·X 퀴즈', '판단 기준 (목록)', '핵심 숫자 (숫자 타일)', '증여 여부 세액 비교 (계산 예시)', '부부 공동명의 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부부가 집을 <b>공동명의(각 1/2)</b>로 사면서 은행 대출은 <b>한 사람 명의로만</b> 받는 경우가 많습니다. 은행이 한 부동산에 채무자 한 명만 두는 방식으로 처리하기 때문인데, 나중에 자금출처조사에서 "아내 지분에 들어간 대출금은 남편이 준 것(증여)"이라는 지적을 받기도 합니다. 부산고등법원이 이 문제에서 납세자 손을 들어 준 판결을 소개해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>재산을 취득한 사람이 자력으로 샀다고 보기 어려우면 취득자금을 증여받은 것으로 <b>추정</b>하지만, 자금 출처를 <b>충분히 소명</b>하면 추정하지 않습니다(상증법 제45조①③).</li><li>부산고법은 부부가 함께 인수한 대출이 은행의 <b>"1부동산 1채무자"</b> 관행으로 남편 단독 명의가 된 경우, 아내도 <b>실질적 공동채무자</b>로 보아 아내 지분 몫 대출(1/2)은 <b>증여가 아니라고</b> 판결했습니다(2023누20195).</li><li>다만 아내가 <b>실제로 갚을 능력과 계획</b>이 있고, 실제로 원리금을 나눠 내는 등 증빙이 있어야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제45조·제53조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아내와 반반 공동명의로 아파트를 샀는데, 은행에서 대출은 한 사람만 된다고 해서 제 명의로만 받았습니다. 아내 지분에 들어간 대출금도 제가 증여한 걸로 보나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>상증법 제45조①</td><td>재산 취득자의 직업·연령·소득·재산 상태로 볼 때 자력 취득으로 보기 어려우면 취득자금을 <b>증여받은 것으로 추정</b></td></tr>
<tr><td>상증법 제45조③</td><td>취득자금이 일정 금액 이하이거나 <b>출처에 관한 충분한 소명</b>이 있으면 추정하지 않음</td></tr>
<tr><td>상증법 제53조1호</td><td>배우자에게서 받은 증여는 10년간 <b>6억 원</b>까지 공제</td></tr>
</table></div>

<h2>2. 법원·심판원은 이렇게 봤습니다</h2>
<div class="tbl"><table>
<tr><th>사건</th><th>내용</th></tr>
<tr><td>부산고등법원 2023누20195<br>(2023.10.6., 국패)<br>1심 부산지법 2022구합22836</td><td>부부가 분양권을 공동 매수하며 전 소유자의 중도금대출 약 10억 원을 <b>공동 인수</b>(은행 승낙). 주택담보대출로 전환될 때 은행의 <b>1부동산 1채무자 원칙</b>으로 남편 단독 채무자, 아내는 지분을 담보로 제공.<br>세무서는 아내 지분 몫 대출 5억 1천만 원을 남편이 증여한 것으로 보았으나, 법원은 ① 당초 공동 인수한 채무가 은행 업무 방식 때문에 한 명 명의가 된 점 ② 30년 분할상환이고 아내도 원리금 절반을 부담하기 시작한 점 ③ 아내의 소득·재산(주택 매각대금, 취업)으로 갚아 나갈 수 있었던 점을 들어 아내를 <b>실질적 공동채무자</b>로 봄 → 그 부분은 출처 소명, 나머지 증여분은 배우자공제 6억 원 이내라 <b>과세 취소</b></td></tr>
<tr><td>국심2005전3383<br>(2006.7.6.)</td><td>토지 취득자금인 대출금 중 1/2이 수증자가 실제 부담할 채무라면 취득가액의 1/2만 증여세 과세가액</td></tr>
<tr><td>심사-증여-2020-0002<br>(2020.5.20.)</td><td>근저당 채무자 명의를 바꾸지 않았더라도 실질적으로 채무를 인수·상환한 사실이 확인되면 그 채무를 공제</td></tr>
</table></div>
<p class="small">※ 개별 사건 판단이며, 실제로 함께 갚는다는 사정이 없으면 결론이 달라질 수 있습니다.</p>

<h2>3. 가상 사례로 보면</h2>
<p>20억 원 아파트를 부부가 각 1/2로 취득. 대출 10억 원(남편 단독 명의), 나머지 현금 10억 원은 모두 남편 돈이고 아내는 자기 자금이 없는 경우입니다(다른 증여 없음).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>대출 절반도 증여로 볼 때</th><th>아내를 공동채무자로 볼 때</th></tr>
<tr><td>아내 증여재산</td><td>현금 5억 + 대출 5억 = 10억 원</td><td>현금 5억 원</td></tr>
<tr><td>배우자 증여재산공제</td><td colspan="2" style="text-align:center">6억 원</td></tr>
<tr><td>과세표준</td><td>4억 원</td><td>0원</td></tr>
<tr><td><b>증여세(신고세액공제 전)</b></td><td><b>7,000만 원</b></td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ 가상 사례입니다. 무신고로 결정되면 가산세가 더해집니다. 세율: 상증법 제26조·제56조.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>대출 약정 때 은행이 단독 명의를 요구했다는 <b>사실을 기록</b>(은행 확인서, 업무 기준 안내)으로 남겨 두세요.</li>
<li>매달 원리금을 <b>아내 계좌에서 절반씩</b> 내는 등 실제 부담 사실이 가장 중요한 증빙입니다.</li>
<li>현금 부분을 배우자가 대신 냈다면 그 부분은 증여입니다. <b>배우자공제 6억 원</b> 안인지 확인하고 신고하세요.</li>
<li>취득 후 자금출처 소명 안내를 받으셨다면 <a href="/column/464-property-acquisition-debt-statement-notice-nts.html">칼럼 464</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 분양·매매계약서(공동 매수, 채무 인수 조건)</li>
<li>☐ 대출 약정서, 은행의 채무자 지정 사유 확인</li>
<li>☐ 부부별 원리금 상환 이체 내역</li>
<li>☐ 아내의 소득·재산 자료(상환 능력)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기사항증명서</td><td>지분, 근저당 채무자</td></tr>
<tr><td>대출 약정서·상환 내역</td><td>실질 공동채무 여부</td></tr>
<tr><td>취득자금 흐름표</td><td>현금 증여액, 배우자공제</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#f2c4d9;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부부 공동명의 집, 대출은 한 명만</div><div class="t">함께 갚는 대출이면<br>증여 아니에요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 고객님</div><div class="say">반반 공동명의인데<br>대출은 제 명의로만…<br><span class="mk">아내 몫은 증여인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">실제로 함께 갚으면<br><span class="hl">증여 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">대출이 남편 명의면<br>아내 지분 대출은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건 증여</span>다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 실질 공동채무면<br><b style="font-weight:900">출처 소명 인정</b></div>
{FT(3, True, '부산고법 2023누20195')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">법원이 본 기준</div><div class="h1" style="margin-top:8px">세 가지 확인</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">단독 명의 이유<br><span style="color:#1b5fa8">은행 1부동산 1채무자</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">실제 상환<br><span style="color:#1f8a57">원리금 절반 부담</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">상환 능력<br><span style="color:#b36b12">소득·재산으로 가능</span></div></div>
</div>
{FT(4, True, '상증법 제45조③, 부산고법 2023누20195')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">부부 공동명의 취득</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">배우자 공제</div><div class="amt" style="font-size:50px">6억 원</div></div>
 <div class="tile t-green"><div class="who">공제 기간</div><div class="amt" style="font-size:50px">10년</div></div>
 <div class="tile t-orange"><div class="who">대출 인정</div><div class="amt" style="font-size:50px">지분만큼</div></div>
 <div class="tile t-violet"><div class="who">상환 증빙</div><div class="amt" style="font-size:50px">각자 계좌</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">현금을 대신 냈다면 그 부분은 증여</div>
{FT(5, True, '상증법 제53조1호')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">20억 집 · 대출 10억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">아내 증여세는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>대출도 증여</small><b style="font-size:50px">7,000만</b></div><div class="op">vs</div><div class="bx"><small>공동채무</small><b style="font-size:54px">0원</b></div></div>
<div class="total" style="top:610px"><small>달라지는 증여세</small><b>7,000만 원</b><span>배우자공제 6억 · 신고세액공제 전</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">원리금은<br><b style="color:#e0463c">각자 계좌에서 나눠 내기!</b></div>
{FT(6, True, '상증법 제26조·제56조')}</div>""",
CTA('부부 공동명의로 집을 사신다면,', '<span class="hl">대출 명의</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
