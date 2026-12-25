import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 421
SERIES = '34'
SLUG = 'e-filing-e-notice-tax-credit-reduced-2027'
CAT = '국세기본법·기타'
DATE = '2026-12-25'
TITLE = '홈택스로 직접 신고하면 깎아 주던 세금, 이렇게 줄었습니다 — 종합소득세·법인세 1만 원·부가세 5천 원(2026.2.27. 이후 신고분), 고지서 전자송달 1건당 1천 원 공제는 2027년 송달분부터 폐지'
DESC = '조세특례제한법 제104조의8과 시행령 제104조의5에 따라 납세자가 직접 전자신고하면 종합소득세 확정신고·법인세 신고는 1만 원, 양도소득세 예정신고는 2만 원, 부가가치세 확정신고는 5천 원을 공제합니다. 2026.2.27. 개정 시행령으로 종전 2만 원(종소·법인)·1만 원(부가)에서 줄었고, 이 영 시행 이후 전자신고분부터 적용합니다(부칙 제36127호 제25조). 납부고지서를 전자송달로 받으면 1건당 1천 원을 공제하던 제도(같은 조 제5항·제6항)는 2026.12.22. 개정으로 삭제되어 2027.1.1. 시행되며, 그 전에 전자송달된 고지서는 종전 규정에 따릅니다(법률 제22152호 부칙 제62조). 2026-12-25 현행 법령 기준.'
OGDESC = '조특법 제104조의8(2027.1.1. 시행본 대조), 시행령 제104조의5, 부칙 제36127호 제25조·제22152호 제62조'
TAGS = ['전자신고세액공제', '전자고지', '홈택스', '세법개정', '개인사업자', '부산세무사']
ALTS = ['전자신고·전자고지 세액공제 (표지)', '전자신고·전자고지 세액공제 (상담 질문)', '전자신고·전자고지 세액공제 (공제 금액)', '전자신고·전자고지 세액공제 (O·X 퀴즈)', '전자신고·전자고지 세액공제 (계산 예시)', '전자신고·전자고지 세액공제 (확인할 점)', '전자신고·전자고지 세액공제 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
홈택스로 직접 신고하시는 사장님들은 신고서 끝에 <b>"전자신고 세액공제"</b>가 붙는 것을 보셨을 겁니다. 또 세무서 고지서를 종이 대신 <b>전자송달(모바일·이메일)</b>로 받겠다고 신청하면 고지서 1장마다 1천 원을 빼 주었습니다. 이 두 가지가 <b>2026년과 2027년에 걸쳐 줄거나 없어집니다</b>. 금액은 크지 않지만, 고지서를 받아 보시고 "왜 1천 원이 안 빠졌지?" 하실 수 있어 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>직접 전자신고 세액공제는 <b>2026.2.27. 이후 신고분</b>부터 종합소득세·법인세 <b>2만 → 1만 원</b>, 부가가치세 <b>1만 → 5천 원</b>으로 줄었습니다. 양도소득세 예정신고는 <b>2만 원</b> 그대로입니다.</li><li>고지서 <b>전자송달 세액공제</b>(1건당 1천 원)는 <b>2027.1.1.부터 폐지</b>됩니다. 2026년까지 전자송달된 고지서는 종전대로 공제됩니다.</li><li>전자송달 자체는 계속 신청할 수 있으니 고지서를 놓치지 않도록 그대로 두셔도 됩니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제104조의8, 시행령 제104조의5, 시행령 부칙 제36127호 제25조, 법률 제22152호 부칙 제62조 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부가세 예정고지서를 카카오톡으로 받으면 천 원씩 깎아 준다고 해서 신청했는데, 내년에도 계속 깎아 주나요?"</div>

<h2>1. 직접 전자신고 세액공제 금액</h2>
<div class="tbl"><table>
<tr><th>신고</th><th>2026.2.26.까지 신고</th><th>2026.2.27. 이후 신고</th></tr>
<tr><td>종합소득세 확정신고</td><td>2만 원</td><td><b>1만 원</b></td></tr>
<tr><td>(연말정산 등으로 신고 의무가 없는 분이 확정신고한 경우)</td><td>추가 납부·환급 결정세액과 1만 원 중 적은 금액</td><td>추가 납부·환급 결정세액과 <b>5천 원</b> 중 적은 금액</td></tr>
<tr><td>양도소득세 예정신고</td><td>2만 원</td><td><b>2만 원</b>(변동 없음)</td></tr>
<tr><td>법인세 신고</td><td>2만 원</td><td><b>1만 원</b></td></tr>
<tr><td>부가가치세 확정신고(간이과세자 신고 포함)</td><td>1만 원</td><td><b>5천 원</b></td></tr>
</table></div>
<p class="small">※ 시행령 제104조의5②④, 부칙 제36127호 제25조. 납부할 세액이 음수가 되면 없는 것으로 봅니다(조특법 제104조의8①). 매출·매입이 없는 일반과세자의 부가세 신고는 공제 대상이 아닙니다(같은 조 ②). 세무사가 대리해 전자신고하면 이 공제는 납세자가 아니라 대리한 세무사 쪽에서 한도 안에서 받습니다(같은 조 ③④).</p>

<h2>2. 고지서 전자송달 세액공제 폐지</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>2026년까지</th><th>2027.1.1. 이후</th></tr>
<tr><td>대상 고지</td><td>종합소득세 중간예납(11월), 부가세 예정고지(4·10월), 정부가 결정하는 국세(종부세 등) 고지</td><td rowspan="2"><b>공제 없음</b>(제104조의8⑤⑥ 삭제)</td></tr>
<tr><td>공제액</td><td>고지서 <b>1건당 1천 원</b>(신청한 달의 다음다음 달 이후 송달분부터)</td></tr>
</table></div>
<p class="small">※ 2027.1.1. 전에 전자송달된 고지서의 공제는 종전 규정에 따릅니다(법률 제22152호 부칙 제62조). 전자송달 신청(국세기본법 제8조) 자체는 그대로 유지됩니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<p>개인 일반과세자 사장님이 1년 동안 홈택스로 <b>직접</b> 종합소득세 확정신고 1번, 부가세 확정신고 2번을 하고, 고지서 3건(부가세 예정고지 2건·중간예납 1건)을 전자송달로 받는 경우입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>예전(2026.2.26.까지 기준)</th><th>2027년부터</th></tr>
<tr><td>종합소득세 전자신고</td><td>2만 원</td><td>1만 원</td></tr>
<tr><td>부가세 전자신고 × 2</td><td>2만 원</td><td>1만 원</td></tr>
<tr><td>전자송달 × 3</td><td>3천 원</td><td>0원</td></tr>
<tr><td><b>합계</b></td><td><b>4만 3천 원</b></td><td><b>2만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 검산한 가상 사례입니다.</p>

<h2>4. 확인하실 점</h2>
<ul>
<li>금액은 작아졌지만 <b>기한 내 신고·납부</b>로 가산세를 피하는 것이 훨씬 중요합니다(<a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>).</li>
<li>부가세 예정고지 대신 실적대로 내는 방법은 <a href="/column/407-vat-preliminary-notice-vs-preliminary-return.html">칼럼 407</a>, 11월 중간예납은 <a href="/column/31-income-tax-interim-prepayment.html">칼럼 31</a>을 보세요.</li>
<li>전자송달을 해지하면 종이 고지서가 다시 우편으로 옵니다. 주소가 자주 바뀌는 분은 전자송달을 유지하시는 편이 고지서를 놓치지 않는 데 도움이 됩니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 홈택스 <b>전자송달 신청 상태</b> 확인(고지서를 어디로 받는지)</li>
<li>☐ 2027년 1월 부가세 확정신고(2026년 2기)부터 공제 금액 5천 원 반영 확인</li>
<li>☐ 고지서 납부기한을 휴대폰 일정에 등록</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>최근 신고서 접수증</td><td>전자신고 세액공제 반영</td></tr>
<tr><td>고지서(전자송달 내역)</td><td>공제 적용 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe08a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">홈택스 직접 신고·전자고지</div><div class="t">깎아 주던 세금<br>줄었어요</div><div class="series">부가세·기타 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">강○○ 사장님</div><div class="say">고지서를 카톡으로 받으면<br>천 원 깎아 준다던데<br><span class="mk">내년에도 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터는<br><span class="hl">공제가 없어져요</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">금액 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2026.2.27. 이후 신고분</div><div class="h1" style="margin-top:8px">직접 전자신고 공제</div></div>
<div class="tiles" style="top:380px">
 <div class="tile t-blue"><div class="who">종합소득세</div><div class="amt" style="font-size:60px">1만<small>원</small></div></div>
 <div class="tile t-blue"><div class="who">법인세</div><div class="amt" style="font-size:60px">1만<small>원</small></div></div>
 <div class="tile t-green"><div class="who">부가가치세</div><div class="amt" style="font-size:60px">5천<small>원</small></div></div>
 <div class="tile t-red"><div class="who">양도세 예정신고</div><div class="amt" style="font-size:60px">2만<small>원</small></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:30px;font-weight:700;color:#fff">종전: 종소·법인 2만 원, 부가 1만 원</div>
{FT(3, True, '조특법 시행령 제104조의5②④')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 12월에 전자송달로<br>받은 고지서도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">공제가 없다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 전에 송달된 고지서는<br><b style="font-weight:900">종전대로 1천 원 공제</b></div>
{FT(4, True, '법률 제22152호 부칙 제62조')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">개인사업자 1년 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">공제 합계 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>예전 기준</small><b style="font-size:54px">4.3만</b></div><div class="op">→</div><div class="bx"><small>2027년부터</small><b style="color:#2fa36b;font-size:54px">2만</b></div></div>
<div class="total" style="top:610px"><small>종소 1번·부가 2번·고지 3건</small><b>2만 3천 원 감소</b><span>금액보다 기한 내 신고가 중요!</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">세무사 대리 신고분은<br><b style="color:#e0463c">세무사 쪽 공제</b></div>
{FT(5, True, '조특법 제104조의8')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">알아 두세요</div><div class="h1" style="margin-top:8px">확인할 점</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">전자송달 신청은<br><span style="color:#1b5fa8">계속 유지 가능</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">매출·매입 없는 부가세 신고<br><span style="color:#1f8a57">공제 대상 아님</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">가산세 피하는 게<br><span style="color:#c0392b">훨씬 큰 절세</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">고지서 납부기한을 꼭 챙기세요!</div>
{FT(6, True, '조특법 제104조의8②, 국세기본법 제8조')}</div>""",
CTA('신고·고지서 관리가 번거로우시다면,', '<span class="hl">기한 관리</span>부터 함께!', '2026.12.25'),
]
