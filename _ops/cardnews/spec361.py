import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 361
SLUG = 'capital-area-house-sale-relocation-reduction-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '수도권 집 한 채를 팔고 지방으로 이사하신다면 — 2027년부터 양도세 감면 신설, 60세 이상은 50%(한도 5억 원), 60세 미만도 지방 주택을 사서 이주하면 25%(한도 2억 원), 2028년 양도는 30%·15%'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제71조의3이 신설되어 수도권 주택 1채만 가진 1세대가 2027년 1월 1일부터 2028년 12월 31일까지 특수관계인 외의 자에게 그 집을 팔고 양도일 전후 6개월 안에 수도권 밖 등으로 이주하면 양도소득세를 감면합니다. 60세 이상(①): 보유 중 거주 5년 이상·양도일 현재 2년 이상 계속 거주, 본인·배우자 이주 → 2027년 50%(한도 5억 원), 2028년 30%(3억 원). 그 밖(②): 같은 거주 요건 + 수도권 밖 주택 취득 후 이주 → 2027년 25%(2억 원), 2028년 15%(1억 원). 5년 안에 수도권 주택 취득·재이주 등은 추징. 세부 요건은 대통령령. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제71조의3(2027.1.1. 시행) — 수도권 밖으로 이주하는 고령자 등의 수도권주택 양도소득세 감면'
TAGS = ['양도소득세감면', '수도권주택', '지방이주', '은퇴', '2027세법개정', '부산세무사']
ALTS = ['수도권주택 양도 감면 (표지)', '수도권주택 양도 감면 (상담 질문)', '수도권주택 양도 감면 (감면율)', '수도권주택 양도 감면 (O·X 퀴즈)', '수도권주택 양도 감면 (계산 예시)', '수도권주택 양도 감면 (추징)', '수도권주택 양도 감면 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
은퇴 후 서울·경기 집을 정리하고 부산이나 고향으로 내려오시려는 분들께 반가운 소식입니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>에 <b>"수도권 밖으로 이주하는 고령자 등의 수도권주택에 대한 양도소득세 감면"</b>(제71조의3)이 새로 생겼습니다. <b>수도권 주택 한 채만 가진 1세대</b>가 <b>2027년 1월 1일부터 2028년 12월 31일까지</b> 그 집을 팔고 지방 등으로 이주하면 양도소득세를 깎아 줍니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>60세 이상</b>: 수도권 집에서 보유 중 <b>5년 이상</b>, 양도일 현재 <b>2년 이상 계속</b> 거주 + 양도일 전후 6개월 안에 본인·배우자가 수도권 밖 등으로 이주 → <b>2027년 양도 50%(한도 5억 원)</b>, 2028년 양도 30%(3억 원).</li><li><b>60세 미만</b>도 같은 거주 요건 + 수도권 밖 등에 <b>주택을 취득해 이주</b>하면 <b>2027년 25%(2억 원)</b>, 2028년 15%(1억 원).</li><li>1세대가 그 집 외에 다른 주택·입주권·분양권이 없어야 하고(이주용 주택은 예외), <b>5년 안에 수도권 주택을 사거나 다시 이주</b>하면 감면세액과 이자상당액을 냅니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제71조의3, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"서울 아파트를 팔고 부산으로 내려가려는데, 양도세가 꽤 나와서요. 지방 이주하면 깎아 준다는 게 사실인가요?"</div>

<h2>1. 감면 요건과 감면율</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>① 60세 이상</th><th>② 그 밖의 경우</th></tr>
<tr><td>나이</td><td>양도일 현재 60세 이상(배우자 나이·공동소유 등 시행령 예외)</td><td>제한 없음</td></tr>
<tr><td>주택 수</td><td colspan="2">1세대가 그 수도권주택 1채 외에 다른 주택·조합원입주권·분양권이 없을 것(이주를 위해 취득하는 시행령 주택은 예외)</td></tr>
<tr><td>거주</td><td colspan="2">보유기간 중 거주 5년 이상 + 양도일 현재 2년 이상 계속 거주(양도 전 이주 등 시행령 예외)</td></tr>
<tr><td>이주</td><td>양도일 전후 6개월 안에 본인 및 배우자가 수도권 밖 등(시행령 지역)으로 이주</td><td>양도일 전후 6개월 안에 수도권 밖 등의 <b>주택을 취득</b>하고 본인 및 배우자가 그 집으로 이주</td></tr>
<tr><td>2027년 양도</td><td><b>50%</b>, 한도 5억 원</td><td><b>25%</b>, 한도 2억 원</td></tr>
<tr><td>2028년 양도</td><td>30%, 한도 3억 원</td><td>15%, 한도 1억 원</td></tr>
</table></div>
<p class="small">※ 특수관계인(시행령)에게 파는 경우는 제외됩니다. 한도는 지분과 관계없이 집 한 채 기준이며, 공동소유이면 지분 비율로 나눕니다. ①과 ②는 중복 적용하지 않습니다. 1세대1주택 비과세가 되는 부분은 원래 세금이 없으므로, 실제 혜택은 주로 고가주택(양도가액 12억 원 초과) 과세분 등에서 생깁니다. 수도권주택의 범위, 이주 지역 등은 시행령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 공포되지 않았습니다.</p>

<h2>2. 이런 경우 감면세액을 다시 냅니다</h2>
<div class="tbl"><table>
<tr><th>추징 사유</th><th>납부 기한</th></tr>
<tr><td>양도일 후 6개월까지 이주(또는 주택 취득·이주) 요건을 채우지 못한 경우</td><td rowspan="4">사유 발생일이 속하는 달의 말일부터 <b>2개월 이내</b>, 이자상당액 포함</td></tr>
<tr><td>양도일부터 5년 이내에 본인·배우자가 수도권의 시행령 주택을 취득한 경우</td></tr>
<tr><td>양도일부터 5년 이내에 본인·배우자가 시행령 수도권 지역으로 다시 이주한 경우</td></tr>
<tr><td>양도 당시 1세대 구성원이 5년 이내에 그 집을 다시 취득한 경우</td></tr>
</table></div>
<p class="small">※ 사망 등 시행령으로 정하는 사유는 추징하지 않습니다.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>양도소득세 산출세액</th><th>① 2027년 50%</th><th>② 2027년 25%</th><th>① 2028년 30%</th><th>② 2028년 15%</th></tr>
<tr><td>1억 원</td><td><b>5,000만 원</b></td><td>2,500만 원</td><td>3,000만 원</td><td>1,500만 원</td></tr>
<tr><td>12억 원</td><td>5억 원(한도)</td><td>2억 원(한도)</td><td>3억 원(한도)</td><td>1억 원(한도)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세·농어촌특별세 등은 별도입니다. 같은 집이라도 2027년에 파느냐 2028년에 파느냐에 따라 감면율이 크게 다릅니다.</p>

<h2>4. 계획 세우실 때</h2>
<ul class="check">
<li>☐ <b>양도일(잔금일)</b>이 2027년인지 2028년인지에 따라 감면율이 50%·30%(또는 25%·15%)로 달라집니다.</li>
<li>☐ 이사 시기를 <b>양도일 전후 6개월</b> 안에 맞추고, 전입신고 등 이주 증빙을 남기세요.</li>
<li>☐ 다른 주택·분양권·입주권이 있으면 대상이 아닙니다. 자녀 세대와 세대 구성도 확인하세요.</li>
<li>☐ 5년 안에 다시 수도권에 집을 사거나 돌아가면 감면세액을 내야 합니다.</li>
<li>☐ 시행령에서 정할 수도권주택·이주 지역 범위를 꼭 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>등기부등본·매매계약서</td><td>취득일·양도가액·잔금일</td></tr>
<tr><td>주민등록초본(주소 이력)</td><td>거주기간 5년·2년</td></tr>
<tr><td>세대원 주택 보유 현황</td><td>1주택 요건</td></tr>
<tr><td>이주 예정지·주택 계약 자료</td><td>이주 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-sunset">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffd0e0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-thumb.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">수도권 집 팔고 지방으로</div><div class="t">양도세 최대 50%<br>감면 신설</div><div class="series">양도세 절세 series 41편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">은퇴 준비 중인 분의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">정○○ 님</div><div class="say">서울 집 팔고<br>부산 가면<br><span class="mk">감면되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">최대 50%</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">감면율 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027 → 2028년 양도</div><div class="h1" style="margin-top:8px">감면율·한도</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">60세 이상 + 이주<br><span style="color:#c0392b">50% → 30%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">지방 주택 취득 + 이주<br><span style="color:#1b5fa8">25% → 15%</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">한도<br><span style="color:#1f8a57">5억·2억 → 3억·1억</span></div></div>
</div>
{FT(3, True, '조특법 제71조의3①~③')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">수도권 집을 팔고<br>2년 뒤 이사해도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">감면된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 양도일 전후<br><b style="font-weight:900">6개월 안에 이주</b>해야 해요.</div>
{FT(4, True, '조특법 제71조의3①4호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">산출세액 1억 원, 60세 이상 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">감면세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년 양도</small><b style="color:#2fa36b;font-size:58px">5,000만</b></div><div class="op">→</div><div class="bx"><small>2028년 양도</small><b style="color:#ff5c8a;font-size:58px">3,000만</b></div></div>
<div class="total" style="top:610px"><small>60세 미만(지방 주택 취득)</small><b>2,500만 원</b><span>2027년 25%</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">양도일(잔금일)<br><b style="color:#e0463c">연도가 중요해요</b></div>
{FT(5, True, '조특법 제71조의3①②')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이런 경우엔</div><div class="h1" style="margin-top:8px">감면세액 추징</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">6개월 안 이주 실패<br><span style="color:#c0392b">요건 미충족</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">수도권 주택 취득<br><span style="color:#1b5fa8">5년 이내</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">수도권 재이주<br><span style="color:#1f8a57">5년 이내</span></div></div>
</div>
{FT(6, True, '조특법 제71조의3④⑤')}</div>""",
CTA('수도권 집 정리하고 이주,', '<span class="hl">잔금일·이사일</span>부터 상담!', '2026.12.25'),
]
