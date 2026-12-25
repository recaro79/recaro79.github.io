import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 405
SLUG = 'copyright-patent-inheritance-valuation'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '작가·작곡가·발명가 부모님의 저작권·특허권을 물려받으신다면 — 앞으로 받을 수입을 연 10%로 할인해 평가합니다(최장 20년, 수입이 정해지지 않았으면 최근 3년 평균)'
DESC = '상속세 및 증여세법 제64조와 시행령 제59조제5항, 시행규칙 제19조에 따라 특허권·실용신안권·상표권·디자인권·저작권 등 무체재산권은 그 권리로 장래 받을 각 연도 수입금액을 연 10%로 할인한 현재가치 합계로 평가하고, 취득가액에서 감가상각비를 뺀 금액과 비교해 큰 금액을 가액으로 합니다. 남은 존속기간은 최장 20년으로 계산하며, 수입이 확정되지 않았으면 최근 3년 평균 수입을 쓰고, 수입이 없거나 저작권 수입 하락이 명백하면 감정가액 등으로 평가할 수 있습니다. 2026-12-25 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제64조, 시행령 제59조제5항, 시행규칙 제19조제2항~제4항'
TAGS = ['저작권상속', '특허권상속', '무체재산권', '상속재산평가', '인세', '부산세무사']
ALTS = ['저작권·특허권 상속 평가 (표지)', '저작권·특허권 상속 평가 (상담 질문)', '저작권·특허권 상속 평가 (평가 방법)', '저작권·특허권 상속 평가 (O·X 퀴즈)', '저작권·특허권 상속 평가 (계산 예시)', '저작권·특허권 상속 평가 (확인할 점)', '저작권·특허권 상속 평가 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
돌아가신 부모님이 <b>책·노래를 남기신 작가·작곡가</b>이거나 <b>특허·상표</b>를 갖고 계셨다면, 그 권리에서 계속 들어오는 인세·사용료도 상속재산입니다. 예금처럼 잔액이 있는 것이 아니라서 "얼마로 신고해야 하나" 막막하실 텐데, 세법은 <b>앞으로 받을 수입을 현재 가치로 바꿔</b> 평가하는 방법을 정해 두었습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>특허권·실용신안권·상표권·디자인권·<b>저작권</b> 등은 장래 받을 <b>각 연도 수입금액을 연 10%로 할인</b>한 현재가치 합계로 평가합니다.</li><li>할인하는 기간은 권리의 <b>남은 존속기간</b>이고, <b>최장 20년</b>입니다. 각 연도 수입이 정해지지 않았으면 <b>최근 3년 평균 수입</b>을 씁니다.</li><li>이 금액과 <b>취득가액 − 감가상각비</b> 중 <b>큰 금액</b>이 평가액입니다. 수입이 없거나 저작권 수입이 줄어들 것이 명백하면 감정가액 등으로 평가할 수 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제64조, 시행령 제59조제5항, 시행규칙 제19조제2항~제4항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 작곡하신 노래 저작권료가 해마다 3,000만 원쯤 들어옵니다. 아버지가 돌아가셔서 상속세 신고를 하는데, 저작권은 얼마로 넣어야 하나요?"</div>

<h2>1. 평가 방법</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>내용</th><th>근거</th></tr>
<tr><td>대상</td><td>특허권·실용신안권·상표권·디자인권·<b>저작권</b> 등</td><td>시행령 제59조⑤</td></tr>
<tr><td>계산식</td><td>각 연도 수입금액 ÷ (1 + 10%)<sup>n</sup>의 합계 (n = 평가기준일부터 경과연수)</td><td>시행규칙 제19조②</td></tr>
<tr><td>기간</td><td>존속기간 − 평가기준일 전일까지 경과연수, <b>20년 초과 시 20년</b></td><td>시행규칙 제19조③</td></tr>
<tr><td>수입이 미확정일 때</td><td>평가기준일 전 <b>최근 3년</b> 각 연도 수입금액 합계의 평균</td><td>시행령 제59조⑤ 후단, 시행규칙 제19조④</td></tr>
<tr><td>수입이 없거나 하락이 명백할 때</td><td>세무서장 등이 2곳 이상 감정기관·전문가 감정가액 등을 고려해 적정 평가 가능(저작권은 하락 명백 시)</td><td>시행규칙 제19조④</td></tr>
<tr><td>최종 평가액</td><td>위 금액과 <b>취득가액 − 법인세법상 감가상각비</b> 중 <b>큰 금액</b></td><td>상증법 제64조</td></tr>
</table></div>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>최근 3년 평균 저작권료가 연 <b>3,000만 원</b>이고, 남은 존속기간이 20년을 넘는다고 가정합니다(취득가액·감가상각 기준 금액은 이보다 작다고 가정).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>각 연도 수입금액(최근 3년 평균)</td><td>3,000만 원</td></tr>
<tr><td>할인 기간</td><td>20년(최장)</td></tr>
<tr><td>연 10% 할인 현재가치 계수(1~20년 합계)</td><td>약 8.5136</td></tr>
<tr><td>저작권 평가액</td><td>3,000만 × 8.5136 ≒ <b>2억 5,541만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 단순 합계(3,000만 × 20년 = 6억 원)가 아니라 할인한 현재가치로 평가합니다. 다른 상속재산과 합쳐 공제·세율을 적용합니다(<a href="/column/280-inheritance-tax-calculation-7-steps.html">칼럼 280</a>).</p>

<h2>3. 확인하실 점</h2>
<ul>
<li><b>남은 존속기간</b>을 확인하세요. 특허권처럼 존속기간이 짧게 남았다면 할인 기간도 짧아져 평가액이 줄어듭니다.</li>
<li>최근 3년 수입이 <b>유행·화제성 때문에 일시적으로 많았던</b> 저작권은 앞으로 수입이 줄어들 것이 명백한지 자료를 모아 감정평가를 검토하세요.</li>
<li>상속받은 뒤 들어오는 저작권료·특허 사용료는 <b>상속인의 소득</b>(사업·기타소득 등)으로 별도 과세됩니다.</li>
<li>영업권(가게·회사의 초과이익)은 다른 방법(최근 3년 순손익 기준, 5년)으로 평가합니다(시행령 제59조②).</li>
</ul>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 저작권 협회·출판사·라이선스 계약의 <b>최근 3년 지급 내역</b>을 받아 두세요.</li>
<li>☐ 특허·상표 <b>등록원부</b>로 존속기간 만료일을 확인하세요.</li>
<li>☐ 권리를 산 경우라면 <b>취득가액·감가상각 내역</b>도 준비하세요.</li>
<li>☐ 상속인끼리 저작권을 나눌 때 <b>지분·수익 배분</b>을 협의분할서에 명확히 적으세요(<a href="/column/28-inheritance-division-gift-tax.html">칼럼 28</a>).</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>저작권료·사용료 지급명세(3년)</td><td>각 연도 수입금액</td></tr>
<tr><td>특허·상표 등록원부, 저작권 등록 자료</td><td>존속기간</td></tr>
<tr><td>라이선스·출판 계약서</td><td>장래 수입 확정 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">저작권·특허권을 물려받으면</div><div class="t">앞으로 받을 수입을<br>현재가치로 평가</div><div class="series">상속세 절세 series 20편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">아버지 노래 저작권료가<br>연 3,000만 원이에요.<br><span class="mk">상속세는 얼마로?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">연 10% 할인,<br><span class="hl">최장 20년</span>으로 계산해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">평가 방법 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">무체재산권</div><div class="h1" style="margin-top:8px">평가 방법</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">각 연도 수입을<br><span style="color:#1b5fa8">연 10% 할인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">남은 존속기간<br><span style="color:#1f8a57">최장 20년</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">수입 미확정이면<br><span style="color:#c0392b">최근 3년 평균</span></div></div>
</div>
{FT(3, True, '상증법 시행령 제59조⑤, 시행규칙 제19조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">연 3천만 원 저작권은<br>20년 × 3천만 =<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">6억 원으로 평가?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 연 10%로 할인한<br><b style="font-weight:900">현재가치 합계</b>로 평가해요.</div>
{FT(4, True, '상증법 시행규칙 제19조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">연 3,000만 원, 20년 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">평가액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>연 수입</small><b style="font-size:54px">3,000만</b></div><div class="op">×</div><div class="bx"><small>할인 계수</small><b style="font-size:54px">8.5136</b></div></div>
<div class="total" style="top:610px"><small>저작권 평가액</small><b>약 2억 5,541만 원</b><span>단순 합계 6억 원이 아님</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">취득가액−감가상각과<br><b style="color:#e0463c">비교해 큰 금액</b></div>
{FT(5, True, '상증법 제64조, 시행규칙 제19조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">신고 전에</div><div class="h1" style="margin-top:8px">확인할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">남은<br><span style="color:#1b5fa8">존속기간</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">수입 하락 명백하면<br><span style="color:#1f8a57">감정평가 검토</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">상속 후 수입은<br><span style="color:#c0392b">상속인 소득세</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">최근 3년 지급명세를 꼭 받아 두세요!</div>
{FT(6, True, '상증법 시행규칙 제19조③④')}</div>""",
CTA('저작권·특허권 상속이라면,', '<span class="hl">평가 방법</span> 확인!', '2026.12.25'),
]
