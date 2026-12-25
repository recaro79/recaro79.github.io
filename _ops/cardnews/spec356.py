import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 356
SLUG = 'inheritance-gift-tax-calendar-2027-2028'
CAT = '상속세·증여세'
DATE = '2026-12-25'
TITLE = '상속·증여 계획이 있으시다면, 2027·2028년 달라지는 상속세·증여세 한 장 정리 — 장애인 신탁 10억 원(2027), 가업상속공제·가업승계 개편(2027.7.1.), 자기주식 증여·코인 일괄조회(2027), 저PBR 상장주식 평가(2028)'
DESC = '2026년 12월 22일 공포된 개정 상속세 및 증여세법(법률 제22150호)·조세특례제한법(법률 제22152호)의 상속·증여 관련 개정 사항을 시행 시점별로 모았습니다. 2027년 1월 1일: 장애인 신탁 과세가액 불산입 한도 10억 원, 자기주식 불균등 취득·처분 증여 규정, 가상자산사업자 일괄 조회, 비과세 교육비는 피부양자 교육비로 명확화. 2027년 7월 1일: 가업상속공제(경영 20년 이상, 한도 경영 연수×20억 원, 사후관리 10년)와 가업승계 증여세 과세특례 개편. 2028년 1월 1일: 저PBR 상장주식 평가 특례와 재신고, 물납 특례. 각 항목은 개별 칼럼 링크로 확인. 2026-12-25 공포 법령 기준.'
OGDESC = '상속세 및 증여세법 제18조의2·제39조·제39조의2·제46조·제52조의2·제63조·제67조~제69조·제73조·제83조, 조특법 제30조의6 등(2026.12.22. 공포 개정)'
TAGS = ['상속세', '증여세', '가업상속공제', '장애인신탁', '2027세법개정', '부산세무사']
ALTS = ['상속·증여 세금 달력 (표지)', '상속·증여 세금 달력 (상담 질문)', '상속·증여 세금 달력 (2027년 1월)', '상속·증여 세금 달력 (O·X 퀴즈)', '상속·증여 세금 달력 (계산 예시)', '상속·증여 세금 달력 (2027년 7월·2028년)', '상속·증여 세금 달력 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
지난 글(<a href="/column/355-real-estate-tax-calendar-2027-2028.html">칼럼 355</a>)에서 부동산 세금 달력을 정리해 드렸는데, 이번에는 <b>상속세·증여세</b> 쪽입니다. <b>2026년 12월 22일 공포된 개정 세법</b>의 상속·증여 관련 내용은 <b>2027년 1월 1일</b>, <b>2027년 7월 1일</b>, <b>2028년 1월 1일</b> 세 시점으로 나뉘어 시행됩니다. 증여 시기나 가업 승계 일정을 정하실 때 참고하시도록 한 장에 모았습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2027년 1월 1일</b>: 장애인 신탁 불산입 한도 <b>5억 → 10억 원</b>, 자기주식 불균등 취득·처분 <b>증여 규정</b>, 상속·증여세 조사 때 <b>코인 거래소 일괄 조회</b>.</li><li><b>2027년 7월 1일</b>: <b>가업상속공제·가업승계 증여세 특례</b> 개편 — 경영 20년 이상, 한도 경영 연수 × 20억 원, 사후관리 10년.</li><li><b>2028년 1월 1일</b>: 주가가 순자산가치 80%보다 낮은 대주주 상장주식은 <b>비상장주식처럼 평가</b>(재신고·물납 특례 포함).</li></ol>
<div class="small" style="margin-top:8px">(2026. 12. 22. 공포 상속세 및 증여세법(제22150호)·조세특례제한법(제22152호) 및 각 부칙 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아이들한테 조금씩 증여하고 회사도 물려주려는데, 내년에 바뀌는 게 많다면서요?"</div>

<h2>1. 2027년 1월 1일부터</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>바뀌는 내용</th><th>자세히</th></tr>
<tr><td>장애인 신탁</td><td>자익·타익신탁 합산 평생 한도 <b>5억 → 10억 원</b>(2027년 이후 증여·설정분, 이전 금액과 합산)</td><td><a href="/column/325-disabled-trust-gift-limit-10-billion-2027.html">칼럼 325</a></td></tr>
<tr><td>자기주식 증여</td><td>자기주식 불균등 처분은 증자 규정, 불균등 취득은 감자 규정 준용(취득은 대금지급일이 증여일)</td><td><a href="/column/347-treasury-stock-uneven-gift-tax-2027.html">칼럼 347</a></td></tr>
<tr><td>자기주식 취득 시 주주 과세</td><td>회사가 주주 주식을 사들이면 차익은 <b>배당소득(의제배당)</b></td><td><a href="/column/346-treasury-stock-deemed-dividend-2027.html">칼럼 346</a></td></tr>
<tr><td>코인(가상자산)</td><td>상속·증여세 조사 때 가상자산사업자에 일괄 조회</td><td><a href="/column/349-crypto-inheritance-gift-bulk-inquiry-2027.html">칼럼 349</a></td></tr>
<tr><td>자녀 투자 계좌</td><td>18세 미만 우리아이자립 펀드 전용계좌 신설 — 이자·배당 비과세, 부모 납입 연 200만 원 한도(증여공제와 함께 관리)</td><td><a href="/column/363-children-self-reliance-fund-account-2027.html">칼럼 363</a></td></tr>
<tr><td>비과세 교육비</td><td>"피부양자의 생활비(교육비 포함)"로 조문 명확화</td><td><a href="/column/35-tax-free-living-expenses-gift.html">칼럼 35</a></td></tr>
</table></div>

<h2>2. 2027년 7월 1일부터 · 2028년 1월 1일부터</h2>
<div class="tbl"><table>
<tr><th>시점</th><th>항목</th><th>바뀌는 내용</th><th>자세히</th></tr>
<tr><td rowspan="2">2027. 7. 1.</td><td>가업상속공제</td><td>피상속인 경영 <b>20년 이상</b>, 별표 업종·전문기술 요건, 한도 <b>경영 연수 × 20억 원</b>(50년 이상 1,000억 원), 사후관리 <b>10년</b>(2027. 7. 1. 이후 상속개시분)</td><td><a href="/column/336-family-business-inheritance-deduction-2027-reform.html">칼럼 336</a></td></tr>
<tr><td>가업승계 증여세 특례</td><td>부모 경영 20년 이상, 같은 업종·기술 요건, 한도 경영 연수 × 20억 원, 10억 원 공제·10% 세율은 그대로</td><td><a href="/column/338-family-business-succession-gift-2027-reform.html">칼럼 338</a></td></tr>
<tr><td rowspan="2">2028. 1. 1.</td><td>저PBR 상장주식 평가</td><td>최대주주등의 상장주식 주가가 순자산가치 × 80%보다 낮으면 비상장주식 방식으로 평가, 확정되면 다시 신고</td><td><a href="/column/341-low-pbr-listed-stock-valuation-2028.html">칼럼 341</a></td></tr>
<tr><td>제3자 기업승계</td><td>자녀 아닌 직원·동종업체에 회사를 넘기면 양도세 20% 감면(2028~2030년)</td><td><a href="/column/342-third-party-business-succession-tax-relief-2028.html">칼럼 342</a></td></tr>
</table></div>
<p class="small">※ 가업상속공제 업종(별표), 저PBR 평가 대상자 등 상당수 세부 요건은 시행령으로 정합니다. 이 글을 쓰는 2026년 12월 25일 현재 관련 시행령 개정은 공포되지 않았습니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>장애인 자녀를 위해 이미 신탁으로 <b>5억 원</b>을 불산입받은 부모님이 2027년에 <b>5억 원</b>을 더 신탁하는 경우(증여재산공제는 이미 모두 썼다고 가정),</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년에 추가 신탁</th><th>2027년에 추가 신탁</th></tr>
<tr><td>불산입 한도</td><td>5억 원(이미 소진)</td><td>10억 원(5억 원 남음)</td></tr>
<tr><td>추가 5억 원 증여세 과세표준</td><td>5억 원</td><td>0원</td></tr>
<tr><td>증여세 산출세액</td><td>9,000만 원</td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(과세표준 5억 원: 1,000만 원 + 4억 원 × 20%). 신고세액공제 등은 반영하지 않았습니다. 장애인 신탁은 요건(신탁 기간, 인출 제한 등)을 지켜야 하며 위반하면 증여세가 과세됩니다.</p>

<h2>4. 계획 세우실 때</h2>
<ul class="check">
<li>☐ 증여는 <b>증여일</b>(등기 접수일 등) 기준으로 어느 규정이 적용될지 정해집니다. 해가 바뀌는 시점을 확인하세요.</li>
<li>☐ 가업 승계를 준비 중이라면 <b>2027년 7월 1일 전후</b>로 요건·한도가 크게 달라집니다. 경영 기간 20년 충족 여부를 먼저 보세요.</li>
<li>☐ 상장회사 대주주라면 2028년 이후 상속·증여 시 주식 평가 방법이 바뀔 수 있습니다.</li>
<li>☐ 코인·해외 계좌 등 숨은 재산이 없는지 상속인끼리 미리 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>재산 목록(부동산·주식·예금·코인)</td><td>평가·과세 범위</td></tr>
<tr><td>최근 10년 증여 내역</td><td>합산 과세</td></tr>
<tr><td>회사 재무제표·주주명부(가업)</td><td>가업 요건·주식 평가</td></tr>
<tr><td>가족관계증명서·장애인 증명서</td><td>공제·신탁 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-lilac">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe0f0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">상속·증여 계획이 있다면</div><div class="t">2027·2028<br>상속·증여 세금 달력</div><div class="series">상속세 절세 series 16편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">부모님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">문○○ 님</div><div class="say">증여·가업승계,<br>내년에<br><span class="mk">뭐가 바뀌나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">시행일이<br><span class="hl">세 번</span> 있어요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">달력 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1.부터</div><div class="h1" style="margin-top:8px">이렇게 바뀌어요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">장애인 신탁 한도<br><span style="color:#c0392b">5억 → 10억 원</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">자기주식 불균등 거래<br><span style="color:#1b5fa8">증여 규정 신설</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">코인<br><span style="color:#1f8a57">거래소 일괄 조회</span></div></div>
</div>
{FT(3, True, '상증법 제39조·제52조의2·제83조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">가업상속공제 개편은<br>2027년 1월 1일<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">상속부터다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">2027년 7월 1일</b><br>이후 상속개시분부터예요.</div>
{FT(4, True, '상증법 부칙 제1조·제2조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">장애인 신탁 5억 원 추가 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">증여세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2026년 신탁</small><b style="color:#ff5c8a;font-size:58px">9,000만</b></div><div class="op">→</div><div class="bx"><small>2027년 신탁</small><b style="color:#2fa36b;font-size:58px">0원</b></div></div>
<div class="total" style="top:610px"><small>불산입 한도</small><b>10억 원</b><span>이미 쓴 5억 원과 합산</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">신탁 요건은<br><b style="color:#e0463c">꼭 지켜야 해요</b></div>
{FT(5, True, '상증법 제52조의2, 부칙 제7조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2027.7.1. · 2028.1.1.</div><div class="h1" style="margin-top:8px">이렇게 바뀌어요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">가업상속공제<br><span style="color:#1f8a57">경영 연수 × 20억</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">가업승계 증여 특례<br><span style="color:#1b5fa8">20년 이상 경영</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">저PBR 상장주식<br><span style="color:#c0392b">2028년 평가 특례</span></div></div>
</div>
{FT(6, True, '상증법 제18조의2·제63조, 조특법 제30조의6')}</div>""",
CTA('상속·증여 계획,', '<span class="hl">시행일</span>부터 확인하세요!', '2026.12.25'),
]
