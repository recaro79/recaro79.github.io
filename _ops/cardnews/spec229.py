import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 229
SLUG = 'testamentary-trust-inheritance-tax'
CAT = '상속세'
DATE = '2026-12-04'
TITLE = '부모님이 재산을 신탁(유언대용신탁)해 두셨다면 — 신탁한 재산도 상속재산입니다, 상속세는 그대로이고 수익자도 상속세 납부의무, 생전에 자녀가 받은 몫은 증여세'
DESC = '피상속인이 신탁한 재산은 상속재산으로 봅니다. 유언대용신탁·수익자연속신탁은 세법상 "상속"에 포함되고, 신탁으로 수익권을 받은 사람은 수유자로서 상속세 납부의무가 있습니다. 다만 생전에 수익자가 원본·수익을 받아 증여세가 과세된 부분은 상속재산에서 빠지고, 10년(상속인 아닌 자 5년) 이내라면 사전증여재산으로 합산됩니다. 상속세 및 증여세법 제2조·제3조의2·제9조·제13조·제33조, 같은 법 시행령 제5조·제19조 기준. 2026-12-04 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조·제3조의2·제9조·제13조·제33조, 시행령 제5조·제19조'
TAGS = ['유언대용신탁', '신탁재산', '상속세', '수익자연속신탁', '금융재산상속공제', '부산세무사']
ALTS = ['신탁재산 상속세 (표지)', '신탁재산 상속세 (상담 질문)', '신탁재산 상속세 (O·X 퀴즈)', '신탁재산 상속세 (세 가지 경우)', '신탁재산 상속세 (세금 계산)', '신탁재산 상속세 (확인할 점)', '신탁재산 상속세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
요즘 은행·증권사에서 <b>유언대용신탁</b>을 권유받으셨다는 분이 많습니다. "살아 있는 동안은 내가 이자를 받고, 돌아가시면 정해 둔 자녀에게 넘어가니 유언장보다 편하다"는 설명이지요. 그러면서 종종 이런 질문을 받습니다. <b>"신탁해 두면 상속재산이 아니니 상속세도 줄어드는 것 아닌가요?"</b> 결론부터 말씀드리면 <b>그렇지 않습니다.</b> 오늘은 신탁한 재산이 세법에서 어떻게 다뤄지는지 쉽게 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부모님(피상속인)이 <b>신탁한 재산은 상속재산</b>으로 봅니다. 유언대용신탁·수익자연속신탁도 세법상 <b>"상속"</b>에 포함됩니다.</li><li>신탁으로 수익권을 받은 사람은 <b>수유자</b>로서, 받은 재산 비율만큼 <b>상속세 납부의무</b>가 있습니다(상속인과 연대).</li><li>다만 <b>생전에 자녀 등 수익자가 원본·수익을 받아 증여세가 과세된 부분</b>은 상속재산에서 빠지고, 대신 10년(상속인 아닌 사람은 5년) 안이면 사전증여재산으로 <b>합산</b>됩니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조·제3조의2·제9조·제13조·제33조, 같은 법 시행령 제5조·제19조 / 2026-12-04 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 예금 6억 원을 유언대용신탁으로 해 두셨는데, 이 돈도 상속세에 들어가나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>최○○ 님(가칭)의 아버지는 올해 돌아가셨습니다. 어머니는 먼저 돌아가셨고 상속인은 자녀 두 명입니다. 아버지는 생전에 <b>예금 6억 원</b>을 은행에 <b>유언대용신탁</b>(금전신탁)으로 맡기시고, 살아 계신 동안은 본인이 이자를 받다가 돌아가시면 장남이 원금을 받도록 정해 두셨습니다. 이 밖에 <b>시가 9억 원 아파트</b>가 있습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 신탁한 재산, 세법은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>경우</th><th>세법상 처리</th><th>근거</th></tr>
<tr><td>부모님이 <b>신탁한 재산</b></td><td><b>상속재산</b>으로 봅니다</td><td>법 제9조제1항 본문</td></tr>
<tr><td>유언대용신탁·수익자연속신탁</td><td>세법상 <b>"상속"</b>에 포함, 수익권을 받은 사람은 <b>수유자</b></td><td>법 제2조제1호·제5호</td></tr>
<tr><td>생전에 다른 사람(자녀 등)이 수익자로서 원본·수익을 받은 부분</td><td>그 사람의 <b>증여재산</b> → 상속재산에서 제외</td><td>법 제9조제1항 단서, 제33조</td></tr>
<tr><td>부모님이 <b>남이 맡긴 신탁의 수익자</b>였던 경우</td><td>그 이익에 상당하는 가액을 상속재산에 포함</td><td>법 제9조제2항</td></tr>
<tr><td>수익자연속신탁에서 앞 수익자가 사망해 다음 사람이 수익권을 받는 경우</td><td>다음 사람이 받은 수익권 가액을 <b>사망한 수익자의 상속재산</b>에 포함</td><td>법 제9조제3항</td></tr>
</table></div>
<p>즉, 신탁은 <b>누구에게 언제 넘길지 정하는 방법</b>일 뿐 상속세를 피하는 수단은 아닙니다. 생전에 이익을 다른 사람이 받는지는 원본 또는 수익이 실제로 타인에게 지급되는 때를 기준으로 판단합니다(시행령 제5조). 신탁 수익권의 증여세는 <a href="/column/134-trust-benefit-gift-tax.html">칼럼 134</a>에서 자세히 다뤘습니다.</p>

<h2>2. 신탁으로 받은 사람도 상속세를 냅니다</h2>
<p>상속세는 상속인뿐 아니라 <b>수유자</b>도 각자 받았거나 받을 재산 비율로 낼 의무가 있고, 각자 받은 재산을 한도로 <b>연대</b>해서 납부할 의무를 집니다(법 제3조의2제1항·제3항). 유언대용신탁으로 수익권을 받은 장남도 그 몫만큼 상속세를 부담하는 것입니다.</p>

<h2>3. 최○○ 님 사례 — 신탁했든 안 했든 상속세는 같습니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>아파트(시가)</td><td>900,000,000</td></tr>
<tr><td>유언대용신탁(금전신탁) 원금</td><td>600,000,000</td></tr>
<tr><td>상속세 과세가액</td><td>1,500,000,000</td></tr>
<tr><td>일괄공제</td><td>△500,000,000</td></tr>
<tr><td>금융재산 상속공제(6억 원 × 20%)</td><td>△120,000,000</td></tr>
<tr><td>과세표준</td><td>880,000,000</td></tr>
<tr><td>산출세액(8.8억 원 × 30% − 6천만 원)</td><td>204,000,000</td></tr>
<tr><td>신고세액공제 3%</td><td>△6,120,000</td></tr>
<tr><td>납부할 상속세</td><td><b>197,880,000</b></td></tr>
</table></div>
<p>예금을 신탁하지 않고 그대로 두셨더라도 상속세는 똑같이 <b>1억 9,788만 원</b>입니다. 금전신탁재산은 금융재산 상속공제 대상인 금융재산에 들어갑니다(시행령 제19조제1항).</p>
<p class="small">※ python으로 계산·검산했습니다. 공과금·장례비용·채무, 사전증여재산은 없고 기한 안에 신고한다고 가정했습니다. 상속인별 납부 분담액과 지방세는 반영하지 않았습니다.</p>

<h2>4. 생전에 자녀를 수익자로 정해 두셨다면</h2>
<p>만약 아버지가 생전에 신탁을 하면서 <b>원금이나 이자를 자녀가 받도록</b> 정해 두셨고 실제로 자녀가 받았다면, 그 부분은 자녀의 <b>증여</b>입니다(법 제33조제1항). 이 경우 증여세를 신고·납부해야 하고, 돌아가신 날로부터 <b>10년 이내</b>(상속인이 아닌 손자녀 등은 <b>5년 이내</b>)의 증여였다면 상속세 과세가액에 다시 더해집니다(법 제13조제1항). 이미 낸 증여세는 상속세에서 공제되지만, 세율 구간이 올라가 전체 세금이 늘 수 있습니다.</p>

<h2>5. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 부모님 명의의 <b>신탁 계약</b>(은행·증권사·신탁회사)이 있는지 상속인 금융거래조회 결과로 확인했다.</li>
<li>☐ 신탁의 종류(<b>금전신탁</b>인지, 부동산 등 다른 재산 신탁인지)와 수익자를 계약서로 확인했다.</li>
<li>☐ 생전에 자녀 등이 원금·이자를 받은 적이 있다면 <b>증여세 신고</b> 여부를 확인했다.</li>
<li>☐ 신탁재산도 넣어 상속세 신고서와 상속인·수유자별 분담액을 정리했다.</li>
<li>☐ 상속세 신고기한(상속개시일이 속한 달의 말일부터 6개월)을 확인했다.</li>
</ul>
<p>신탁은 재산을 원하는 분께 안전하게 넘기는 좋은 방법이지만, 세금은 따로 따져 보셔야 합니다. 신탁을 계획하시거나 신탁재산이 있는 상속을 맞으셨다면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>신탁계약서, 신탁 잔고·거래내역</td><td>신탁 종류·수익자·원금</td></tr>
<tr><td>상속인 금융거래조회 결과</td><td>빠진 금융재산·신탁 여부</td></tr>
<tr><td>가족관계증명서</td><td>상속인·수유자 확인</td></tr>
<tr><td>최근 10년 증여세 신고서</td><td>사전증여 합산</td></tr>
<tr><td>부동산 등기사항증명서·시세 자료</td><td>그 밖의 상속재산 평가</td></tr>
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
<div class="cv-txt"><div class="kick">부모님이 유언대용신탁을 해 두셨다면</div><div class="t">신탁한 재산도<br>상속재산입니다</div><div class="series">상속세 절세 series 10편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">상속인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">최○○ 님</div><div class="say">신탁한 예금은<br><span class="mk">상속세</span>에서<br>빠지나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">아니요,<br><span class="hl">상속재산</span>이에요!</div></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">퀴즈로 확인 →</div>
{FT(2, False)}</div>''',
# 3 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">신탁으로 받은 사람은<br>상속인이 아니라서<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">상속세를 안 낸다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 수익권을 받은 사람은 <b style="font-weight:900">수유자</b>로<br>받은 비율만큼 상속세를 내요.</div>
{FT(3, True, '상증법 제2조·제3조의2')}</div>''',
# 4 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">신탁재산, 세법은 이렇게</div><div class="h1" style="margin-top:8px">세 가지 경우</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">부모님이 신탁<br><span style="color:#1b5fa8">→ 상속재산</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">생전에 자녀가 받음<br><span style="color:#c0392b">→ 증여세</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">10년 안 증여분<br><span style="color:#1f8a57">→ 상속에 합산</span></div></div>
</div>
{FT(4, True, '상증법 제9조·제13조·제33조')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">아파트 9억 + 신탁 예금 6억 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">상속세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>신탁 안 하면</small><b style="color:#ff5c8a">1.98억</b></div><div class="op">=</div><div class="bx"><small>신탁하면</small><b style="color:#ff5c8a">1.98억</b></div></div>
<div class="total" style="top:610px"><small>납부할 상속세 (자녀 2명)</small><b>1억 9,788만</b><span>일괄공제 5억 · 금융재산공제 1.2억</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">가정</b><br>· 채무·장례비·사전증여 없음<br>· 기한 내 신고(3% 공제)</div>
{FT(5, True, '상증법 제9조·제22조')}</div>''',
# 6 확인
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">상속세 신고 전에 확인!</div><div class="h1" style="margin-top:8px">체크 포인트</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">신탁 계약<br><span style="color:#1f8a57">빠짐없이 조회</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">생전 수령분<br><span style="color:#1b5fa8">증여세 신고 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">수익자도<br><span style="color:#c0392b">상속세 분담</span></div></div>
</div>
{FT(6, True, '상증법 제3조의2·제9조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '신탁 계약 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금</span> 확인!').replace('2026.11.27 현행', '2026.12.04 현행'),
]
