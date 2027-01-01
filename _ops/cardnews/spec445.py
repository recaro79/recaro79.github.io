import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 445
SLUG = 'forced-share-cash-return-gift-tax-reduction-original-value'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '증여받은 부동산 때문에 유류분을 현금으로 돌려주셨다면 — 증여세에서 빼 주는 금액은 돌려준 현금 전액이 아니라 "증여 당시 가액"에 해당하는 부분입니다(조세심판원 2026년 결정)'
DESC = '증여받은 부동산에 대해 유류분 반환 판결로 현금을 돌려준 경우, 증여세 경정 시 차감할 금액은 실제 반환한 금액이 아니라 증여 당시 가액(원본 가액)을 기준으로 산정합니다. 처분청이 반환금액에 "당초 증여재산가액 ÷ 변론종결 시 감정가액" 비율을 곱해 차감액을 산정한 것은 잘못이 없다고 본 사례입니다(조심 2026중0074, 2026.4.1., 기각). 유류분 권리자가 받는 금액 중 상속개시 당시 가액은 상속세, 초과 가치상승분은 양도소득세 대상입니다(조심 2013서1483, 조심 2018중4705 참고). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제31조·제60조, 국세기본법 제45조의2②, 조세심판원 조심 2026중0074(2026.4.1.)'
TAGS = ['증여세', '유류분', '경정청구', '현금반환', '조세심판원', '부산세무사']
ALTS = ['유류분 현금 반환 증여세 (표지)', '유류분 현금 반환 (상담 질문)', '심판원 판단 요지 (목록)', '유류분 현금 반환 O·X 퀴즈', '빼 주는 금액 계산 (숫자 타일)', '유류분 현금 반환 증여세 예시 (계산 예시)', '유류분 현금 반환 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님(또는 조부모님)께 부동산을 증여받고 증여세를 냈는데, 돌아가신 뒤 다른 상속인이 <b>유류분 반환 소송</b>을 내서 판결에 따라 <b>현금</b>으로 돌려주는 경우가 있습니다. 이때 "돌려준 만큼 증여세를 돌려받을 수 있느냐"는 질문을 받습니다. 돌려받을 수는 있지만, <b>돌려준 현금 전액</b>만큼 줄어드는 것은 아니라는 조세심판원 결정(2026.4.1.)이 있어 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>유류분으로 돌려준 부분은 당초 증여가 소급해 효력을 잃으므로 <b>증여세를 고쳐(경정) 돌려받을 수 있습니다</b>.</li><li>다만 빼 주는 금액은 <b>증여 당시 가액</b> 기준입니다. 반환금이 판결 때 감정가(오른 값)로 정해졌다면 <b>반환금 × (당초 증여가액 ÷ 판결 감정가액)</b>만큼만 빠질 수 있습니다(조심 2026중0074).</li><li>판결로 다르게 확정되면 그 사실을 <b>안 날부터 3개월 안</b>에 경정청구할 수 있는 규정이 있으니 판결 확정 즉시 챙기세요(국세기본법 제45조의2②1호).</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제31조·제60조, 국세기본법 제45조의2② / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2020년에 할아버지께 건물을 증여받아 증여세를 냈습니다. 할아버지가 돌아가신 뒤 작은아버지가 유류분 소송을 해서, 판결대로 현금을 드렸어요. 드린 돈만큼 증여세를 전부 돌려받을 수 있나요?"</div>

<h2>1. 조세심판원 결정 (조심 2026중0074, 2026.4.1.)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>사실관계</td><td>2020.10. 조부에게 부동산 지분을 증여받아 신고 → 2022.8. 조부 사망 → 숙부가 유류분 반환 소송 → 2025.4. 현금 반환 판결 확정 → 2025.7. 반환금 <b>전액</b>을 증여재산가액에서 빼 달라고 경정청구</td></tr>
<tr><td>세무서</td><td>반환금에 증여 후 <b>시가 상승분</b>이 들어 있다고 보아, 반환금 × (당초 증여재산가액 ÷ 변론종결 시 감정가액)만 차감하고 나머지는 거부</td></tr>
<tr><td>심판원 판단</td><td>유류분 반환은 상속인 간 재산배분을 소급해 조정하는 절차이므로 차감할 가액도 <b>당초 과세의 기초가 된 증여 당시 가액(원본 가액)</b>을 기준으로 함이 타당 → <b>기각</b></td></tr>
<tr><td>함께 든 근거</td><td>유류분 권리자가 받는 금액 중 <b>상속개시 당시 가액</b>은 상속세, 이를 넘는 <b>가치 상승분</b>은 양도소득세 대상(조심 2013서1483, 조심 2018중4705 참고)</td></tr>
</table></div>
<p class="small">※ 같은 판결을 받은 형은 다른 세무서에서 전액 차감을 받았다는 주장도 있었지만, 심판원은 위 기준에 따라 판단했습니다. 개별 사실관계에 따라 결론이 달라질 수 있습니다.</p>

<h2>2. 가상 사례로 계산해 보면</h2>
<p>성년 자녀가 부모님께 건물을 증여받아 <b>4억 원</b>(증여 당시 평가액)으로 신고했고, 유류분 소송에서 건물 가치가 <b>8억 원</b>으로 감정되어 <b>2억 원</b>을 현금으로 돌려준 경우입니다(증여재산공제 5천만 원만 있다고 가정).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>증여재산가액</th><th>과세표준</th><th>산출세액</th></tr>
<tr><td>당초 신고</td><td>4억 원</td><td>3억 5천만 원</td><td>6,000만 원</td></tr>
<tr><td>반환금 <b>전액</b> 차감(청구 주장 방식)</td><td>2억 원</td><td>1억 5천만 원</td><td>2,000만 원</td></tr>
<tr><td><b>증여 당시 가액</b> 기준 차감<br>(2억 × 4억/8억 = 1억)</td><td>3억 원</td><td>2억 5천만 원</td><td><b>4,000만 원</b></td></tr>
</table></div>
<p>이 사례에서 돌려받을 수 있는 산출세액은 전액 차감 방식이면 4,000만 원이지만, 심판원 기준으로는 <b>2,000만 원</b>입니다.</p>
<p class="small">※ 가상 사례이며 신고세액공제·가산세·지방세(취득세)는 반영하지 않았습니다. 세율은 상증법 제26조(1억 이하 10%, 5억 이하 20% − 1천만 원) 기준입니다.</p>

<h2>3. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>판결문에서 반환금이 <b>어느 시점의 감정가</b>로 계산됐는지 확인하세요. 차감액 계산의 출발점입니다.</li>
<li>현금으로 받은 유류분 권리자 쪽은 상속세, 가치 상승분은 양도소득세 문제가 생길 수 있습니다(<a href="/column/173-forced-share-return-tax.html">칼럼 173</a>).</li>
<li>취득세도 따로 경정청구를 검토하셔야 합니다(지방세는 관할 시·군·구청).</li>
<li>나중에 그 부동산을 파실 때 취득가액을 어떻게 볼지도 함께 정리해 두시는 것이 좋습니다.</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 당초 <b>증여세 신고서</b>와 평가 근거(기준시가·감정평가서)</li>
<li>☐ 유류분 <b>판결문·확정증명원</b>(감정평가 기준일·변론종결일)</li>
<li>☐ 현금 <b>반환 이체 내역</b></li>
<li>☐ 취득세 신고·납부 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증여세 신고서</td><td>당초 증여재산가액</td></tr>
<tr><td>판결문</td><td>반환금 산정 감정가·기준일</td></tr>
<tr><td>확정일·이체 내역</td><td>경정청구 기한</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">유류분을 현금으로 돌려줬다면</div><div class="t">증여세는<br>증여 당시 값만큼</div><div class="series">증여세 절세 series 28편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">증여받은 건물 때문에<br>유류분 2억을 현금으로 줬어요.<br><span class="mk">증여세 다 돌려받나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">증여 당시 값에<br><span class="hl">해당하는 만큼</span>이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">심판원 판단 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">조세심판원 2026.4.1.</div><div class="h1" style="margin-top:8px">이렇게 봤어요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">돌려준 부분은<br><span style="color:#1f8a57">증여세 경정 가능</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">빼 주는 기준은<br><span style="color:#1b5fa8">증여 당시 가액</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">오른 값(시가 상승분)은<br><span style="color:#c0392b">차감 안 됨</span></div></div>
</div>
{FT(3, True, '조세심판원 조심 2026중0074')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">판결대로 현금 2억을<br>돌려주면 증여재산에서<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">2억이 그대로 빠진다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 증여 후 오른 값은 빼고<br><b style="font-weight:900">증여 당시 가액만큼</b> 빠져요</div>
{FT(4, True, '조세심판원 조심 2026중0074')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">빼 주는 금액 계산 (가상)</div><div class="h1" style="margin-top:8px">반환금 × 비율</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">현금 반환금</div><div class="amt" style="font-size:54px">2억</div></div>
 <div class="tile t-blue"><div class="who">당초 증여가액</div><div class="amt" style="font-size:54px">4억</div></div>
 <div class="tile t-red"><div class="who">판결 감정가</div><div class="amt" style="font-size:54px">8억</div></div>
 <div class="tile t-green"><div class="who">빼 주는 금액</div><div class="amt" style="font-size:54px">1억</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">2억 × 4억 ÷ 8억 = 1억 원</div>
{FT(5, True, '조세심판원 조심 2026중0074')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">성년 자녀, 증여 4억, 공제 5천만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>당초 신고</small><b style="font-size:50px">6,000만</b></div><div class="op">→</div><div class="bx"><small>경정 후</small><b style="font-size:50px">4,000만</b></div></div>
<div class="total" style="top:610px"><small>돌려받는 산출세액</small><b>2,000만 원</b><span>전액 차감이면 4,000만 원이었을 금액</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">판결 확정을 안 날부터<br><b style="color:#e0463c">3개월 안 경정청구</b></div>
{FT(6, True, '상증법 제26조, 국세기본법 제45조의2②')}</div>""",
CTA('유류분을 돌려주셨다면,', '<span class="hl">증여세 경정청구</span>부터 챙기세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
