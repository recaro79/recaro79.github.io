import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 439
SLUG = 'executive-retirement-pay-articles-board-delegation'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '대표님 퇴직금 규정, 이렇게 만들면 인정받지 못합니다 — 정관에 "한도"만 두고 이사회가 금액을 정하면 정관 규정으로 보지 않아요'
DESC = '법인이 임원에게 지급한 퇴직급여는 정관(정관에서 위임된 퇴직급여지급규정 포함)에 정한 금액까지, 규정이 없으면 퇴직 전 1년 총급여의 10%에 근속연수를 곱한 금액까지 손금입니다(법인세법 시행령 제44조④⑤). 정관에 임원별 한도만 정하고 이사회에서 재임기간·성과 등을 감안해 개별 금액을 정하면 "정관에 정해진 경우"가 아닙니다(국세청 법인세과-580). 모든 임원에게 같은 기준으로 개인별 적립률을 선택하게 하고 불특정 다수에게 계속·반복 적용하면 위임 규정으로 인정됩니다(서면-2024-법인-3367, 2025.2.17.). 2027-01-01 현행 법령 기준.'
OGDESC = '법인세법 시행령 제44조④⑤, 국세청 법인세과-580, 서면-2024-법인-3367'
TAGS = ['법인세', '임원퇴직금', '정관', '퇴직급여지급규정', '손금', '부산세무사']
ALTS = ['임원 퇴직금 규정 (표지)', '임원 퇴직금 규정 (상담 질문)', '인정되는 규정 vs 안 되는 규정 (목록)', '임원 퇴직금 O·X 퀴즈', '퇴직금 한도 계산 예시', '규정 점검표 (숫자 타일)', '임원 퇴직금 규정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
법인 대표님 퇴직금은 <b>정관(또는 정관이 위임한 퇴직급여지급규정)</b>에 정한 금액까지 회사 비용(손금)으로 인정됩니다. 그런데 규정을 어떻게 만드느냐에 따라 <b>"정관에 정한 금액"으로 인정받지 못하는</b> 경우가 있습니다. 국세청 해석 두 가지로 주의할 점을 정리했습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>임원 퇴직급여는 <b>정관에 정한 금액</b>(계산 기준·위임 규정 포함)까지 손금, 규정이 없으면 <b>퇴직 전 1년 총급여 × 10% × 근속연수</b>까지입니다(법인세법 시행령 제44조④⑤).</li><li>정관에 임원별 <b>한도만</b> 정하고, 실제 금액은 <b>이사회</b>가 재임기간·성과 등을 보고 정하게 하면 "정관에 정해진 경우"에 <b>해당하지 않습니다</b>(법인세과-580).</li><li><b>모든 임원에게 같은 기준</b>으로 개인별 적립률을 고르게 하고 <b>불특정 다수에게 계속·반복 적용</b>하는 규정은 정관에서 위임된 규정으로 인정됩니다(서면-2024-법인-3367).</li></ol>
<div class="small" style="margin-top:8px">(법인세법 시행령 제44조①④⑤ / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"정관에 '임원 퇴직금은 연봉의 3배 한도 안에서 이사회가 정한다'고 적어 두었습니다. 이러면 제 퇴직금은 3배까지 비용 처리가 되나요?"</div>

<h2>1. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>법인세과-580<br>(2010.6.25.)</td><td>정관에 개별 임원별 퇴직급여 <b>한도액</b>을 정하되 재임기간, 재임 시 성과, 취임 시 약정 등을 감안하여 <b>이사회에서</b> 개별 임원별 퇴직급여를 정하는 경우에는 시행령 제44조④1호의 <b>"정관에 퇴직급여로 지급할 금액이 정하여진 경우"에 해당하지 않음</b></td></tr>
<tr><td>서면-2024-법인-3367<br>(법인세과-286, 2025.2.17.)</td><td>임원 퇴직급여 지급규정을 등급별 적립률 방식에서 <b>모든 임원이 동일한 기준으로 개인별 적립률을 선택</b>할 수 있도록 바꾸고 소속 임원 <b>불특정 다수에게 계속적·반복적으로</b> 적용하면 시행령 제44조⑤의 <b>정관에서 위임된 퇴직급여 지급규정에 해당</b>. 불특정 다수에게 계속·반복 적용되는지는 사실판단</td></tr>
</table></div>

<h2>2. 인정되는 규정과 안 되는 규정</h2>
<div class="tbl"><table>
<tr><th>규정 방식</th><th>판단</th></tr>
<tr><td>정관에 계산 기준(예: 퇴직 전 3년 평균 급여 × 근속연수 × 지급배수)을 적음</td><td><b>인정</b>(시행령 제44조⑤ 전단)</td></tr>
<tr><td>정관이 위임한 퇴직급여지급규정을 따로 두고 모든 임원에게 같은 기준 적용</td><td><b>인정</b>(제44조⑤ 후단, 서면-2024-법인-3367)</td></tr>
<tr><td>정관에 한도만 두고 금액은 그때그때 이사회가 결정</td><td><b>정관 규정 아님</b> → 1년 총급여 10% × 근속연수 한도(법인세과-580)</td></tr>
<tr><td>퇴직 직전 특정 임원만을 위해 규정을 바꿈</td><td>불특정 다수에게 계속·반복 적용되는지 문제될 수 있음(사실판단)</td></tr>
</table></div>

<h2>3. 한도 차이 (가상 사례)</h2>
<p>퇴직 전 1년 총급여 <b>1억 2,000만 원</b>, 근속연수 <b>10년</b>인 대표이사의 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>손금 한도</th></tr>
<tr><td>정관 규정으로 인정되지 않을 때(1년 총급여 × 10% × 10년)</td><td><b>1억 2,000만 원</b></td></tr>
<tr><td>정관에 "1년 총급여 × 10% × 근속연수 × 3배"로 계산 기준을 정한 경우</td><td><b>3억 6,000만 원</b></td></tr>
</table></div>
<p>규정이 인정되지 않으면 1억 2,000만 원을 넘는 부분은 손금불산입되고 상여로 처분될 수 있습니다. 또 법인세 손금과 별도로 <b>소득세법의 임원 퇴직소득 한도</b>를 넘는 금액은 근로소득이 됩니다(<a href="/column/27-executive-retirement-pay.html">칼럼 27</a>).</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 총급여는 소득세법 제20조①1·2호 금액(비과세 제외, 손금불산입 상여 제외)입니다(시행령 제44조④2호).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>퇴직금 규정은 <b>주주총회 결의로 정관</b>에 두거나, 정관에서 위임한 규정을 <b>미리</b> 만들어 두세요.</li>
<li>퇴직을 앞두고 급하게 배수를 올리면 정당성 문제가 생길 수 있습니다.</li>
<li>퇴직금은 <b>현실적인 퇴직</b> 때 지급해야 손금입니다. 중간정산은 법에서 정한 사유가 있어야 합니다(시행령 제44조①②).</li>
<li>임원 상여도 정관·주총·이사회가 정한 급여지급기준 범위 안이어야 합니다(<a href="/column/52-executive-bonus-pay-standard.html">칼럼 52</a>).</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 현행 <b>정관</b>의 임원 퇴직금 조항</li>
<li>☐ 임원 <b>퇴직급여지급규정</b>과 제정·개정 주총·이사회 의사록</li>
<li>☐ 임원별 급여 내역(퇴직 전 1년·3년)</li>
<li>☐ 퇴직연금 가입 내역(DB·DC)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>정관·지급규정</td><td>"정관에 정한 금액" 해당 여부</td></tr>
<tr><td>의사록</td><td>규정 제정·개정 절차</td></tr>
<tr><td>급여대장</td><td>손금 한도·퇴직소득 한도 계산</td></tr>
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
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">대표님 퇴직금 규정 점검</div><div class="t">한도만 적고 이사회?<br>인정 안 돼요</div><div class="series">법인세 절세 series 31편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">신○○ 대표님</div><div class="say">"연봉 3배 한도 안에서<br>이사회가 정한다"고 했어요.<br><span class="mk">3배까지 비용 되죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">그 방식은<br><span class="hl">정관 규정이 아니에요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">비교 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">퇴직금 규정</div><div class="h1" style="margin-top:8px">인정될까?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">정관에 계산 기준<br><span style="color:#1f8a57">인정</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">모든 임원 같은 기준 위임 규정<br><span style="color:#1f8a57">인정</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">한도만 두고 이사회 결정<br><span style="color:#c0392b">정관 규정 아님</span></div></div>
</div>
{FT(3, True, '국세청 법인세과-580, 서면-2024-법인-3367')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">정관에 한도만 있으면<br>이사회가 정한 금액도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">다 손금?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 1년 총급여 10%×근속연수<br><b style="font-weight:900">한도로 돌아가요</b></div>
{FT(4, True, '법인세법 시행령 제44조④2호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">총급여 1.2억, 근속 10년 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">손금 한도</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>규정 불인정</small><b style="font-size:54px">1.2억</b></div><div class="op">vs</div><div class="bx"><small>정관 3배 기준</small><b style="font-size:54px">3.6억</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>2억 4,000만 원</b><span>초과분은 손금불산입·상여 처분 위험</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">퇴직소득 한도는<br><b style="color:#e0463c">소득세법에서 따로</b></div>
{FT(5, True, '법인세법 시행령 제44조④')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">규정 만들 때</div><div class="h1" style="margin-top:8px">점검표</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">근거</div><div class="amt" style="font-size:54px">정관·위임</div></div>
 <div class="tile t-blue"><div class="who">기준</div><div class="amt" style="font-size:54px">계산식 명시</div></div>
 <div class="tile t-green"><div class="who">적용 대상</div><div class="amt" style="font-size:54px">모든 임원</div></div>
 <div class="tile t-red"><div class="who">피하세요</div><div class="amt" style="font-size:48px">이사회 재량</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">퇴직 직전 급한 개정은 주의!</div>
{FT(6, True, '법인세법 시행령 제44조⑤')}</div>""",
CTA('대표님 퇴직금을 준비하신다면,', '<span class="hl">정관 규정</span>부터 점검!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
