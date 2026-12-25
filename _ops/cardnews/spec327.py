import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 327
SLUG = 'multi-home-surcharge-relief-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '다주택자 양도세 중과, 2027년부터 2년간 완화됩니다 — 2027년 양도 +5%p(3주택 이상 +10%p), 2028년 +10%p(+15%p), 올해 5월 10일 이후 판 집도 2027년에 신고하면 특례, 다만 대상 주택은 시행령으로 정해집니다'
DESC = '2026년 12월 22일 공포된 소득세법 개정(법률 제22151호)으로 조정대상지역 다주택 중과 대상 주택 중 보유기간 등을 고려해 대통령령으로 정하는 주택을 양도하면 2027년에는 기본세율 +5%p(3주택 이상 등 +10%p), 2028년에는 +10%p(+15%p)를 적용합니다(제104조⑧, 2027.1.1. 시행). 2026년 5월 10일부터 12월 31일까지 양도한 그 주택을 2027년 이후 예정·확정신고하면 +5%p(+10%p)를 적용합니다(부칙 제14조②). 대상 주택의 구체적 요건은 아직 대통령령(시행령)이 정해지지 않았습니다. 2026-12-25 현행·공포 법령 기준.'
OGDESC = '소득세법 제104조⑦⑧⑨(2027.1.1. 시행), 법률 제22151호 부칙 제1조·제14조'
TAGS = ['다주택중과', '양도소득세', '2027세법개정', '조정대상지역', '중과완화', '부산세무사']
ALTS = ['다주택 중과 완화 (표지)', '다주택 중과 완화 (상담 질문)', '다주택 중과 완화 (연도별 세율)', '다주택 중과 완화 (O·X 퀴즈)', '다주택 중과 완화 (세액 비교)', '다주택 중과 완화 (아직 정해지지 않은 것)', '다주택 중과 완화 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
2026년 5월 10일부터 다시 시작된 다주택자 양도세 중과(<a href="/column/111-multi-home-surcharge-resumed.html">칼럼 111</a>)가 <b>2027년과 2028년 두 해 동안 완화</b>됩니다. <b>2026년 12월 22일 공포된 개정 소득세법</b>의 내용입니다. 특히 <b>올해 12월에 집을 파셨거나 파실 분</b>은 신고 시기에 따라 세율이 달라질 수 있어 꼭 확인하셔야 합니다. 다만 완화 대상이 되는 주택의 요건은 <b>아직 시행령으로 정해지지 않았다</b>는 점을 먼저 말씀드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>중과 대상 주택 중 <b>보유기간 등을 고려해 대통령령으로 정하는 주택</b>은 2027년 양도 시 기본세율 <b>+5%p</b>(3주택 이상 등은 <b>+10%p</b>), 2028년 양도 시 <b>+10%p</b>(<b>+15%p</b>)만 더합니다(지금은 +20%p·+30%p).</li><li><b>2026년 5월 10일~12월 31일</b>에 양도한 그 주택을 <b>2027년 1월 1일 이후</b> 예정신고·확정신고하면 +5%p(+10%p)를 적용합니다.</li><li>어떤 주택이 대상인지는 <b>시행령 개정 전이라 확정되지 않았습니다</b>. 시행령이 나오면 다시 안내드리겠습니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제104조⑦⑧⑨, 법률 제22151호(2026. 12. 22. 공포) 부칙 제1조·제14조 / 2026-12-25 현행·공포 법령 기준 · 대상 주택 요건은 대통령령 위임으로 미확정)</div>
</div>

{{CARDNEWS}}
<div class="quote">"서울에 집이 두 채라 12월에 한 채를 팔았습니다. 중과세율이 내년부터 줄어든다는데 저도 해당되나요?"</div>

<h2>1. 연도별 세율은 이렇게 바뀝니다</h2>
<div class="tbl"><table>
<tr><th>양도 시기</th><th>조정대상지역 2주택 등<br>(제104조⑦1호·2호)</th><th>3주택 이상 등<br>(제104조⑦3호·4호)</th></tr>
<tr><td>2026.5.10.~2026.12.31. (현행)</td><td>기본세율 + 20%p</td><td>기본세율 + 30%p</td></tr>
<tr><td>└ 이 기간 양도분을 <b>2027.1.1. 이후 신고</b>하는 경우(부칙 제14조②)</td><td><b>+ 5%p</b></td><td><b>+ 10%p</b></td></tr>
<tr><td>2027.1.1.~2027.12.31. 양도</td><td><b>+ 5%p</b></td><td><b>+ 10%p</b></td></tr>
<tr><td>2028.1.1.~2028.12.31. 양도</td><td><b>+ 10%p</b></td><td><b>+ 15%p</b></td></tr>
<tr><td>2029년 이후 양도</td><td colspan="2">제104조⑧에 기간이 정해져 있지 않아 원칙(⑦항: +20%p·+30%p)으로 돌아갑니다</td></tr>
</table></div>
<p class="small">※ 완화 세율은 ⑦항 중과 대상 주택 <b>모두가 아니라</b> "보유기간 등을 고려하여 대통령령으로 정하는 주택"에만 적용됩니다(제104조⑧). 보유기간이 2년 미만이면 중과세율로 계산한 세액과 단기 보유 세율(60%·70%)로 계산한 세액 중 큰 금액입니다(제104조⑨). 기본세율은 6~45%입니다.</p>

