import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 423
SLUG = 'accident-death-settlement-damages-not-inheritance'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '교통사고로 가족을 잃고 받은 형사합의금·손해배상금 — 상속재산이 아니어서 상속세를 매기지 않습니다(돌아가신 분이 든 생명보험금과는 다릅니다)'
DESC = '국세청은 교통사고로 사망한 피상속인의 유족이 가해자 측과 합의해 유족위로금 명목으로 받는 형사합의금은 상속개시일 현재 피상속인에게 귀속되는 재산이 아니어서 상속세 과세대상이 아니라고 회신했습니다(서면-2018-법령해석재산-2398, 2020.3.13.). 정신적·재산상 손해배상 성격의 보상금도 상속세·증여세 과세대상이 아닙니다(재산01254-1978). 다만 피상속인이 보험계약자인 생명보험금은 상속재산으로 보고(상증법 제8조), 피상속인이 생전에 가진 손해배상청구권을 소송 수계해 받는 배상금은 상속재산입니다. 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조제3호·제8조, 국세청 서면-2018-법령해석재산-2398, 재산01254-1978'
TAGS = ['상속세', '형사합의금', '손해배상금', '위자료', '교통사고', '사망보험금', '부산세무사']
ALTS = ['교통사고 형사합의금·손해배상금 상속세 (표지)', '교통사고 형사합의금·손해배상금 상속세 (상담 질문)', '상속재산인 것과 아닌 것 (목록)', '형사합의금 상속세 (O·X 퀴즈)', '잘못 넣었을 때 세금 차이 (계산 예시)', '상속재산에 넣는 경우 (숫자 타일)', '교통사고 형사합의금·손해배상금 상속세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
갑작스러운 사고로 가족을 잃으신 분들께 먼저 깊은 위로의 말씀을 드립니다. 경황이 없는 가운데 상속세 신고를 준비하시다 보면 "가해자 측에서 받은 <b>형사합의금</b>이나 보험사에서 받은 <b>손해배상금</b>도 상속재산에 넣어야 하느냐"는 질문을 자주 받습니다. 국세청 해석에 따르면 이런 돈은 <b>돌아가신 분의 재산이 아니어서 상속세를 매기지 않습니다.</b> 다만 <b>돌아가신 분이 직접 들어 둔 생명보험금</b>은 상속재산으로 보니 꼭 구분하셔야 합니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>유족이 가해자 측과 합의해 <b>유족위로금 명목으로 받는 형사합의금</b>은 상속개시일 현재 피상속인에게 귀속되는 재산이 아니어서 <b>상속세 과세대상이 아닙니다</b>(국세청 서면-2018-법령해석재산-2398).</li><li><b>정신적 또는 재산상 손해배상 성격</b>으로 받는 보상금도 받는 분에게 <b>상속세나 증여세 과세대상이 되지 않습니다</b>(재산01254-1978).</li><li>반대로 <b>돌아가신 분이 보험계약자</b>(또는 실제 보험료 납부자)인 생명보험금, 돌아가신 분이 <b>생전에 이미 갖고 있던 손해배상청구권</b>을 상속인이 소송을 이어받아 받은 배상금은 <b>상속재산</b>입니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조제3호·제8조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"남편이 교통사고로 세상을 떠났습니다. 가해자와 형사합의금 1억 원, 보험사와 손해배상금 3억 원에 합의하게 될 것 같은데, 이 4억 원도 상속세 신고에 넣어야 하나요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2018-법령해석재산-2398<br>(법령해석과-785, 2020.3.13.)</td><td>교통사고로 사망한 피상속인의 유족이 가해자 측과 합의하여 <b>유족위로금 명목으로 받게 될 형사합의금</b>은 상속개시일 현재 피상속인에게 귀속되는 재산으로 볼 수 없어 <b>상속세 과세대상에 해당하지 않음</b>. 가해자 측 보험사로부터 받을 민사상 손해배상금은 기존 해석(재산01254-1978)을 참고하라고 회신</td></tr>
<tr><td>재산01254-1978<br>(1986.6.19.)</td><td>자동차종합보험 가해 차량 보험회사가 사망자 유가족에게 지급하는 보험금에 관한 질의에, <b>정신적 또는 재산상 손해배상의 성격으로 받는 보상금</b>은 수취인에게 <b>상속세나 증여세의 과세대상이 되지 아니한다</b>고 회신</td></tr>
<tr><td>재삼46014-1237<br>(1996.5.17.)</td><td>피상속인이 사고로 사망하여 유족이 받는 <b>위자료 성격의 보상금</b>에는 상속세가 과세되지 않음</td></tr>
<tr><td>서이46013-10659<br>(2001.12.3.)</td><td>교통사고로 사망·상해를 입은 분이나 그 가족이 피해보상으로 받는 사망·상해보상이나 위자료는 <b>소득세 과세대상 소득도 아님</b></td></tr>
</table></div>
<p class="small">※ 상속세 및 증여세법 제2조제3호는 상속재산을 "피상속인에게 귀속되는 모든 재산"으로 정합니다. 사고 뒤 유족이 가해자 측에서 받는 위로금·배상금은 유족 자신의 권리로 받는 돈이라는 것이 위 해석의 취지입니다. 해석은 각 질의의 사실관계를 전제로 한 것이므로, 실제 합의서·판결문의 내용에 따라 판단이 달라질 수 있습니다.</p>

<h2>2. 상속재산에 넣어야 하는 경우도 있습니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>상속재산 여부</th><th>근거</th></tr>
<tr><td>유족이 받은 형사합의금(유족위로금)</td><td><b>아님</b></td><td>서면-2018-법령해석재산-2398</td></tr>
<tr><td>가해자 측 보험사의 정신적·재산상 손해배상금</td><td><b>아님</b></td><td>재산01254-1978</td></tr>
<tr><td><b>돌아가신 분이 보험계약자</b>인 생명보험·손해보험의 사망보험금</td><td><b>상속재산으로 봄</b></td><td>상증법 제8조①</td></tr>
<tr><td>계약자는 다른 사람이지만 <b>돌아가신 분이 실제 보험료를 낸</b> 보험금</td><td><b>상속재산으로 봄</b></td><td>상증법 제8조②</td></tr>
<tr><td>돌아가신 분이 <b>생전에 이미 갖고 있던</b> 손해배상청구권을 상속인이 소송 수계해 받은 배상금</td><td><b>상속재산</b>(소송 진행 상황을 참작한 적정가액으로 평가)</td><td>서면-2018-법령해석재산-0184(2019.6.25.)</td></tr>
</table></div>
<p class="small">※ 돌아가신 분이 든 보험금이 상속재산이 되는 자세한 내용은 <a href="/column/44-deemed-inheritance-insurance-retirement.html">칼럼 44</a>를 참고하세요.</p>

<h2>3. 잘못 넣으면 세금이 이만큼 달라집니다 (가상 사례)</h2>
<p>다른 상속재산이 부동산 <b>12억 원</b>, 배우자와 자녀 2명이 상속하고 배우자가 실제 상속받은 금액이 5억 원 이하(배우자공제 최소 5억 원)라고 가정합니다. 사연의 형사합의금·손해배상금 <b>4억 원</b>을 상속재산에 넣느냐에 따라 비교해 보았습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>바르게 신고(4억 제외)</th><th>잘못 신고(4억 포함)</th></tr>
<tr><td>상속세 과세가액</td><td>12억 원</td><td>16억 원</td></tr>
<tr><td>일괄공제 + 배우자공제</td><td>10억 원</td><td>10억 원</td></tr>
<tr><td>금융재산 상속공제(20%)</td><td>-</td><td>8,000만 원</td></tr>
<tr><td>과세표준</td><td>2억 원</td><td>5억 2,000만 원</td></tr>
<tr><td>산출세액</td><td>3,000만 원</td><td>9,600만 원</td></tr>
<tr><td>신고세액공제 3% 후</td><td><b>2,910만 원</b></td><td><b>9,312만 원</b></td></tr>
</table></div>
<p>낼 필요가 없는 세금을 약 <b>6,402만 원</b> 더 내게 되는 셈입니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 상속세율은 과세표준 1억 원 이하 10%, 5억 원 이하 20%, 10억 원 이하 30%, 30억 원 이하 40%, 30억 원 초과 50%(상증법 제26조), 신고세액공제 3%(제69조), 일괄공제 5억 원(제21조), 배우자공제 최소 5억 원(제19조④), 금융재산 상속공제(제22조)를 적용했습니다. 장례비·채무 등 다른 공제는 없다고 가정했습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>합의서에 <b>누가, 어떤 명목으로</b>(유족 위로금·위자료 등) 받는지 분명히 적어 두시면 나중에 설명하기 쉽습니다.</li>
<li>돌아가신 분이 든 <b>생명보험·상해보험</b>의 사망보험금은 가해자 측 배상금과 다릅니다. 보험증권의 <b>계약자·피보험자·수익자</b>와 실제 보험료를 낸 분을 확인하세요.</li>
<li>돌아가신 분이 <b>생전에 이미 소송</b>을 내셨거나 손해배상을 청구하고 계셨다면, 그 권리는 상속재산이 될 수 있습니다. 판결·조정 내용을 함께 검토해야 합니다.</li>
<li>합의금·배상금이 유족 통장에 들어온 뒤 <b>가족끼리 나누는 방식</b>에 따라 증여 문제가 생기지 않는지도 살펴보세요.</li>
<li>장례비는 상속세에서 공제받을 수 있습니다(<a href="/column/48-funeral-debt-deduction.html">칼럼 48</a>). 영수증을 챙겨 두세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>형사합의서</b>·<b>손해배상 합의서</b>(또는 판결문) 사본</li>
<li>☐ 보험사의 <b>지급 내역서</b>(지급 명목·받는 분)</li>
<li>☐ 돌아가신 분 명의 <b>보험증권</b>(계약자·피보험자·수익자 확인)</li>
<li>☐ 장례비 영수증, 사고 후 치료비 내역</li>
<li>☐ 상속세 계산 전체 흐름은 <a href="/column/280-inheritance-tax-calculation-7-steps.html">칼럼 280(상속세 계산 7단계)</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>합의서·판결문</td><td>지급 명목(위로금·위자료·일실수익 등)과 받는 분</td></tr>
<tr><td>보험증권·보험금 지급 내역</td><td>상증법 제8조 보험금 해당 여부</td></tr>
<tr><td>돌아가신 분의 재산 목록</td><td>상속재산·공제 계산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사고로 가족을 잃고 받은</div><div class="t">형사합의금·배상금<br>상속세 없어요</div><div class="series">상속세 절세 series 23편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 고객님</div><div class="say">가해자 측에서 받은<br>합의금·배상금 4억 원,<br><span class="mk">상속재산인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">유족이 받는 돈이라<br><span class="hl">상속재산이 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">구분법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">상속재산일까?</div><div class="h1" style="margin-top:8px">한눈에 구분</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">X</div><div class="tx">형사합의금(유족위로금)<br><span style="color:#1f8a57">상속재산 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">X</div><div class="tx">가해자 측 손해배상금<br><span style="color:#1f8a57">상속재산 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">O</div><div class="tx">본인이 든 생명보험금<br><span style="color:#c0392b">상속재산으로 봄</span></div></div>
</div>
{FT(3, True, '국세청 서면-2018-법령해석재산-2398, 상증법 제8조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">유족이 받은<br>형사합의금도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">상속세를 낸다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 돌아가신 분에게<br><b style="font-weight:900">귀속되는 재산이 아니에요.</b></div>
{FT(4, True, '상증법 제2조3호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">부동산 12억 + 합의금·배상금 4억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">잘못 넣으면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>바르게 신고</small><b style="font-size:54px">2,910만</b></div><div class="op">vs</div><div class="bx"><small>4억 포함</small><b style="font-size:54px">9,312만</b></div></div>
<div class="total" style="top:610px"><small>안 내도 될 세금</small><b>약 6,402만 원</b><span>일괄·배우자공제 10억, 신고세액공제 3% 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">합의서 명목을<br><b style="color:#e0463c">꼭 확인하세요</b></div>
{FT(5, True, '상증법 제19·21·22·26·69조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이건 상속재산!</div><div class="h1" style="margin-top:8px">넣어야 하는 돈</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">돌아가신 분이 계약자인<br><span style="color:#c0392b">사망보험금</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">보험료를 실제로 낸<br><span style="color:#1b5fa8">다른 명의 보험금</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">생전 소송을 이어받은<br><span style="color:#1f8a57">손해배상금</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">보험증권 계약자부터 확인!</div>
{FT(6, True, '상증법 제8조, 서면-2018-법령해석재산-0184')}</div>""",
CTA('사고 합의금·배상금은', '<span class="hl">상속재산</span>과 구분하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
