import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 430
SLUG = 'sme-graduation-grace-period-5-years'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '회사가 커져 중소기업 기준을 넘으셨다면 — 세법상 중소기업 유예기간은 이제 5년(상장기업 7년)입니다, 합병·독립성 요건 위반은 유예가 없습니다'
DESC = '중소기업이 규모 확대 등으로 매출액 기준·자산총액 5천억 원 기준 등을 넘어 중소기업에 해당하지 않게 되면, 최초로 그 사유가 발생한 과세연도와 그 다음 5개 과세연도(상장기업은 7개 과세연도)까지 중소기업으로 봅니다(조세특례제한법 시행령 제2조②). 종전 3년에서 늘어난 이 규정은 2024.11.12. 시행일이 속하는 과세연도에 최초로 사유가 발생한 경우부터 적용합니다(부칙 제34992호 제2조). 중소기업 외 기업과의 합병, 독립성 요건 위반, 창업 후 2년 이내 기준 초과는 유예가 없습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 시행령 제2조①②, 부칙(제34992호, 2024.11.12.) 제2조'
TAGS = ['법인세', '중소기업', '유예기간', '조세특례', '중견기업', '부산세무사']
ALTS = ['중소기업 유예기간 (표지)', '중소기업 유예기간 (상담 질문)', '유예기간 연도별 예시 (숫자 타일)', '중소기업 유예 O·X 퀴즈', '유예가 없는 경우 (목록)', '유예기간 계산 예시', '중소기업 유예기간 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
매출이 크게 늘어 "이제 중소기업이 아니라서 세금 혜택이 한꺼번에 없어지는 것 아니냐"고 걱정하시는 사장님들이 계십니다. 세법은 회사가 성장했다고 바로 혜택을 끊지 않고 <b>일정 기간 중소기업으로 봐 주는 유예기간</b>을 둡니다. 이 유예기간이 <b>3년에서 5년(상장기업 7년)</b>으로 늘었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>중소기업이 <b>규모 확대</b>로 매출액 기준이나 자산총액 5천억 원 기준 등을 넘으면, <b>최초로 사유가 생긴 과세연도 + 그 다음 5개 과세연도</b>까지 중소기업으로 봅니다.</li><li>5년이 되는 날이 속하는 과세연도 종료일에 <b>유가증권시장·코스닥 상장</b>이면 <b>7개 과세연도</b>까지 늘어납니다. 2024.11.12. 시행일이 속하는 과세연도에 최초로 사유가 생긴 경우부터 적용합니다.</li><li><b>중소기업 외 기업과 합병</b>, 유예기간 중인 기업과 합병, <b>독립성 요건</b>을 못 갖춘 경우, <b>창업 후 2년 안에</b> 기준을 넘은 경우는 유예가 없습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 시행령 제2조①②, 부칙 제34992호 제2조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10년 넘게 키워 온 제조업 법인이 2026년에 매출이 크게 늘어 중소기업 매출 기준을 넘었습니다. 중소기업 세금 혜택은 언제까지 받을 수 있나요?"</div>

<h2>1. 유예기간은 이렇게 정해져 있습니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th></tr>
<tr><td>유예 대상 사유</td><td>규모 확대 등으로 ① 자산총액 5천억 원 이상, ② 업종별 매출액 기준(「중소기업기본법 시행령」 별표 1) 초과, ③ 관계기업 규정(「중소기업기본법 시행령」 제3조①2호다목)으로 중소기업에 해당하지 않게 된 경우</td></tr>
<tr><td>유예기간</td><td><b>최초로 사유가 발생한 과세연도 + 그 다음 5개 과세연도</b><br>(사유 발생 과세연도 종료일부터 5년이 되는 날이 속하는 과세연도 종료일에 상장기업이면 <b>7개 과세연도</b>)</td></tr>
<tr><td>유예기간 이후</td><td>과세연도마다 중소기업 요건을 다시 판정</td></tr>
<tr><td>적용 시기</td><td>2024.11.12. 시행일이 속하는 과세연도에 <b>최초로</b> 중소기업에 해당하지 않게 된 사유가 생긴 경우부터(그 전에 사유가 생긴 기업은 종전 3년 규정)</td></tr>
</table></div>

<h2>2. 연도로 보면 이렇습니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>중소기업으로 보는 기간</th></tr>
<tr><td>12월 결산 법인, <b>2026년</b>에 매출 기준 최초 초과</td><td>2026년 + 2027~2031년 = <b>2031년까지</b>(6개 과세연도)</td></tr>
<tr><td>같은 법인이 2031.12.31. 현재 코스닥 상장</td><td>2026년 + 2027~2033년 = <b>2033년까지</b></td></tr>
<tr><td>종전 규정(3년)이었다면</td><td>2026년 + 2027~2029년 = 2029년까지</td></tr>
</table></div>
<p class="small">※ 과세연도 수를 센 가상 사례입니다. 유예기간 동안은 조세특례제한법에서 시행령 제2조의 "중소기업"을 요건으로 하는 규정을 판단할 때 중소기업으로 봅니다. 다만 소기업 여부, 업종 등 개별 조문이 따로 정한 요건은 조문마다 확인하셔야 합니다(중소기업 특별세액감면은 <a href="/column/64-sme-special-tax-reduction.html">칼럼 64</a>, 최저한세는 <a href="/column/230-minimum-tax-sme-carryforward.html">칼럼 230</a>).</p>

<h2>3. 유예를 받을 수 없는 경우</h2>
<div class="tbl"><table>
<tr><th>사유(시행령 제2조② 단서)</th><th>결과</th></tr>
<tr><td>1. 「중소기업기본법」상 중소기업 <b>외의 기업과 합병</b></td><td>유예 없음(유예 중이면 그 사유 발생 과세연도부터 중단)</td></tr>
<tr><td>2. <b>유예기간 중인 기업과 합병</b></td><td>유예 없음</td></tr>
<tr><td>3. 공시대상기업집단 소속 등 <b>독립성 요건</b>을 갖추지 못함(관계기업 규정 제외)</td><td>유예 없음</td></tr>
<tr><td>4. <b>창업일이 속하는 과세연도 종료일부터 2년 이내</b> 과세연도 종료일 현재 중소기업기준 초과</td><td>유예 없음</td></tr>
</table></div>
<p class="small">※ 부동산 임대업·소비성서비스업을 주된 사업으로 하게 되는 경우 등은 규모 확대가 아니어서 유예 대상 사유가 아닙니다(시행령 제2조①4호).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>유예는 <b>"최초로"</b> 사유가 생긴 때를 기준으로 합니다. 언제 처음 기준을 넘었는지 연도별 매출·자산을 정리해 두세요.</li>
<li>유예기간 중 <b>합병·계열 편입</b> 계획이 있으면 유예가 중간에 끊길 수 있으니 미리 검토하세요.</li>
<li>유예기간이 끝나면 매년 다시 판정합니다. 중견기업 세액공제율 등으로 바뀌는 항목을 미리 확인해 두세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 최근 연도별 <b>매출액·자산총액</b> 자료(재무제표)</li>
<li>☐ 주주 구성·다른 회사 지분 보유 현황(관계기업·독립성 판단)</li>
<li>☐ 합병·상장 계획 일정</li>
<li>☐ 현재 받고 있는 중소기업 감면·공제 목록</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>최근 5년 재무제표</td><td>최초 기준 초과 연도</td></tr>
<tr><td>주주명부·계열 현황</td><td>독립성·관계기업 요건</td></tr>
<tr><td>세무조정계산서</td><td>적용 중인 감면·공제</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">회사가 커져도 바로 끊기지 않아요</div><div class="t">중소기업 유예<br>3년 → 5년</div><div class="series">법인세 절세 series 30편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">오○○ 대표님</div><div class="say">2026년에 매출이 늘어<br>중소기업 기준을 넘었어요.<br><span class="mk">혜택은 언제까지?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2026년 포함<br><span class="hl">2031년까지</span> 중소기업!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">연도별 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">2026년 최초 초과라면</div><div class="h1" style="margin-top:8px">중소기업으로 보는 기간</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">비상장</div><div class="amt" style="font-size:54px">~2031년</div></div>
 <div class="tile t-blue"><div class="who">상장(코스피·코스닥)</div><div class="amt" style="font-size:54px">~2033년</div></div>
 <div class="tile t-red"><div class="who">종전 3년 규정</div><div class="amt" style="font-size:54px">~2029년</div></div>
 <div class="tile t-green"><div class="who">늘어난 기간</div><div class="amt" style="font-size:54px">+2년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">12월 결산 법인 기준 예시</div>
{FT(3, True, '조특법 시행령 제2조②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">창업 2년 만에<br>매출이 기준을 넘어도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">5년 유예된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 창업 후 2년 이내 초과는<br><b style="font-weight:900">유예기간이 없어요</b></div>
{FT(4, True, '조특법 시행령 제2조②4호')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이럴 땐</div><div class="h1" style="margin-top:8px">유예가 없어요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">중소기업 아닌 회사와<br><span style="color:#c0392b">합병</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">대기업집단 소속 등<br><span style="color:#c0392b">독립성 요건 위반</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">창업 후 2년 안에<br><span style="color:#c0392b">기준 초과</span></div></div>
</div>
{FT(5, True, '조특법 시행령 제2조② 단서')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">유예기간 계산식</div><div class="h1" style="font-size:62px;margin-top:6px">몇 년일까?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>사유 발생 연도</small><b style="font-size:54px">1년</b></div><div class="op">+</div><div class="bx"><small>그다음</small><b style="font-size:54px">5년</b></div></div>
<div class="total" style="top:610px"><small>중소기업으로 보는 기간</small><b>6개 과세연도</b><span>상장기업이면 1 + 7 = 8개 과세연도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">2024.11.12.이 속한<br><b style="color:#e0463c">과세연도 사유부터</b></div>
{FT(6, True, '조특법 시행령 제2조②, 부칙 제34992호')}</div>""",
CTA('중소기업 기준을 넘으셨다면,', '<span class="hl">유예기간</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
