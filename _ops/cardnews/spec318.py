import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 318
SLUG = 'give-up-simplified-vat-taxpayer'
CAT = '부가가치세'
DATE = '2026-12-11'
TITLE = '간이과세자인데 일반과세자로 바꾸고 싶으시다면 — 간이과세 포기신고, 적용받으려는 달의 전달 말일까지(2027년 1월부터면 12월 31일까지), 간이과세자는 매입세액 환급이 없어 상가 분양·큰 설비 투자 땐 유리할 수 있음, 3년간 복귀 제한과 재적용 특례'
DESC = '간이과세자는 매입 세금계산서 공급대가의 0.5%만 공제받고 공제액이 납부세액을 넘어도 환급받지 못합니다(부가가치세법 제63조③⑥). 큰 매입이 예정돼 환급이 필요하면 간이과세 포기신고로 일반과세자가 될 수 있고, 적용받으려는 달의 전달 마지막 날까지 신고합니다(제70조①). 포기하면 3년이 되는 날이 속하는 과세기간까지 간이과세로 돌아갈 수 없지만, 포기 당시 영수증 발급 대상이었고 직전 연도 공급대가가 4,800만 원 이상 1억 400만 원 미만이면 다시 적용받을 수 있습니다(제70조④⑤, 시행령 제116조). 2026-12-11 현행 법령 기준.'
OGDESC = '부가가치세법 제36조①2호·제63조③⑥·제70조, 시행령 제116조'
TAGS = ['간이과세포기', '일반과세자', '부가세환급', '상가분양', '부가가치세', '부산세무사']
ALTS = ['간이과세 포기 (표지)', '간이과세 포기 (상담 질문)', '간이과세 포기 (언제 유리한가)', '간이과세 포기 (O·X 퀴즈)', '간이과세 포기 (계산)', '간이과세 포기 (신고 기한)', '간이과세 포기 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
간이과세자는 세금이 적어 좋지만, <b>환급이 안 된다</b>는 점은 잘 모르시는 경우가 많습니다. 내년에 가게 인테리어를 크게 하거나, 상가를 분양받아 임대를 시작하려는 분이 간이과세자로 있으면 <b>수천만 원의 매입 부가세를 돌려받지 못할 수</b> 있습니다. 이럴 때 쓰는 방법이 <b>간이과세 포기신고</b>입니다. 연말에 특히 많이 여쭤보시는 내용이라 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>간이과세자는 매입 세금계산서 공급대가의 <b>0.5%</b>만 공제되고, 공제가 납부세액보다 많아도 <b>환급되지 않습니다</b>.</li><li>일반과세자가 되려면 <b>적용받으려는 달의 전달 마지막 날까지</b> 간이과세 포기신고를 합니다(2027년 1월부터라면 <b>2026년 12월 31일까지</b>). 새로 사업자등록할 때도 포기할 수 있습니다.</li><li>포기하면 <b>3년이 되는 날이 속하는 과세기간까지</b> 간이과세로 돌아갈 수 없습니다. 다만 요건을 갖추면 그 전에도 <b>재적용 신고</b>가 가능합니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제63조③⑥·제70조, 같은 법 시행령 제116조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"간이과세자로 작은 임대업을 하고 있는데, 내년 초에 상가를 하나 더 분양받습니다. 건물분 부가세 3천만 원은 돌려받을 수 있나요?"</div>

<h2>1. 간이과세자는 왜 환급이 안 되나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>일반과세자</th><th>간이과세자</th></tr>
<tr><td>납부세액</td><td>매출세액 − 매입세액</td><td>공급대가 × 업종별 부가가치율 × 10%</td></tr>
<tr><td>매입 공제</td><td>매입세액 <b>전액</b>(공제 대상분)</td><td>매입 공급대가의 <b>0.5%</b>(제63조③)</td></tr>
<tr><td>환급</td><td>매입세액이 더 많으면 <b>환급</b></td><td>공제액이 납부세액을 넘어도 <b>없는 것으로 봄</b>(제63조⑥)</td></tr>
</table></div>

<h2>2. 얼마나 차이가 날까요 — 계산 예시</h2>
<p>상가 건물분 공급가액 3억 원(부가세 3천만 원, 공급대가 3억 3천만 원)을 분양받는다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>돌려받는 금액(원)</th></tr>
<tr><td>일반과세자</td><td>매입세액 3천만 원 공제 → 매출세액보다 많으면 환급</td><td><b>최대 30,000,000</b></td></tr>
<tr><td>간이과세자</td><td>3억 3천만 원 × 0.5% = 165만 원을 납부세액에서 공제(남는 금액은 소멸)</td><td><b>0</b> (환급 없음)</td></tr>
</table></div>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례이며 python으로 계산·검산했습니다. 상가 분양 부가세 환급 절차는 <a href="/column/243-commercial-unit-purchase-vat-refund.html">칼럼 243</a>을, 간이과세자 기준은 <a href="/column/148-simplified-vat-taxpayer-2026.html">칼럼 148</a>을 참고하세요.</p>

<h2>3. 포기신고, 언제·어떻게 하나요</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>신고 기한·방법</th><th>근거</th></tr>
<tr><td>이미 간이과세자인 경우</td><td>일반과세자로 적용받으려는 <b>달의 전달 마지막 날까지</b> 간이과세포기신고서 제출(홈택스 가능)</td><td>제70조①, 시행령 제116조①</td></tr>
<tr><td>새로 사업을 시작하는 경우</td><td><b>사업자등록 신청할 때</b> 함께 포기신고</td><td>제70조②</td></tr>
<tr><td>간이과세 복귀 제한</td><td>일반과세 적용 달(신규는 사업 개시 달)의 1일부터 <b>3년이 되는 날이 속하는 과세기간까지</b> 간이과세 적용 불가</td><td>제70조③</td></tr>
<tr><td>재적용 특례</td><td>포기 당시 <b>영수증 발급 대상</b> 간이과세자(직전 연도 공급대가 4,800만 원 미만 또는 신규)였고, 직전 연도 공급대가가 <b>4,800만 원 이상 1억 400만 원 미만</b>이면 3년 전이라도 과세기간 개시 <b>10일 전까지</b> 재적용 신고 가능</td><td>제70조④⑤, 시행령 제116조③④</td></tr>
</table></div>

<h2>4. 포기 전에 꼭 따져 보세요</h2>
<ul class="check">
<li>☐ 환급받을 <b>매입 부가세(시설·인테리어·분양)</b>가 얼마인지 계산했다.</li>
<li>☐ 일반과세자가 되면 앞으로 <b>매출 세금이 늘어나는 금액</b>과 비교했다.</li>
<li>☐ 연 매출이 4,800만 원 미만이라 <b>납부면제</b>를 받고 있었는지 확인했다(일반과세자는 면제 없음).</li>
<li>☐ <b>3년 동안</b> 일반과세자로 남는 것을 감안했다(재적용 특례 해당 여부 포함).</li>
<li>☐ 신고 기한(<b>적용받을 달의 전달 말일</b>)을 놓치지 않도록 일정을 잡았다.</li>
</ul>
<p>환급 금액만 보고 포기하면 이후 3년 동안 세금이 더 나올 수도 있습니다. 매출·매입 계획을 함께 놓고 계산해 드리겠습니다.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증·최근 부가세 신고서</td><td>간이과세 여부, 연 공급대가</td></tr>
<tr><td>분양계약서·인테리어·설비 견적서</td><td>예상 매입세액</td></tr>
<tr><td>향후 1~3년 매출 예상</td><td>일반과세 전환 후 세부담 비교</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-pink">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff0c8;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">간이과세자 사장님</div><div class="t">환급 받으려면<br>간이과세 포기</div><div class="series">부가세·기타 series 26편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">이○○ 사장님</div><div class="say">상가 분양 부가세<br>3천만 원,<br><span class="mk">돌려받나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">간이과세자는<br><span class="hl">환급이 없어요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">언제 유리할까 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 때 검토하세요</div><div class="h1" style="margin-top:8px">포기가 유리할 때</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">상가 분양<br><span style="color:#1f8a57">건물분 부가세 환급</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">큰 인테리어·설비<br><span style="color:#1b5fa8">매입세액이 클 때</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사업 초기<br><span style="color:#c0392b">매입이 매출보다 클 때</span></div></div>
</div>
{FT(3, True, '부가가치세법 제63조③⑥·제70조')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">간이과세를 포기해도<br>다음 해에 바로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">되돌릴 수 있다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 원칙은 <b style="font-weight:900">3년간</b> 복귀 불가,<br>요건 맞으면 재적용 신고 가능해요.</div>
{FT(4, True, '부가가치세법 제70조③④')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">상가 건물분 부가세 3천만 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">돌려받는 금액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>간이과세자</small><b style="color:#ff5c8a;font-size:60px">0원</b></div><div class="op">→</div><div class="bx"><small>일반과세자</small><b style="color:#2fa36b;font-size:60px">3천만</b></div></div>
<div class="total" style="top:610px"><small>간이는 0.5% 공제만</small><b>남는 공제는 소멸</b><span>3억 3천만 원 × 0.5% = 165만 원</span></div>
<img class="ch" src="ch/smile-piggy.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">일반과세자는</b><br>매입세액 전액 공제<br>남으면 환급</div>
{FT(5, True, '부가가치세법 제63조③⑥')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">기한을 꼭 지키세요</div><div class="h1" style="margin-top:8px">포기신고 기한</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">적용받을 달의<br><span style="color:#1f8a57">전달 마지막 날까지</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">2027년 1월부터면<br><span style="color:#1b5fa8">2026.12.31.까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">새로 시작하면<br><span style="color:#c0392b">사업자등록 때 함께</span></div></div>
</div>
{FT(6, True, '부가가치세법 제70조①②')}</div>''',
CTA('포기신고 전에', '<span class="hl">3년 세금</span> 비교!'),
]
