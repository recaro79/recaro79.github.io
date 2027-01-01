import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 475
SERIES = '66'
SLUG = 'freelancer-entertainment-expense-basic-limit-12m'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '프리랜서(인적용역) 사업자의 접대비, 연 1,200만 원까지가 기본 한도입니다 — 중소기업 요건을 갖춰도 3,600만 원이 적용되지 않고, 면세 사업자등록을 해도 같습니다'
DESC = '사업자의 기업업무추진비(접대비) 기본한도는 연 1,200만 원, 조세특례제한법상 중소기업은 3,600만 원입니다(소득세법 제35조③). 기획재정부는 통상 물적시설 없이 용역을 제공하는 인적용역사업자는 중소기업 요건을 갖추더라도 1,200만 원 기본한도를 적용한다고 해석했고(기재부 소득세제과-19, 2023.1.4.), 면세 사업자등록 여부와도 관계없습니다(국세청 사전-2025-법규소득-0245). 여러 업종을 함께 하면 수입금액이 가장 큰 주업종 기준으로 판정합니다(서면-2025-소득-1613). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제35조②③, 시행령 제83조, 기재부 소득세제과-19, 국세청 사전-2020-법규소득-0419·서면-2024-소득-4452·사전-2025-법규소득-0245·서면-2025-소득-1613'
TAGS = ['종합소득세', '프리랜서', '인적용역', '접대비', '기업업무추진비', '부산세무사']
ALTS = ['프리랜서 접대비 한도 (표지)', '프리랜서 접대비 문의 (상담 질문)', '중소기업이면 3,600만 원 O·X 퀴즈', '한도 정리 (목록)', '접대비 핵심 숫자 (숫자 타일)', '한도 초과 세액 예시 (계산식)', '프리랜서 종합소득세 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
강사·컨설턴트·디자이너·보험설계사처럼 <b>사무실·설비 없이 본인의 기술과 노동으로 일하는 프리랜서(인적용역사업자)</b>분들도 거래처 식사·선물 비용을 경비로 넣으십니다. 그런데 접대비의 기본 한도가 "작은 사업자니까 중소기업 한도(3,600만 원)"라고 생각하시면 안 됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>개인사업자의 접대비(기업업무추진비) 기본한도는 <b>연 1,200만 원</b>, 조특법상 <b>중소기업은 3,600만 원</b>입니다(소득세법 제35조③).</li><li>통상 물적시설 없는 <b>인적용역사업자</b>는 중소기업 요건을 갖추더라도 <b>1,200만 원</b>이 적용됩니다(기재부 소득세제과-19). 면세 사업자등록 여부와도 관계없습니다(사전-2025-법규소득-0245).</li><li>한 번에 <b>3만 원(경조금 20만 원)</b>을 넘는 접대비는 카드·현금영수증·세금계산서 등으로 증빙해야 경비가 됩니다(제35조②, 시행령 제83조②).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제35조, 시행령 제83조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"저는 기업 강의를 하는 프리랜서입니다. 매출이 작으니 중소기업이라 접대비 한도가 3,600만 원 아닌가요? 작년에 거래처 접대비로 2천만 원 정도 썼습니다."</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제35조③1호</td><td>기본한도 = <b>1,200만 원</b>(조특법 제6조①의 <b>중소기업은 3,600만 원</b>) × 해당 과세기간 개월 수 ÷ 12</td></tr>
<tr><td>소득세법 제35조③2호</td><td>수입금액별 한도: 100억 원 이하분 <b>0.3%</b>, 100억~500억 원 0.2%, 500억 원 초과 0.03%(특수관계인 거래분은 그 10%)</td></tr>
<tr><td>소득세법 제35조②, 시행령 제83조②</td><td>한 차례 접대에 <b>3만 원</b>(경조금 <b>20만 원</b>)을 넘으면 신용카드·현금영수증·계산서·세금계산서 등 증빙이 있어야 경비 인정</td></tr>
</table></div>

<h2>2. 정부 해석은 이렇습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>기재부 소득세제과-19<br>(2023.1.4.)</td><td>통상 물적시설이 없는 인적용역사업자는 중소기업 요건(조특령 제2조①)을 충족하더라도 <b>1,200만 원</b> 기본한도 적용</td></tr>
<tr><td>사전-2020-법규소득-0419<br>서면-2024-소득-4452·3100</td><td>사업자등록을 한 인적용역사업자도 위 기재부 해석을 따르도록 회신</td></tr>
<tr><td>사전-2025-법규소득-0245<br>(2025.4.17.)</td><td>부가가치세 면제 인적용역사업자는 <b>면세 사업자등록 유무와 관계없이</b> 1,200만 원 기본한도</td></tr>
<tr><td>서면-2025-소득-1613<br>(2025.5.30.)</td><td>도소매업과 인적용역 수입이 함께 있으면 중소기업 여부는 <b>수입금액이 가장 큰 주업종</b> 기준</td></tr>
</table></div>

<h2>3. 가상 사례로 보면</h2>
<p>수입금액 3억 원인 프리랜서 강사가 한 해 접대비 2,000만 원(모두 카드 결제)을 쓰고, 한계세율 24% 구간인 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>기본한도</td><td>1,200만 원</td></tr>
<tr><td>수입금액별 한도(3억 × 0.3%)</td><td>90만 원</td></tr>
<tr><td>접대비 한도 합계</td><td>1,290만 원</td></tr>
<tr><td>경비로 인정되지 않는 금액</td><td><b>710만 원</b></td></tr>
<tr><td>늘어나는 세금(지방소득세 포함)</td><td><b>약 187만 원</b></td></tr>
</table></div>
<p>중소기업 한도(3,600만 원)로 잘못 알고 전액 경비로 신고하면, 나중에 이 금액과 가산세를 함께 낼 수 있습니다.</p>
<p class="small">※ 가상 사례입니다. 문화비·전통시장 지출 추가 한도(조세특례제한법 제136조) 등은 따로 검토해야 합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>거래처 식사라도 <b>업무 관련성</b>이 없으면 접대비가 아니라 가사비용입니다.</li>
<li>직원 회식 등 복리후생비는 접대비와 구분해 기록하세요.</li>
<li>현금으로 3만 원 넘게 쓴 접대비는 한도 안이라도 경비가 되지 않습니다.</li>
<li>법인의 접대비 한도는 <a href="/column/34-entertainment-expense-limit.html">칼럼 34</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 사업용 신용카드 사용 내역(홈택스 등록)</li>
<li>☐ 접대 상대방·목적 메모(업무 관련성)</li>
<li>☐ 경조사비 청첩장·부고 문자 등(20만 원 이하)</li>
<li>☐ 업종별 수입금액(겸영 시 주업종 판정)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>사업자등록증</td><td>업종(인적용역 여부)</td></tr>
<tr><td>카드·현금영수증 내역</td><td>접대비 합계, 건별 증빙</td></tr>
<tr><td>수입금액 자료</td><td>수입금액별 한도</td></tr>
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
<img class="ch" src="ch/wow-calc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">프리랜서 사장님 접대비</div><div class="t">기본 한도는<br>1,200만 원이에요</div><div class="series">종합소득세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#8a5a12">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">노○○ 강사님</div><div class="say">작은 사업자라 중소기업,<br>접대비 한도<br><span class="mk">3,600만 원이죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">프리랜서는<br><span class="hl">1,200만 원</span>이에요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#8a5a12">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">프리랜서도 중소기업<br>요건만 갖추면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">3,600만 원</span> 한도?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 인적용역사업자는<br><b style="font-weight:900">1,200만 원</b>이에요</div>
{FT(3, True, '기재부 소득세제과-19')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">접대비 한도</div><div class="h1" style="margin-top:8px">이렇게 정리해요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">프리랜서(인적용역)<br><span style="color:#1b5fa8">기본 1,200만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">가게·제조 등 중소기업<br><span style="color:#1f8a57">기본 3,600만 원</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">여러 업종 함께<br><span style="color:#b36b12">주업종 기준</span></div></div>
</div>
{FT(4, True, '소득세법 제35조③, 서면-2025-소득-1613')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">접대비 경비 처리</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">건당 증빙</div><div class="amt" style="font-size:50px">3만 원 초과</div></div>
 <div class="tile t-green"><div class="who">경조금</div><div class="amt" style="font-size:50px">20만 원</div></div>
 <div class="tile t-orange"><div class="who">수입금액 한도</div><div class="amt" style="font-size:50px">0.3%</div></div>
 <div class="tile t-violet"><div class="who">면세 등록</div><div class="amt" style="font-size:50px">무관</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">100억 원 이하 수입금액 기준</div>
{FT(5, True, '소득세법 시행령 제83조②, 사전-2025-법규소득-0245')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">수입 3억 · 접대비 2천만 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">얼마나 빠지나?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>접대비</small><b style="font-size:50px">2,000만</b></div><div class="op">−</div><div class="bx"><small>한도</small><b style="font-size:50px">1,290만</b></div></div>
<div class="total" style="top:610px"><small>경비 불인정 710만 원 → 세금</small><b>약 187만 원</b><span>세율 24% 구간 · 지방소득세 포함</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">접대비는<br><b style="color:#e0463c">사업용 카드로!</b></div>
{FT(6, True, '소득세법 제35조③·제55조①')}</div>""",
CTA('프리랜서로 일하신다면,', '<span class="hl">접대비 한도</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
