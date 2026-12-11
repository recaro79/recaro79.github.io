import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 263
SLUG = 'derivatives-capital-gains-tax'
CAT = '양도소득세'
DATE = '2026-12-11'
TITLE = '해외선물·코스피200 옵션으로 수익을 내셨다면 — 파생상품 양도소득세 10%(탄력세율), 파생상품끼리 손익 통산 후 기본공제 250만 원, 예정신고 없이 다음 해 5월 확정신고'
DESC = '코스피200 선물·옵션 등 주가지수 기초 장내파생상품, 해외 파생상품시장에서 거래되는 파생상품, 주가지수 ELW, 주식·지수 연계 CFD 등은 양도소득세 과세 대상입니다. 법정세율 20%이지만 시행령으로 10% 탄력세율을 적용하고, 같은 해 파생상품 손익을 통산한 뒤 연 250만 원을 공제합니다. 주식·부동산 손익과는 통산하지 않으며 예정신고 없이 다음 해 5월에 확정신고합니다. 소득세법 제94조·제102조·제103조·제104조·제105조, 시행령 제159조의2·제161조의2·제167조의9 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '소득세법 제94조①5호·제104조①13호·⑥, 시행령 제167조의9'
TAGS = ['파생상품양도세', '해외선물세금', '코스피200옵션', '양도소득세', '5월확정신고', '부산세무사']
ALTS = ['파생상품 양도소득세 (표지)', '파생상품 양도소득세 (상담 질문)', '파생상품 양도소득세 (과세 대상)', '파생상품 양도소득세 (O·X 퀴즈)', '파생상품 양도소득세 (세금 계산)', '파생상품 양도소득세 (신고 방법)', '파생상품 양도소득세 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
해외선물이나 코스피200 옵션 거래를 하시는 분들이 연말이 되면 <b>"주식은 세금이 없는데 선물·옵션도 그런가요?"</b>라고 물으십니다. 파생상품은 주식과 달리 <b>소액 투자자도 양도소득세 과세 대상</b>입니다. 오늘은 과세 대상, 세율, 신고 방법을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>코스피200 선물·옵션 등 주가지수 장내파생상품, 해외 파생상품시장 거래 상품, 주가지수 ELW, 주식·지수 연계 CFD</b>는 양도소득세 과세 대상입니다.</li><li>세율은 법률상 20%이지만 시행령으로 <b>10%</b>(탄력세율)를 적용합니다. 같은 해 <b>파생상품끼리만</b> 손익을 통산하고 <b>250만 원</b>을 공제합니다.</li><li>예정신고는 없고, <b>다음 해 5월 1일~31일 확정신고·납부</b>합니다(2026년 거래분은 2027년 5월 31일까지).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제94조·제102조·제103조·제104조·제105조, 시행령 제159조의2·제167조의9 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"올해 해외선물로 3,000만 원 벌고 코스피200 옵션으로 500만 원 잃었는데, 세금이 나오나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>윤○○ 님(가칭)은 2026년에 <b>해외선물에서 3,000만 원 이익</b>, <b>코스피200 옵션에서 500만 원 손실</b>을 보셨습니다(거래 수수료 반영 후 금액).</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 과세 대상 파생상품</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>예시</th><th>근거</th></tr>
<tr><td>주가지수 기초 장내파생상품</td><td>코스피200 선물·옵션 등 증권시장 대표 종목으로 산출한 주가지수(그 변동성 지수 포함)를 기초로 한 상품</td><td>시행령 제159조의2①1호</td></tr>
<tr><td>차액결제거래(CFD) 등</td><td>주식·주가지수 ETF·ETN 가격과 연계된 장외 차액결제 상품</td><td>같은 항 2호</td></tr>
<tr><td>주가지수 ELW</td><td>주가지수 변동과 연계된 권리 증권</td><td>같은 항 3호</td></tr>
<tr><td>해외 파생상품</td><td>해외 파생상품시장에서 거래되는 선물·옵션</td><td>같은 항 4호</td></tr>
<tr><td>장외 동일 상품</td><td>경제적 실질이 주가지수 장내파생상품과 같은 장외상품</td><td>같은 항 5호</td></tr>
</table></div>
<p>양도차익은 계좌별로 반대거래 상계·만기 등으로 소멸된 계약의 손익에서 직접 비용(수수료 등)을 빼서 계산하고, 먼저 거래한 것부터 소멸된 것으로 봅니다(시행령 제161조의2).</p>

<h2>2. 윤○○ 님 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>해외선물 이익</td><td>30,000,000</td></tr>
<tr><td>코스피200 옵션 손실(파생상품끼리 통산)</td><td>△5,000,000</td></tr>
<tr><td>파생상품 양도소득금액</td><td>25,000,000</td></tr>
<tr><td>양도소득 기본공제</td><td>△2,500,000</td></tr>
<tr><td>과세표준</td><td>22,500,000</td></tr>
<tr><td><b>양도소득세(10%)</b></td><td><b>2,250,000</b></td></tr>
</table></div>
<p>여기에 지방소득세(양도소득분)가 따로 붙습니다(<a href="/column/174-capital-gains-local-income-tax.html">칼럼 174</a>). 같은 해 해외주식에서 손실이 났더라도 주식 손익은 다른 그룹이라 <b>파생상품 이익과 상계할 수 없습니다</b>(소득세법 제102조①). 기본공제 250만 원도 부동산·주식·파생상품·신탁 수익권 그룹별로 따로 받습니다(제103조①).</p>
<p class="small">※ python으로 계산·검산했습니다.</p>

<h2>3. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 거래한 상품이 <b>과세 대상 파생상품</b>(주가지수 기초·해외 파생·CFD 등)인지 확인했다.</li>
<li>☐ 증권사에서 <b>파생상품 양도소득 손익 내역</b>(계좌별)을 받았다. 여러 증권사 계좌는 합산합니다.</li>
<li>☐ 파생상품은 <b>예정신고 대상이 아니므로</b>(제105조①), 2027년 5월 확정신고 기한을 달력에 적어 두었다.</li>
<li>☐ 해외주식 양도세(<a href="/column/182-overseas-stock-capital-gains-tax.html">칼럼 182</a>)와 <b>따로 계산</b>된다는 점을 알고 있다.</li>
</ul>
<p>손실이 난 해에도 신고 의무 여부와 계좌별 손익을 확인해 두시면 좋습니다. 신고 자료가 복잡하시면 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증권사 파생상품 양도소득 계산 내역(계좌별)</td><td>양도차익·차손</td></tr>
<tr><td>거래 수수료 내역</td><td>필요경비</td></tr>
<tr><td>해외 파생상품 거래 내역·환율 자료</td><td>원화 환산</td></tr>
<tr><td>같은 해 다른 양도 자산 내역</td><td>그룹별 구분</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">해외선물·코스피200 옵션</div><div class="t">파생상품 이익,<br>양도세 10%</div><div class="series">양도세 절세 series 23편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">투자자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">윤○○ 님</div><div class="say">주식처럼<br><span class="mk">해외선물</span>도<br>세금이 없죠?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">파생상품은<br><span class="hl">누구나 과세</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">대상 보기 →</div>
{FT(2, False)}</div>''',
# 3 목록
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">이런 상품이 과세돼요</div><div class="h1" style="margin-top:8px">과세 파생상품</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">주가지수 선물·옵션<br><span style="color:#c0392b">코스피200 등</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">해외 파생상품시장<br><span style="color:#1b5fa8">해외선물·옵션</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">CFD · 주가지수 ELW<br><span style="color:#1f8a57">장외 동일 상품 포함</span></div></div>
</div>
{FT(3, True, '시행령 제159조의2①')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">해외주식 손실로<br>해외선물 이익을<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">줄일 수 있다?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 주식과 파생상품은<br><b style="font-weight:900">그룹이 달라 통산 불가</b>예요.</div>
{FT(4, True, '소득세법 제102조①')}</div>''',
# 5 계산
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">해외선물 +3,000만 · 옵션 −500만 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 계산</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>통산 − 기본공제</small><b style="color:#2fa36b">2,250만</b></div><div class="op">×</div><div class="bx"><small>탄력세율</small><b style="color:#ff5c8a">10%</b></div></div>
<div class="total" style="top:610px"><small>파생상품 양도소득세</small><b>225만 원</b><span>지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 법률상 세율 20%<br>· 시행령으로 10% 적용</div>
{FT(5, True, '소득세법 제103조·제104조⑥, 시행령 제167조의9')}</div>''',
# 6 신고
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">2026년 거래분</div><div class="h1" style="margin-top:8px">신고는 이렇게</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">예정신고<br><span style="color:#c0392b">없음</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">확정신고·납부<br><span style="color:#1b5fa8">2027.5.1.~5.31.</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">여러 증권사 계좌<br><span style="color:#1f8a57">손익 합산</span></div></div>
</div>
{FT(6, True, '소득세법 제105조①·제110조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '선물·옵션 투자하신다면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">5월 신고</span> 확인!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
