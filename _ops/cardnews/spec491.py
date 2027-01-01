import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 491
SERIES = '38'
SLUG = 'spin-off-company-family-business-gift-period-merger-caution'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '회사를 인적분할한 뒤 새 회사 주식을 자녀에게 증여하신다면 — 가업승계 특례의 ‘10년 경영’은 분할 전 회사 기간부터 셉니다, 다만 합병이 끼어 있으면 주의하세요'
DESC = '중소기업이 인적분할해 생긴 분할신설법인의 가업영위기간은 분할 전 분할법인의 가업영위기간 기산일부터 계산해 가업승계 증여세 과세특례(조특법 제30조의6)와 가업상속공제를 적용한다는 것이 국세청 해석입니다(서면-2021-상속증여-5261, 서면-2025-상속증여-0090(2026.11.2.)). 반면 합병한 경우에는 합병법인이 합병 후 사업을 개시한 날부터 판단합니다(재산세과-729). 2027년 7월 1일 증여분부터는 부모 경영 기간 요건이 20년 이상으로 바뀝니다. 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 제30조의6, 국세청 서면-2021-상속증여-5261·서면-2025-상속증여-0090·서면-2026-상속증여-4482·재산세과-729'
TAGS = ['증여세', '가업승계', '인적분할', '증여세과세특례', '가업영위기간', '부산세무사']
ALTS = ['인적분할 후 가업승계 (표지)', '분할한 회사 주식 증여 문의 (상담 질문)', '분할하면 10년 새로 시작 O·X 퀴즈', '분할·합병 기간 계산 (목록)', '핵심 숫자 (숫자 타일)', '특례 세액 예시 (계산 예시)', '가업승계 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
사업부를 나누려고 회사를 <b>인적분할</b>한 뒤, 새로 생긴 회사의 주식을 자녀에게 물려주려는 사장님들이 계십니다. 이때 가장 먼저 걱정되는 것이 <b>“새 회사는 생긴 지 몇 년 안 됐는데, 가업승계 특례의 ‘부모님 10년 경영’ 요건을 채울 수 있을까?”</b>입니다. 국세청 해석을 바탕으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>중소기업이 <b>인적분할</b>해 생긴 회사의 가업영위기간은 <b>분할 전 회사의 기산일부터</b> 셉니다(서면-2021-상속증여-5261, 서면-2025-상속증여-0090).</li><li>반대로 <b>합병</b>한 경우에는 <b>합병 후 사업을 시작한 날부터</b> 다시 셉니다(재산세과-729). 합병 이력이 있으면 기간이 짧아질 수 있습니다.</li><li>2027년 <b>6월 30일</b> 증여분까지는 부모 경영 <b>10년</b>, 7월 1일 증여분부터는 <b>20년</b> 이상이어야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제30조의6 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"2009년에 세운 회사를 2021년에 인적분할해서 제조 부문을 새 회사로 떼어 냈습니다. 새 회사 주식을 아들에게 증여하려는데, 새 회사는 생긴 지 6년밖에 안 돼서 가업승계 특례가 안 되는 건가요?"</div>

<h2>1. 가업승계 증여세 과세특례란</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용 (2027.6.30. 증여분까지)</th></tr>
<tr><td>누가</td><td>18세 이상 거주자가 <b>60세 이상 부모</b>로부터 가업 주식을 증여받고 가업을 승계</td></tr>
<tr><td>어떤 회사</td><td>중소기업 또는 중견기업(직전 3개 사업연도 매출 평균 5천억 원 이상 제외)으로 <b>부모가 10년 이상 계속 경영</b>한 기업</td></tr>
<tr><td>세금</td><td>가업자산상당액 과세가액에서 <b>10억 원 공제</b> 후 <b>10%</b>(과세표준 120억 원 초과분 20%)</td></tr>
<tr><td>한도</td><td>경영 10년 이상 300억 원 · 20년 이상 400억 원 · 30년 이상 600억 원</td></tr>
<tr><td>사후관리</td><td>증여일부터 5년 안에 가업에 종사하지 않거나 휴·폐업, 지분 감소 시 일반 증여세 + 이자상당액</td></tr>
</table></div>
<p class="small">※ 2026.12.22. 개정으로 <b>2027.7.1. 이후 증여분</b>부터는 부모 경영 <b>20년 이상</b>·가업상속공제와 같은 업종 요건, 한도 경영 연수 × 20억 원(50년 이상 1,000억 원), 사후관리 10년으로 바뀝니다. 자세한 내용은 <a href="/column/338-family-business-succession-gift-2027-reform.html">칼럼 338</a>을 참고하세요.</p>

<h2>2. 인적분할과 합병, 기간을 세는 방법이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>상황</th><th>국세청 해석</th><th>가업영위기간</th></tr>
<tr><td><b>인적분할</b>로 새 회사가 생긴 경우</td><td>서면-2021-상속증여-5261 (2022.4.29.)<br>서면-2022-상속증여-3997 (2022.9.29.)<br>서면-2025-상속증여-0090 (2026.11.2.)</td><td>분할 전 분할법인의 <b>가업영위기간 기산일부터</b> 계산 → 증여특례·가업상속공제 적용</td></tr>
<tr><td>10년 넘게 운영한 회사를 다른 회사에 <b>흡수합병</b>한 경우</td><td>재산세과-729 (2010.10.5.)<br>재산세과-723 (2010.10.5.)</td><td>합병법인이 <b>합병 후 사업을 개시한 날부터</b> 판단</td></tr>
<tr><td>흡수합병되었다가 <b>다시 인적분할</b>로 신설된 경우</td><td>서면-2026-상속증여-4482 (2026.12.1.)</td><td>국세청은 위 분할 해석(5261)과 합병 해석(729)을 <b>함께 참고</b>하라고 회신</td></tr>
</table></div>
<p>즉, 분할만 있었다면 새 회사도 옛 회사의 역사를 이어받습니다. 그러나 중간에 <b>합병</b>이 있었다면, 합병 전 기간까지 그대로 인정된다고 단정하기 어렵습니다. 2026.12.1. 해석(4482)도 합병 전 기간을 포함한다고 명시하지 않고 두 해석을 함께 참고하라고만 답했으니, 합병 이력이 있는 회사라면 <b>합병 후 사업개시일부터 세어도 요건을 채우는지</b> 먼저 확인하시는 것이 안전합니다.</p>

<h2>3. 사례로 보면 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>① 분할만 한 경우</th><th>② 중간에 합병한 경우</th></tr>
<tr><td>이력</td><td>2009.3. 아버지가 A사 설립 → 2021.7. 인적분할로 B사 신설</td><td>2009.3. A사 설립 → 2023.1. 2020년 설립된 C사에 흡수합병</td></tr>
<tr><td>증여하는 주식</td><td>B사 주식</td><td>C사 주식</td></tr>
<tr><td>기간 기산일</td><td>A사 기산일(2009.3.)</td><td>합병 후 사업개시일(2023.1.)</td></tr>
<tr><td>2027.3. 증여 시</td><td>약 18년 → <b>10년 요건 충족</b></td><td>약 4년 → <b>10년 요건 미달</b></td></tr>
</table></div>

<h2>4. 특례를 받으면 세금 차이는 (예시)</h2>
<p>①의 경우, 아버지(65세)가 B사 주식(가업자산상당액 <b>50억 원</b>)을 아들 1명에게 증여한다고 가정합니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>산출세액</th></tr>
<tr><td>가업승계 과세특례</td><td>(50억 − 10억) × 10%</td><td><b>4억 원</b></td></tr>
<tr><td>(참고) 일반 증여세</td><td>(50억 − 5천만) × 50% − 누진공제 4억 6천만</td><td>20억 1,500만 원</td></tr>
<tr><td colspan="2">차이</td><td><b>16억 1,500만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(신고세액공제·다른 증여 합산 등 제외). 특례로 증여받은 주식은 나중에 상속이 개시되면 증여 시기와 관계없이 상속세 과세가액에 더해 정산합니다(조특법 제30조의6⑤, 제30조의5 준용). 경영 기간이 18년인 회사는 <b>2027.7.1. 이후</b> 증여하면 20년 요건에 못 미치므로, 특례를 생각하신다면 <b>2027.6.30.까지</b>의 증여를 검토해 보셔야 합니다.</p>

<h2>5. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>해석은 <b>중소기업이 인적분할</b>한 경우입니다. 물적분할, 합병 후 분할처럼 구조가 다르면 기간 계산이 달라질 수 있습니다.</li>
<li>회사 기간만이 아니라 <b>부모님이 최대주주로서 계속 경영</b>했는지, 주된 업종이 유지되었는지도 함께 봅니다.</li>
<li>자녀의 가업 종사·대표이사 취임 등 <b>승계 요건과 사후관리</b>도 지켜야 합니다.</li>
<li>가업승계 특례의 기본은 <a href="/column/22-family-business-succession-gift.html">칼럼 22</a>, 가업상속공제는 <a href="/column/57-family-business-inheritance-deduction.html">칼럼 57</a>을 참고하세요.</li>
</ul>

<h2>6. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 분할 전·후 법인 등기부등본(설립일·분할일·합병일)</li>
<li>☐ 분할계획서·합병계약서</li>
<li>☐ 연도별 주주명부(부모님 지분 변동)</li>
<li>☐ 업종별 매출 내역</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>법인 등기부등본</td><td>가업영위기간 기산일</td></tr>
<tr><td>최근 3년 재무제표</td><td>중소·중견기업 여부, 주식 평가</td></tr>
<tr><td>자녀 재직 증빙</td><td>가업 승계 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#c4e3f2;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">회사를 나눈 뒤 가업승계</div><div class="t">분할한 새 회사도<br>옛 회사 기간부터</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 대표님</div><div class="say">분할로 생긴 회사는<br>6년밖에 안 됐는데<br><span class="mk">가업승계 특례 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">분할 전 회사 기간부터<br><span class="hl">이어서 셉니다</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">인적분할하면<br>경영 기간 10년을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">처음부터</span> 다시 센다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 분할 전 회사의<br><b style="font-weight:900">기산일부터 이어서</b> 셉니다</div>
{FT(3, True, '서면-2025-상속증여-0090')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이력별로 달라요</div><div class="h1" style="margin-top:8px">가업영위기간 세는 법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">인적분할<br>분할 전 회사 기산일부터</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">②</div><div class="tx">흡수합병<br>합병 후 사업개시일부터</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">③</div><div class="tx">합병 뒤 다시 분할<br><span style="color:#2456b3">합병 이력부터 확인</span></div></div>
</div>
{FT(4, True, '서면-2021-상속증여-5261 · 재산세과-729')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">가업승계 증여특례</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">공제</div><div class="amt">10억</div></div>
 <div class="tile t-green"><div class="who">세율</div><div class="amt">10%</div></div>
 <div class="tile t-orange"><div class="who">부모 경영</div><div class="amt">10년</div></div>
 <div class="tile t-violet"><div class="who">27.7.1.부터</div><div class="amt">20년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">120억 원 초과분은 20%예요</div>
{FT(5, True, '조특법 제30조의6')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">주식 50억 원 증여 예시</div><div class="h1" style="font-size:62px;margin-top:6px">특례를 받으면?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>일반 증여세</small><b style="font-size:50px">20.15억</b></div><div class="op">→</div><div class="bx"><small>특례</small><b style="font-size:50px">4억</b></div></div>
<div class="total" style="top:610px"><small>(50억 − 10억) × 10%</small><b>16.15억 원 차이</b><span>산출세액 기준 가상 사례</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">경영 20년 미만이면<br><b style="color:#e0463c">2027.6.30.까지 검토!</b></div>
{FT(6, True, '조특법 제30조의6①')}</div>""",
CTA('회사 분할·합병 후 승계를 생각하신다면,', '<span class="hl">경영 기간</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
