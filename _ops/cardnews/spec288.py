import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 288
SLUG = 'amended-tax-invoice-reasons-dates'
CAT = '부가가치세'
DATE = '2026-12-11'
TITLE = '세금계산서를 잘못 발급하셨다면 — 수정세금계산서, 반품·계약해제·금액 변동은 사유 발생일로, 기재 착오는 처음 것을 취소하고 다시, 착오 외 사유는 확정신고기한 다음 날부터 1년 이내, 세무조사 통지 후에는 제한'
DESC = '이미 발급한 세금계산서에 반품·계약해제·공급가액 증감이 생기거나 금액·사업자등록번호 등이 잘못 적혔다면 수정세금계산서를 발급합니다. 반품은 환입일, 계약해제는 해제일, 공급가액 증감은 증감 사유 발생일을 작성일로 적고, 필요적 기재사항 착오는 처음 내용을 음(−)으로 취소한 뒤 바르게 다시 발급합니다. 착오 외의 사유는 확정신고기한 다음 날부터 1년 이내에만 가능하고, 세무조사 통지·해명안내를 받은 뒤에는 착오 수정이 제한됩니다. 부가가치세법 제32조, 시행령 제70조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '부가가치세법 제32조⑦, 시행령 제70조'
TAGS = ['수정세금계산서', '세금계산서', '부가세', '반품', '계약해제', '부산세무사']
ALTS = ['수정세금계산서 (표지)', '수정세금계산서 (상담 질문)', '수정세금계산서 (작성일)', '수정세금계산서 (O·X 퀴즈)', '수정세금계산서 (반품 사례)', '수정세금계산서 (착오 수정)', '수정세금계산서 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말이면 "세금계산서를 잘못 끊었는데 어떻게 고치나요?"라는 질문이 많아집니다. 수정세금계산서는 <b>왜 고치는지(사유)</b>에 따라 <b>작성일과 발급 방법</b>이 달라집니다. 2기 부가세 확정신고 전에 정리해 두시면 좋습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>반품·계약해제·공급가액 증감</b>은 그 사유가 생긴 날을 작성일로 해서 늘어난 금액(+) 또는 줄어든 금액(−)만 발급합니다.</li><li>금액·등록번호 등 <b>필요적 기재사항이 착오로 잘못 적혔다면</b> 처음 것을 (−)로 취소하고 바른 내용으로 다시 발급합니다.</li><li><b>착오 외의 사유</b>는 확정신고기한 다음 날부터 <b>1년 이내</b>에만 가능하고, <b>세무조사 통지·해명안내</b>를 받은 뒤에는 착오 수정이 제한됩니다.</li></ol>
<div class="small" style="margin-top:8px">(부가가치세법 제32조⑦, 시행령 제70조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"10월에 납품하고 세금계산서를 끊었는데, 11월에 일부가 반품됐어요. 처음 것을 취소해야 하나요?"</div>

<h2>1. 사유별 작성일과 발급 방법</h2>
<div class="tbl"><table>
<tr><th>사유</th><th>작성일</th><th>발급 방법</th></tr>
<tr><td>① 재화 <b>반품(환입)</b></td><td>환입된 날</td><td>비고란에 처음 작성일, 반품분 (−)</td></tr>
<tr><td>② <b>계약 해제</b>로 공급 안 됨</td><td>계약해제일</td><td>비고란에 처음 작성일, (−)</td></tr>
<tr><td>③ 계약 해지 등으로 <b>공급가액 증감</b></td><td>증감 사유 발생일</td><td>추가분 (+), 차감분 (−)</td></tr>
<tr><td>④ 과세기간 종료 후 25일 이내 <b>내국신용장·구매확인서</b></td><td>처음 작성일</td><td>영세율분 (+) 발급 + 처음 것 (−)</td></tr>
<tr><td>⑤ 필요적 기재사항 <b>착오</b></td><td>처음 공급분을 고쳐 발급</td><td>처음 것 (−) + 바른 내용 (+)</td></tr>
<tr><td>⑥ 필요적 기재사항 <b>착오 외 사유</b></td><td>처음 공급분을 고쳐 발급</td><td>확정신고기한 다음 날부터 <b>1년 이내</b>, (−) + (+)</td></tr>
<tr><td>⑦ 전자세금계산서 <b>이중 발급</b></td><td>처음 공급분을 고쳐 발급</td><td>중복분 (−)</td></tr>
<tr><td>⑧ 면세 등 <b>발급 대상 아닌 거래</b></td><td>처음 공급분을 고쳐 발급</td><td>처음 것 (−)</td></tr>
<tr><td>⑨ <b>세율을 잘못</b> 적용</td><td>처음 공급분을 고쳐 발급</td><td>처음 것 (−) + 바른 내용 (+)</td></tr>
</table></div>
<p class="small">※ (−)는 붉은 글씨 또는 음(陰)의 표시를 말합니다. 전자세금계산서는 홈택스·발급 프로그램의 수정 사유를 선택하면 위 방식대로 작성됩니다(시행령 제70조①).</p>

<h2>2. 사례로 보겠습니다(가상)</h2>
<p>2026년 10월 5일 공급가액 1,000만 원(부가세 100만 원)을 납품하고 세금계산서를 발급했는데, 11월 20일 200만 원어치가 반품됐습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>작성일</th><th>공급가액</th><th>세액</th></tr>
<tr><td>처음 세금계산서</td><td>2026.10.5.</td><td>10,000,000</td><td>1,000,000</td></tr>
<tr><td>수정세금계산서(환입)</td><td>2026.11.20.</td><td>−2,000,000</td><td>−200,000</td></tr>
<tr><td>2기 과세기간 반영 합계</td><td></td><td><b>8,000,000</b></td><td><b>800,000</b></td></tr>
</table></div>
<p>처음 세금계산서를 통째로 취소하는 것이 아니라 <b>반품된 만큼만 (−)</b>로 발급하고, 작성일은 반품된 날입니다. 반품이 다음 과세기간에 생기면 그 과세기간 신고에 반영됩니다.</p>

<h2>3. 착오 수정이 제한되는 경우</h2>
<p>⑤ 착오, ⑥ 착오 외 사유, ⑨ 세율 착오로 수정하는 경우라도, 과세표준이나 세액이 <b>경정될 것을 미리 알고</b> 있는 다음 경우에는 수정세금계산서를 발급할 수 없습니다(시행령 제70조①5호).</p>
<ul class="check">
<li>☐ <b>세무조사 통지</b>를 받은 경우</li>
<li>☐ 세무공무원이 과세자료 수집·민원 처리 등을 위해 <b>현지출장·확인업무</b>에 착수한 경우</li>
<li>☐ 세무서로부터 <b>과세자료 해명안내 통지</b>를 받은 경우</li>
<li>☐ 그 밖에 이와 유사한 경우</li>
</ul>
<p>잘못을 알았을 때 <b>바로</b> 고치는 것이 가장 좋습니다. 세금계산서를 늦게 발급하거나 사실과 다르게 발급하면 가산세가 붙을 수 있습니다(<a href="/column/246-tax-invoice-late-issuance-penalty.html">칼럼 246</a>).</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>처음 발급한 세금계산서</td><td>작성일, 공급가액, 기재 내용</td></tr>
<tr><td>반품·해제·정산 서류(계약서, 합의서)</td><td>사유와 사유 발생일</td></tr>
<tr><td>세무서 안내문(받은 경우)</td><td>수정 가능 여부</td></tr>
</table></div>
<p>수정세금계산서는 작성일 하나만 틀려도 신고 과세기간이 달라집니다. 헷갈리시면 발급 전에 편하게 물어봐 주세요. 2기 확정신고 일정은 <a href="/column/272-vat-second-half-final-return-2027.html">칼럼 272</a>를 참고해 주세요.</p>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
f'''<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세금계산서 잘못 끊으셨다면</div><div class="t">수정세금계산서<br>이렇게 쓰세요</div><div class="series">부가세·기타 series 20편</div></div>
{FT(1, False)}</div>''',
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">사장님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">서○○ 사장님</div><div class="say">11월에 <span class="mk">반품</span>됐어요<br>처음 것을<br>취소하나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">반품분만 (−)로<br><span class="hl">반품일 작성</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">작성일 보기 →</div>
{FT(2, False)}</div>''',
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">사유에 따라 달라요</div><div class="h1" style="margin-top:8px">작성일</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">반품·계약해제<br><span style="color:#c0392b">반품일·해제일</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">공급가액 증감<br><span style="color:#1b5fa8">증감 사유 발생일</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">기재사항 착오<br><span style="color:#1f8a57">취소 후 다시 발급</span></div></div>
</div>
{FT(3, True, '부가가치세법 시행령 제70조①')}</div>''',
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">세무조사 통지를<br>받은 뒤에도 착오분<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">수정 발급 가능?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 조사 통지·해명안내 후에는<br><b style="font-weight:900">착오 수정이 제한</b>돼요.</div>
{FT(4, True, '부가가치세법 시행령 제70조①5호')}</div>''',
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">10.5. 납품 → 11.20. 일부 반품 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">반품 수정</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>처음 공급가액</small><b style="color:#2fa36b">1,000만</b></div><div class="op">−</div><div class="bx"><small>반품(11.20.)</small><b style="color:#ff5c8a">200만</b></div></div>
<div class="total" style="top:610px"><small>2기 과세기간 반영 공급가액</small><b>800만 원</b><span>세액 100만 → 80만 원</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">포인트</b><br>· 반품분만 (−) 발급<br>· 비고란에 처음 작성일</div>
{FT(5, True, '부가가치세법 시행령 제70조①1호')}</div>''',
f'''<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">잘못 적었을 때</div><div class="h1" style="margin-top:8px">착오 수정</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">처음 것 (−) 취소<br><span style="color:#1f8a57">바른 내용 (+) 발급</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">착오 외 사유<br><span style="color:#1b5fa8">확정신고기한 후 1년 내</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">이중 발급·면세 거래<br><span style="color:#c0392b">(−)로 취소</span></div></div>
</div>
{FT(6, True, '부가가치세법 시행령 제70조①5~9호')}</div>''',
_S217['CARDS'][6].replace('공익 출연 전에', '확정신고 전에').replace('<span class="hl">기한</span> 확인!', '<span class="hl">세금계산서</span> 점검!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
