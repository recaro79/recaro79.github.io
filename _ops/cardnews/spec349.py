import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 349
SLUG = 'crypto-inheritance-gift-bulk-inquiry-2027'
CAT = '상속세'
DATE = '2026-12-25'
TITLE = '돌아가신 부모님 코인, 상속세 신고에서 빠뜨리면 안 됩니다 — 2027년부터 국세청이 상속·증여세 조사 때 가상자산 거래소에 일괄 조회, 코인은 상속개시일 전후 각 1개월 일평균가액의 평균으로 평가'
DESC = '2026년 12월 22일 공포된 개정 상속세 및 증여세법(법률 제22150호) 제83조②가 신설되어 2027년 1월 1일부터 국세청장은 세무서장등이 상속세·증여세를 결정·경정하기 위해 조사하는 경우 가상자산사업자에게 피상속인·상속인·증여자·수증자 등의 가상자산 과세자료를 일괄 조회할 수 있고, 가상자산사업자는 지체 없이 제출해야 합니다. 가상자산 평가는 제65조②·시행령 제60조②(국세청장 고시 사업자 거래분은 평가기준일 전·이후 각 1개월 일평균가액의 평균). 2026-12-25 공포 법령 기준.'
OGDESC = '상속세 및 증여세법 제83조②③(2027.1.1. 시행), 제65조②, 시행령 제60조②'
TAGS = ['가상자산상속', '코인상속세', '상속세', '증여세', '2027세법개정', '부산세무사']
ALTS = ['코인 상속 2027 (표지)', '코인 상속 2027 (상담 질문)', '코인 상속 2027 (바뀌는 것)', '코인 상속 2027 (O·X 퀴즈)', '코인 상속 2027 (평가 예시)', '코인 상속 2027 (챙길 것)', '코인 상속 2027 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
요즘 상속 상담을 하다 보면 "아버지가 코인을 좀 하셨던 것 같은데, 그것도 상속재산인가요?"라는 질문을 자주 받습니다. 네, <b>가상자산(코인)도 상속재산</b>이고 증여하면 <b>증여재산</b>입니다. 여기에 더해 <b>2026년 12월 22일 공포된 개정 상속세 및 증여세법</b>으로 <b>2027년 1월 1일</b>부터는 국세청이 상속세·증여세 조사 때 <b>가상자산 거래소(가상자산사업자)에 과세자료를 한꺼번에 조회</b>할 수 있게 되었습니다. 지금까지 금융회사에만 하던 <b>금융재산 일괄 조회</b>가 코인까지 넓어진 것입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>2027년 1월 1일부터</b> 상속세·증여세를 결정·경정하기 위해 조사하는 경우, 국세청장은 <b>가상자산사업자</b>에게 피상속인·상속인 등의 <b>가상자산 과세자료를 일괄 조회</b>할 수 있고, 사업자는 <b>지체 없이</b> 내야 합니다.</li><li>코인은 국세청장이 고시한 거래소에서 거래되면 <b>평가기준일(상속개시일·증여일) 전·이후 각 1개월</b> 동안 거래소가 공시한 <b>일평균가액의 평균</b>으로 평가합니다.</li><li>신고 때 <b>거래소 계정·지갑</b>을 빠짐없이 찾아 넣는 것이 가장 확실한 대비입니다.</li></ol>
<div class="small" style="margin-top:8px">(상속세 및 증여세법 제83조②~④·제65조②, 같은 법 시행령 제60조②, 법률 제22150호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"아버지 휴대폰에 코인 앱이 있던데, 얼마 안 되면 그냥 신고 안 해도 되지 않을까요?"</div>

<h2>1. 무엇이 바뀌나요 — 일괄 조회 대상이 코인까지</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2026년까지</th><th>2027년 1월 1일부터</th></tr>
<tr><td>조회 대상 기관</td><td>금융회사등(은행·증권사 등)</td><td>금융회사등 + <b>가상자산사업자</b></td></tr>
<tr><td>조회 대상 자료</td><td>금융재산 과세자료</td><td>금융재산 + <b>가상자산 과세자료</b></td></tr>
<tr><td>조회할 수 있는 경우</td><td colspan="2">세무서장등이 상속세·증여세를 결정·경정하기 위해 조사하는 경우</td></tr>
<tr><td>조회 대상자</td><td colspan="2">상속세·증여세 탈루 혐의가 있다고 인정되는 자, 제85조①을 적용받는 피상속인·상속인 또는 증여자·수증자</td></tr>
<tr><td>방법</td><td colspan="2">피상속인등의 인적사항·사용 목적·요구 자료 내용을 적은 <b>문서로 요구</b>, 받은 기관은 <b>지체 없이 제출</b></td></tr>
</table></div>

<h2>2. 코인은 이렇게 평가합니다</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>평가 방법</th></tr>
<tr><td>국세청장이 고시하는 가상자산사업자의 사업장에서 거래되는 가상자산</td><td>평가기준일 <b>전·이후 각 1개월</b> 동안 그 사업자가 공시하는 <b>일평균가액의 평균액</b></td></tr>
<tr><td>그 밖의 가상자산</td><td>다른 사업자 등이 공시하는 거래일의 일평균가액 또는 종료시각 시세가액 등 합리적으로 인정되는 가액</td></tr>
</table></div>
<p class="small">※ 상속세 및 증여세법 시행령 제60조②. 상장주식·가상자산 증여 평가는 <a href="/column/102-listed-stock-crypto-gift-valuation.html">칼럼 102</a>에도 정리해 두었습니다. 해외 거래소 계정은 해외금융계좌 신고 대상인지도 함께 보셔야 합니다(<a href="/column/241-overseas-financial-account-reporting.html">칼럼 241</a>).</p>

<h2>3. 평가 예시 (가상 사례)</h2>
<p>아버지가 국세청 고시 거래소에 코인 1개를 남기고 돌아가셨고, 상속개시일 <b>전 1개월(31일)</b> 일평균가액의 평균이 9,000만 원, <b>이후 1개월(30일)</b> 평균이 1억 원이었다고 가정하겠습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>금액</th></tr>
<tr><td>전 1개월 일평균가액 합계</td><td>9,000만 원 × 31일</td><td>27억 9,000만 원</td></tr>
<tr><td>이후 1개월 일평균가액 합계</td><td>1억 원 × 30일</td><td>30억 원</td></tr>
<tr><td>평가액(61일 평균)</td><td>57억 9,000만 원 ÷ 61일</td><td><b>약 9,491만 8,032원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다(원 미만 절사). 실제로는 거래소가 날마다 공시한 일평균가액을 그대로 더해 평균을 냅니다. 상속개시일 하루의 시세가 아니라 두 달 평균이라는 점이 핵심입니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 휴대폰 앱, 이메일 가입 안내, 은행 입출금 내역(거래소 이체)으로 <b>거래소 계정</b>이 있는지 확인하세요.</li>
<li>☐ 개인 지갑에 보관한 코인도 상속재산입니다. 지갑 주소와 보유 내역을 정리하세요.</li>
<li>☐ 상속개시일 <b>이후 1개월</b>까지의 시세가 평가에 들어가므로, 신고서는 그 이후에 확정할 수 있습니다.</li>
<li>☐ 돌아가시기 전 코인을 팔아 현금을 인출했다면 사망 전 인출금 추정(<a href="/column/32-inheritance-tax-after-filing.html">칼럼 32</a>)도 함께 보셔야 합니다.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>거래소별 잔고·거래내역(상속인 조회 신청분)</td><td>보유 수량·평가</td></tr>
<tr><td>피상속인 계좌 입출금 내역</td><td>거래소 이체·인출</td></tr>
<tr><td>가족관계증명서·사망진단서</td><td>상속인·상속개시일</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffd27a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9ec5ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">부모님이 남기신 코인</div><div class="t">2027년부터<br>거래소 일괄 조회</div><div class="series">세법 개정 series 21편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">상속인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">최○○ 님</div><div class="say">아버지 코인,<br>얼마 안 되면<br><span class="mk">빼도 되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">코인도<br><span class="hl">상속재산</span>이에요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1.부터</div><div class="h1" style="margin-top:8px">일괄 조회 대상</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">금융회사<br><span style="color:#1f8a57">지금도 조회</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">가상자산사업자<br><span style="color:#c0392b">새로 추가</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">제출 시기<br><span style="color:#1b5fa8">지체 없이</span></div></div>
</div>
{FT(3, True, '상증법 제83조②③')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">코인은 돌아가신 날<br>하루 시세로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">평가한다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 전·이후 각 1개월<br><b style="font-weight:900">일평균가액의 평균</b>이에요.</div>
{FT(4, True, '상증령 제60조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">코인 1개 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">상속 평가액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>전 1개월 평균</small><b style="color:#2fa36b;font-size:58px">9,000만</b></div><div class="op">+</div><div class="bx"><small>이후 1개월 평균</small><b style="color:#ff5c8a;font-size:58px">1억</b></div></div>
<div class="total" style="top:610px"><small>61일 평균</small><b>약 9,492만 원</b><span>(9,000만×31 + 1억×30) ÷ 61</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">하루 시세가<br><b style="color:#e0463c">아니라 두 달 평균</b></div>
{FT(5, True, '상증법 제65조②, 상증령 제60조②')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">신고 전에</div><div class="h1" style="margin-top:8px">이것만 찾으세요</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">거래소 계정<br><span style="color:#1f8a57">앱·이메일·이체내역</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">개인 지갑<br><span style="color:#1b5fa8">주소·보유 내역</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사망 전 매도<br><span style="color:#c0392b">인출금도 확인</span></div></div>
</div>
{FT(6, True, '상증법 제65조②·제83조')}</div>""",
CTA('코인 상속,', '<span class="hl">빠짐없이</span> 신고하세요!', '2026.12.25'),
]