<h2>2. 세금은 얼마나 달라질까요 (가상 사례)</h2>
<p>대통령령으로 정하는 완화 대상 주택에 해당한다고 가정하고, 양도소득 과세표준이 2억 원인 경우를 비교했습니다(지방소득세 별도).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>2주택 등</th><th>3주택 이상 등</th></tr>
<tr><td>기본세율만 적용한 세액</td><td>56,060,000원</td><td>56,060,000원</td></tr>
<tr><td>현행 중과(+20%p / +30%p)</td><td>96,060,000원</td><td>116,060,000원</td></tr>
<tr><td><b>2027년 양도 또는 2026.5.10. 이후 양도분 2027년 신고</b>(+5%p / +10%p)</td><td><b>66,060,000원</b></td><td><b>76,060,000원</b></td></tr>
<tr><td>2028년 양도(+10%p / +15%p)</td><td>76,060,000원</td><td>86,060,000원</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 과세표준을 같게 놓고 세율만 비교했으며, 장기보유특별공제 적용 여부 등은 반영하지 않았습니다.</p>

<h2>3. 올해 양도하신 분이 확인하실 것</h2>
<ul class="check">
<li>☐ <b>12월에 잔금</b>을 받으셨다면 양도세 예정신고 기한은 <b>2027년 2월 말</b>입니다. 2027년에 신고하게 되므로 부칙 제14조②의 대상이 될 수 있습니다.</li>
<li>☐ 5월~11월 양도분으로 <b>이미 2026년에 예정신고·납부</b>하신 경우 어떻게 되는지는 부칙 문언상 "이 법 시행 이후 예정신고 또는 확정신고를 하는 경우"로 되어 있어, 시행령·해석이 나온 뒤 확정신고·경정청구 가능 여부를 함께 검토하셔야 합니다.</li>
<li>☐ 내 집이 <b>완화 대상 주택</b>(보유기간 등 요건)인지는 시행령 개정안이 나와야 알 수 있습니다. 양도 계획이 있으시면 시행령 확인 후 진행하시는 것이 안전합니다.</li>
<li>☐ 조정대상지역 여부는 <b>양도일 현재</b> 기준입니다. 부산 지역의 지정·해제 이력은 <a href="/column/186-busan-adjusted-area-residence-requirement.html">칼럼 186</a>을 참고하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>보유 주택 전체 등기사항증명서</td><td>주택 수·취득일·소재지</td></tr>
<tr><td>매매계약서·잔금 영수증</td><td>양도일(잔금일)</td></tr>
<tr><td>이미 낸 예정신고서(있는 경우)</td><td>신고일·적용 세율</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.25 현행·공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f'''<div class="c bg-orange">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">2026.12.22. 공포 개정 소득세법</div><div class="t">다주택 중과<br>2년간 완화</div><div class="series">세법 개정 series 2편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">한○○ 고객님</div><div class="say">2주택인데 <span class="mk">12월에</span><br>한 채를 팔았어요.<br>저도 줄어드나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년에 신고하면<br><span class="hl">+5%p</span>가 될 수 있어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">연도별 세율 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2주택 / 3주택 이상</div><div class="h1" style="margin-top:8px">더하는 세율</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">현행(2026.5.10.~)<br><span style="color:#c0392b">+20%p / +30%p</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">2027년 양도<br><span style="color:#1f8a57">+5%p / +10%p</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">2028년 양도<br><span style="color:#1b5fa8">+10%p / +15%p</span></div></div>
</div>
{FT(3, True, '소득세법 제104조⑦⑧')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">중과 대상 주택이면<br>모두 완화 세율이<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! <b style="font-weight:900">보유기간 등 시행령 요건</b>을<br>갖춘 주택만이에요. 시행령은 아직 미정.</div>
{FT(4, True, '소득세법 제104조⑧')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">2주택·과세표준 2억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>현행 +20%p</small><b style="color:#ff5c8a;font-size:54px">9,606만</b></div><div class="op">→</div><div class="bx"><small>2027년 +5%p</small><b style="color:#2fa36b;font-size:54px">6,606만</b></div></div>
<div class="total" style="top:610px"><small>차이</small><b>3,000만 원</b><span>완화 대상 주택 가정 · 지방소득세 별도</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">신고 시기</b>도<br>꼭 확인하세요</div>
{FT(5, True, '소득세법 제55조·제104조, 부칙 제14조②')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">아직 정해지지 않은 것</div><div class="h1" style="margin-top:8px">확정 아님</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">완화 대상 주택<br><span style="color:#1f8a57">시행령 위임·미정</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">이미 2026년 신고분<br><span style="color:#1b5fa8">해석 확인 필요</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">양도 계획 있다면<br><span style="color:#c0392b">시행령 보고 결정</span></div></div>
</div>
{FT(6, True, '소득세법 제104조⑧·⑩')}</div>''',
CTA('다주택 양도라면', '<span class="hl">신고 시기</span>부터 상의하세요!', '2026.12.25'),
]
