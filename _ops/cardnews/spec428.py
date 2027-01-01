import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 428
SLUG = 'sole-proprietor-goodwill-inheritance-valuation'
CAT = '상속세'
DATE = '2027-01-01'
TITLE = '아버지가 운영하시던 가게·공장, "영업권"도 상속재산입니다 — 최근 3년 이익이 자기자본의 일정 수익을 넘으면 그 초과이익을 5년치로 환산해 평가합니다'
DESC = '상속재산에는 법률상 근거와 관계없이 경제적 가치가 있는 영업권이 포함되며(상증법 기본통칙 2-0…1), 피상속인이 개인으로 경영하던 사업체를 평가할 때 영업권의 가액도 상속재산가액에 포함합니다(국세청 서면-2021-상속증여-6983). 영업권은 최근 3년간 순손익액 가중평균액의 50%에서 자기자본의 10%를 뺀 초과이익금액을 영업권지속연수(원칙 5년)를 고려해 환산합니다(상증법 시행령 제59조②, 시행규칙 제19조①). 2027-01-01 현행 법령 기준.'
OGDESC = '상속세 및 증여세법 제2조제3호, 시행령 제56조①·제59조②, 시행규칙 제19조①, 국세청 서면-2021-상속증여-6983'
TAGS = ['상속세', '영업권', '개인사업자', '가게상속', '상속재산평가', '부산세무사']
ALTS = ['개인사업체 영업권 상속재산 (표지)', '개인사업체 영업권 상속재산 (상담 질문)', '영업권 O·X 퀴즈', '영업권 계산 순서 (목록)', '초과이익금액 계산 예시', '숫자로 보는 영업권 평가 (숫자 타일)', '개인사업체 영업권 상속재산 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
오랫동안 식당·공장·가게를 운영하시던 부모님이 돌아가시면, 상속세 신고 때 건물·기계·재고만 챙기시는 경우가 많습니다. 그런데 꾸준히 이익을 내던 사업이라면 눈에 보이지 않는 <b>"영업권"</b>도 상속재산입니다. 국세청은 개인사업체를 평가할 때 <b>영업권의 가액도 상속재산가액에 포함</b>한다고 보고 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>상속재산에는 법률상 근거와 관계없이 경제적 가치가 있는 것, 예를 들면 <b>영업권</b>이 포함됩니다(상증법 기본통칙 2-0…1).</li><li>개인사업체 영업권은 <b>최근 3년 순손익 가중평균의 50%</b>에서 <b>자기자본의 10%</b>를 뺀 <b>초과이익금액</b>을, 영업권이 <b>5년</b>(원칙) 지속된다고 보고 환산해 평가합니다.</li><li>이익이 적거나 자기자본에 비해 초과이익이 없으면 영업권 평가액도 없습니다. 장부·신고서로 순손익과 자기자본을 정확히 확인하는 것이 중요합니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제2조제3호, 시행령 제56조①·제59조②③, 시행규칙 제19조① / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지가 30년 가까이 식품 공장을 하시다 돌아가셨습니다. 공장은 결국 정리했는데, 거래처 일부는 제가 세운 회사가 이어받았어요. 이런 경우에도 영업권에 상속세가 붙나요?"</div>

<h2>1. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2021-상속증여-6983<br>(상속증여세과-746, 2021.11.30.)</td><td>위 사연과 비슷한 질의(부친이 28년 운영한 개인 식품제조업체, 사망 후 폐업, 자녀 법인이 거래처 일부 인수)에 대해, 피상속인이 개인으로서 경영하던 사업체를 평가할 때 <b>영업권의 가액도 상속재산가액에 포함</b>한다는 기존 해석을 참고하라고 회신</td></tr>
<tr><td>서면인터넷방문상담4팀-1282<br>(2005.7.21.)</td><td>피상속인이 개인으로 경영하던 사업체(<b>부동산임대업 포함</b>)를 평가할 때 영업권의 가액도 상속재산가액에 포함</td></tr>
<tr><td>상증법 기본통칙 2-0…1</td><td>상속재산에는 법률상 근거에 관계없이 경제적 가치가 있는 것, 예를 들면 <b>영업권</b>과 같은 것이 포함</td></tr>
</table></div>

<h2>2. 영업권은 이렇게 평가합니다</h2>
<div class="tbl"><table>
<tr><th>단계</th><th>내용</th><th>근거</th></tr>
<tr><td>① 3년 순손익 가중평균</td><td>(직전 1년 × 3 + 직전 2년 × 2 + 직전 3년 × 1) ÷ 6, 음수면 0</td><td>시행령 제59조③, 제56조①</td></tr>
<tr><td>② 초과이익금액</td><td>① × <b>50%</b> − 상속개시일 현재 <b>자기자본 × 10%</b></td><td>시행령 제59조②, 시행규칙 제19조①</td></tr>
<tr><td>③ 영업권 평가액</td><td>②의 초과이익이 <b>영업권지속연수(원칙 5년)</b> 동안 생긴다고 보고 재정경제부령이 정하는 방법으로 환산한 가액</td><td>시행령 제59조②</td></tr>
</table></div>
<p class="small">※ 장부 등으로 자기자본을 확인할 수 없으면 사업소득금액 ÷ 자기자본이익률, 수입금액 ÷ 자기자본회전율 중 큰 금액을 자기자본으로 봅니다(시행령 제59조⑦).</p>

<h2>3. 초과이익금액 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>순손익(직전 1년 / 2년 / 3년)</td><td>1억 2,000만 / 1억 / 8,000만 원</td></tr>
<tr><td>가중평균((1.2억×3 + 1억×2 + 0.8억×1) ÷ 6)</td><td>약 1억 667만 원</td></tr>
<tr><td>가중평균 × 50%</td><td>약 5,333만 원</td></tr>
<tr><td>자기자본 2억 원 × 10%</td><td>2,000만 원</td></tr>
<tr><td>연 초과이익금액</td><td><b>약 3,333만 원</b></td></tr>
</table></div>
<p>이 연 3,333만 원의 초과이익이 앞으로 5년 동안 생긴다고 보고 환산한 금액이 영업권 평가액이 되어 <b>상속재산에 더해집니다.</b> 반대로 가중평균 이익의 50%가 자기자본의 10%보다 적다면 초과이익이 없으므로 평가할 영업권도 없습니다.</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 실제 순손익액은 소득금액에서 일정 항목을 더하고 빼 계산하므로 장부·신고서 검토가 필요합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>사업장 <b>건물·토지·기계·재고·외상매출금</b>은 영업권과 별도로 각각 평가합니다. 빌려준 돈·받을 돈도 빠뜨리지 마세요(<a href="/column/386-deceased-loan-receivable-inheritance-valuation.html">칼럼 386</a>).</li>
<li>사업을 자녀가 이어받는다면 요건에 따라 <b>가업상속공제</b>를 검토할 수 있습니다(<a href="/column/57-family-business-inheritance-deduction.html">칼럼 57</a>).</li>
<li>저작권·특허권은 영업권과 다른 방법으로 평가합니다(<a href="/column/405-copyright-patent-inheritance-valuation.html">칼럼 405</a>).</li>
<li>돌아가신 분의 그해 사업소득은 상속인이 <b>6개월 안에 종합소득세</b>로 신고해야 합니다(<a href="/column/98-deceased-income-tax-return.html">칼럼 98</a>).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 최근 3년 <b>종합소득세 신고서</b>와 장부(재무상태표·손익계산서)</li>
<li>☐ 상속개시일 현재 사업용 자산·부채 목록(자기자본 확인)</li>
<li>☐ 사업장 임대차계약서, 거래처 목록, 폐업 여부·일자</li>
<li>☐ 상속세 계산 전체 흐름은 <a href="/column/280-inheritance-tax-calculation-7-steps.html">칼럼 280</a>을 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>3년치 소득세 신고서·장부</td><td>순손익 가중평균</td></tr>
<tr><td>상속개시일 재무상태</td><td>자기자본</td></tr>
<tr><td>사업 승계 계획</td><td>가업상속공제 가능성</td></tr>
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
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">눈에 안 보여도 재산이에요</div><div class="t">가게·공장 영업권도<br>상속재산입니다</div><div class="series">상속세 절세 series 24편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">아버지가 30년 하신<br>공장을 정리했어요.<br><span class="mk">영업권도 상속세?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">이익이 많았다면<br><span class="hl">영업권</span>도 평가해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">퀴즈 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">등기도 없는 영업권은<br>상속재산이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">아니다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 경제적 가치가 있으면<br><b style="font-weight:900">법률상 근거와 관계없이 포함</b></div>
{FT(3, True, '상증법 기본통칙 2-0…1')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">영업권 평가</div><div class="h1" style="margin-top:8px">3단계 계산</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">3년 순손익<br><span style="color:#1b5fa8">3:2:1 가중평균</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">50% − 자기자본 10%<br><span style="color:#1f8a57">= 초과이익</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">5년 지속 가정<br><span style="color:#c0392b">환산해 평가</span></div></div>
</div>
{FT(4, True, '상증법 시행령 제56조①·제59조②, 시행규칙 제19조①')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">순손익 1.2억·1억·0.8억, 자기자본 2억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">초과이익은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>가중평균 × 50%</small><b style="font-size:54px">5,333만</b></div><div class="op">−</div><div class="bx"><small>자기자본 × 10%</small><b style="font-size:54px">2,000만</b></div></div>
<div class="total" style="top:610px"><small>연 초과이익금액</small><b>약 3,333만 원</b><span>이 금액을 5년치로 환산해 상속재산에</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">초과이익이 없으면<br><b style="color:#e0463c">영업권도 없어요</b></div>
{FT(5, True, '상증법 시행령 제59조②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">숫자로 기억하세요</div><div class="h1" style="margin-top:8px">영업권 평가</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">순손익 기간</div><div class="amt" style="font-size:54px">최근 3년</div></div>
 <div class="tile t-green"><div class="who">이익 반영</div><div class="amt" style="font-size:54px">50%</div></div>
 <div class="tile t-red"><div class="who">자기자본 차감</div><div class="amt" style="font-size:54px">10%</div></div>
 <div class="tile t-green"><div class="who">지속연수</div><div class="amt" style="font-size:54px">5년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">부동산임대업도 포함돼요</div>
{FT(6, True, '국세청 서면4팀-1282')}</div>""",
CTA('부모님 사업체를 물려받으신다면,', '<span class="hl">영업권</span>까지 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
