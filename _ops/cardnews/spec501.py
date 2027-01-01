import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 501
SERIES = '38'
SLUG = 'in-house-welfare-fund-contribution-fully-deductible-treasury-stock'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '회사가 사내근로복지기금에 돈이나 자기주식을 내놓으면 — 기부금 한도 없이 전액 비용(손금)으로 인정됩니다'
DESC = '내국법인이 설립한 근로복지기본법 제50조의 사내근로복지기금에 출연하는 금품은 법인세법 시행령 제19조 제22호에 따라 손비에 해당하고, 기획재정부는 이를 전액 손금에 산입한다고 해석했습니다(법인세제과-3, 2024.1.2.). 국세청은 회사가 보유한 자기주식을 사내근로복지기금에 출연하는 경우에도 손비로 계상할 수 있다고 회신했습니다(서면-2023-법인-3811, 2024.1.31.). 공동근로복지기금과 협력중소기업의 기금에 내는 출연금도 같은 호에 들어 있습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '법인세법 제19조, 시행령 제19조 제22호, 기획재정부 법인세제과-3, 국세청 서면-2023-법인-3811·2453, 서면-2023-법규법인-2092'
TAGS = ['법인세', '사내근로복지기금', '손금', '자기주식', '복리후생', '부산세무사']
ALTS = ['사내근로복지기금 출연 (표지)', '기금 출연 문의 (상담 질문)', '기부금 한도 적용 O·X 퀴즈', '손비가 되는 기금 (목록)', '핵심 포인트 (숫자 타일)', '절세 효과 예시 (계산 예시)', '법인세 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
직원 복지를 위해 <b>사내근로복지기금</b>을 만들고 회사 이익 일부를 출연하는 회사가 늘고 있습니다. 출연금이 <b>기부금</b>처럼 한도가 있는지, 회사가 가진 <b>자기주식</b>을 내놓아도 되는지 궁금해하시는 대표님이 많습니다. 기획재정부와 국세청의 답은 <b>전액 손금</b>입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>회사가 설립한 <b>사내근로복지기금</b>에 출연하는 금품은 법인세법상 <b>손비</b>입니다(시행령 제19조 제22호).</li><li>기획재정부는 이 출연금을 <b>전액 손금</b>에 산입한다고 해석했습니다(법인세제과-3, 2024.1.2.). 기부금 한도 계산 대상이 아닙니다.</li><li>회사가 보유한 <b>자기주식</b>을 출연해도 손비로 계상할 수 있습니다(서면-2023-법인-3811).</li></ol>
<div class="small" style="margin-top:8px">(법인세법 제19조, 시행령 제19조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 이익이 많이 나서 직원 복지기금에 1억 원을 넣으려고 합니다. 기부금 한도에 걸려 일부만 비용이 되는 건 아닌가요? 회사가 갖고 있는 자사주로 내도 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>법인세법 제19조</td><td>손금은 그 법인에 귀속되었거나 귀속될 손실 또는 비용(손비)의 금액</td></tr>
<tr><td>시행령 제19조 제22호</td><td>손비에 포함되는 것 — 다음 기금에 <b>출연하는 금품</b>: 가. 해당 법인이 설립한 근로복지기본법 제50조의 <b>사내근로복지기금</b> / 나. 다른 법인과 공동으로 설립한 <b>공동근로복지기금</b> / 다·라. 해당 법인의 <b>협력중소기업</b>이 설립한 사내근로복지기금·공동근로복지기금</td></tr>
</table></div>

<h2>2. 기획재정부·국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>기획재정부 법인세제과-3<br>(2024.1.2.)</td><td>근로복지기본법 제50조에 따른 사내근로복지기금에 출연하는 금품은 <b>전액을 손금에 산입</b></td></tr>
<tr><td>서면-2023-법규법인-2092<br>(2024.1.4.)</td><td>위 기획재정부 해석을 참조하도록 회신</td></tr>
<tr><td>서면-2023-법인-3811·2453<br>(2024.1.31.)</td><td>내국법인이 사내근로복지기금을 설립하고 <b>자기주식을 출연</b>하는 경우 시행령 제19조 제22호에 따라 <b>손비로 계상할 수 있음</b></td></tr>
</table></div>

<h2>3. 절세 효과는 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>사내근로복지기금 출연금</td><td>1억 원(전액 손금)</td></tr>
<tr><td>적용 세율 구간</td><td>20%(과세표준 2억 원 초과~200억 원 이하, 2026.1.1. 이후 개시 사업연도)</td></tr>
<tr><td><b>줄어드는 법인세</b></td><td><b>2,000만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p class="small">※ 해당 사업연도 과세표준이 그 구간에 있는 경우의 단순 예시입니다. 출연한 돈은 회사 밖 기금의 재산이 되어 정해진 복지 목적에만 쓸 수 있습니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>이 규정은 <b>근로복지기본법에 따라 설립된</b> 사내근로복지기금에 출연한 경우에 적용됩니다. 임의로 만든 친목회·상조회와는 다릅니다.</li>
<li>자기주식을 출연하면 <b>장부가액과 출연 당시 시가</b>에 따라 회계·세무 처리가 달라질 수 있으니 미리 검토하세요.</li>
<li>기금에서 직원에게 나가는 지원금의 <b>소득 구분(비과세 여부)</b>은 지원 항목마다 따로 확인해야 합니다.</li>
<li>결산 전 절세 점검은 <a href="/column/286-year-end-corporate-closing-checklist.html">칼럼 286</a>도 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 사내근로복지기금 설립 관련 서류·정관</li>
<li>☐ 출연 결의(이사회 의사록)</li>
<li>☐ 출연금 이체 내역 또는 주식 이전 서류</li>
<li>☐ 자기주식 취득가액·시가 자료</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가결산 자료</td><td>과세표준·세율 구간</td></tr>
<tr><td>자기주식 명세</td><td>출연 가액</td></tr>
<tr><td>기금 정관</td><td>근로복지기본법 기금 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">사내근로복지기금 출연금</div><div class="t">한도 없이<br>전액 비용</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 대표님</div><div class="say">직원 복지기금에<br>1억 원, 자사주도 낼까요?<br><span class="mk">비용 인정되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">전액 손금,<br><span class="hl">자기주식도 가능</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">사내근로복지기금<br>출연금에는 <span style="background:linear-gradient(transparent 60%,#fff 60%)">기부금 한도</span>가<br>적용된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 손비로 보아<br><b style="font-weight:900">전액 손금이에요</b></div>
{FT(3, True, '기획재정부 법인세제과-3')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">손비가 되는 출연</div><div class="h1" style="margin-top:8px">시행령 제19조 제22호</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">우리 회사가 세운<br>사내근로복지기금</div></div>
 <div class="row"><div class="ic" style="background:#3a6fd8">②</div><div class="tx">다른 회사와 함께 세운<br>공동근로복지기금</div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">협력중소기업의<br>근로복지기금</div></div>
</div>
{FT(4, True, '법인령 제19조 제22호')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">핵심 포인트</div><div class="h1" style="margin-top:8px">이것만 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">현금 출연</div><div class="amt" style="font-size:50px">전액 손금</div></div>
 <div class="tile t-green"><div class="who">자기주식 출연</div><div class="amt" style="font-size:50px">손비 가능</div></div>
 <div class="tile t-orange"><div class="who">기부금 한도</div><div class="amt" style="font-size:50px">해당 X</div></div>
 <div class="tile t-violet"><div class="who">법인세율</div><div class="amt" style="font-size:50px">20% 구간</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">근로복지기본법상 기금이어야 해요</div>
{FT(5, True, '서면-2023-법인-3811')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">1억 원 출연 예시</div><div class="h1" style="font-size:62px;margin-top:6px">절세 효과는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>출연금</small><b style="font-size:50px">1억</b></div><div class="op">×</div><div class="bx"><small>세율 구간</small><b style="font-size:50px">20%</b></div></div>
<div class="total" style="top:610px"><small>줄어드는 법인세</small><b>2,000만 원</b><span>지방소득세 별도 · 단순 예시</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">출연 결의를<br><b style="color:#e0463c">이사회에서 남기세요!</b></div>
{FT(6, True, '법인세법 제55조')}</div>""",
CTA('직원 복지를 늘리신다면,', '<span class="hl">근로복지기금</span>부터 검토해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
