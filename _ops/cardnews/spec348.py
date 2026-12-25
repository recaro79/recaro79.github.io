import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 348
SLUG = 'public-purchase-rental-land-sale-reduction-2028'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '공공매입임대주택을 지을 사업자에게 땅을 파신다면 — 양도세 감면이 10%에서 15%로 늘고 2028년 말까지 연장, 2026년 8월 13일 이후 판 땅도 2027년에 신고하면 15%, 대신 연 2억 원·5년 3억 원 감면 한도'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제97조의10으로 공공주택사업자와 공공매입임대주택 건설·양도 약정을 맺은 주택건설사업자에게 주택 건설용 토지를 양도하는 경우 양도소득세 감면율이 10%에서 15%로 오르고 기한이 2028년 12월 31일 양도분까지로 연장됩니다(2027.1.1. 이후 양도분, 2026.8.13.~12.31. 양도분도 2027년 이후 예정·확정신고하면 적용 가능, 부칙 제59조). 대신 제133조② 수용 감면과 같은 종합한도(과세기간별 2억 원, 5개 과세기간 3억 원)에 포함됩니다(부칙 제35조). 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제97조의10①·제133조②(2027.1.1. 시행), 법률 제22152호 부칙 제35조·제59조'
TAGS = ['양도소득세감면', '공공매입임대주택', '토지양도', '감면종합한도', '2027세법개정', '부산세무사']
ALTS = ['공공매입임대 토지 감면 (표지)', '공공매입임대 토지 감면 (상담 질문)', '공공매입임대 토지 감면 (바뀌는 것)', '공공매입임대 토지 감면 (O·X 퀴즈)', '공공매입임대 토지 감면 (계산 예시)', '공공매입임대 토지 감면 (챙길 것)', '공공매입임대 토지 감면 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
LH 등 공공주택사업자가 민간 사업자가 지은 주택을 사들여 임대하는 <b>공공매입임대주택</b>이 있습니다. 이 주택을 짓기로 공공주택사업자와 <b>약정을 맺은 주택건설사업자</b>에게 땅을 파시면 양도소득세를 깎아 주는 제도가 있는데, <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>으로 <b>감면율이 10%에서 15%로</b> 오르고 <b>기한이 2028년 12월 31일</b>까지로 1년 늘었습니다. 다만 <b>감면 종합한도</b>가 새로 적용됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>감면율</b>: 양도소득세의 <b>10% → 15%</b>(2027년 1월 1일 이후 양도분), 기한 <b>2027년 말 → 2028년 12월 31일</b> 양도분까지.</li><li><b>2026년 8월 13일~12월 31일</b>에 판 땅도 <b>2027년 이후 예정신고·확정신고</b>를 하면 15%를 적용받을 수 있습니다.</li><li><b>한도</b>: 수용 감면 등과 합쳐 <b>과세기간별 2억 원, 5개 과세기간 3억 원</b>을 넘는 감면세액은 감면하지 않습니다(2027년 이후 양도분부터 — 2026. 8. 13. 이후 양도분을 2027년 이후 신고해 15%를 받는 경우 포함 — 그 전에 감면받은 이 특례 세액은 합산 안 함).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제97조의10①·제133조②, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조·제35조·제59조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"제 땅을 매입임대주택 짓는 업체에 팔기로 했는데, 양도세 감면이 있다던데요?"</div>

<h2>1. 무엇이 바뀌나요</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>종전(2026년 양도분까지)</th><th>개정(2027년 1월 1일 이후 양도분)</th></tr>
<tr><td>감면율</td><td>양도소득세의 10%</td><td><b>양도소득세의 15%</b></td></tr>
<tr><td>적용 기한</td><td>2027년 12월 31일까지 양도</td><td><b>2028년 12월 31일까지 양도</b></td></tr>
<tr><td>감면 종합한도</td><td>—</td><td><b>연 2억 원, 5개 과세기간 3억 원</b>(수용 감면 등과 합산)</td></tr>
<tr><td>특례</td><td colspan="2">2026. 8. 13.~12. 31. 양도분은 2027년 이후 예정·확정신고하면 15% 적용 가능(부칙 제59조②)</td></tr>
</table></div>

<h2>2. 감면 요건과 사후관리</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>근거</th></tr>
<tr><td>파는 사람</td><td>거주자(개인)</td><td>조특법 제97조의10①</td></tr>
<tr><td>사는 사람</td><td>공공주택사업자와 공공매입임대주택을 건설해 양도하기로 <b>약정을 체결한 주택건설사업자</b></td><td>같은 항</td></tr>
<tr><td>대상</td><td>주택 건설을 위한 토지</td><td>같은 항</td></tr>
<tr><td>신청</td><td>관할 세무서장에게 세액감면 신청</td><td>같은 조 ②</td></tr>
<tr><td>사후관리</td><td>사업자가 3년 안에 공공매입임대주택을 지어 공공주택사업자에게 넘기지 않으면 <b>사업자</b>가 감면세액과 이자상당액을 납부</td><td>같은 조 ③④</td></tr>
</table></div>
<p class="small">※ 사후관리 추징은 땅을 판 분이 아니라 <b>토지를 산 주택건설사업자</b>가 부담하도록 정해져 있습니다. 감면 대상 양도소득금액 계산 등은 시행령으로 정합니다. 감면받은 세액에는 농어촌특별세가 따로 과세될 수 있으니 함께 확인하세요.</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>양도소득세 산출세액</th><th>종전 10%</th><th>개정 15%</th><th>한도 적용 후</th></tr>
<tr><td>1억 원</td><td>1,000만 원</td><td><b>1,500만 원</b></td><td>1,500만 원</td></tr>
<tr><td>15억 원</td><td>1억 5,000만 원</td><td>2억 2,500만 원</td><td><b>2억 원</b>(연 2억 원 한도)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 같은 해 또는 직전 4개 과세기간에 수용 감면(제77조 등)을 받은 경우 그 금액과 합쳐 한도를 판단합니다. 지방소득세는 별도입니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 사는 쪽이 공공주택사업자와 <b>매입약정</b>을 체결한 사업자인지 약정서로 확인하세요.</li>
<li>☐ 2026년 8월 13일 이후 이미 파셨다면, <b>2027년 이후 신고</b>로 15%를 적용받을 수 있는지 신고기한과 함께 확인하세요.</li>
<li>☐ 같은 기간 다른 땅이 수용되었거나 수용될 예정이라면 <b>종합한도</b>를 함께 계산하세요.</li>
<li>☐ 감면은 신청해야 받습니다. 예정신고 때 세액감면 신청서를 함께 내세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>토지 매매계약서</td><td>양도일·양도가액·매수자</td></tr>
<tr><td>매수 사업자의 공공매입임대 약정서 사본</td><td>감면 요건</td></tr>
<tr><td>토지 취득 서류·등기부등본</td><td>취득가액·보유기간</td></tr>
<tr><td>최근 5년 양도세 감면 내역</td><td>종합한도</td></tr>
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
<div class="cv-txt"><div class="kick">매입임대주택 지을 땅을 파시면</div><div class="t">양도세 감면<br>10% → 15%</div><div class="series">세법 개정 series 20편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">토지 주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 님</div><div class="say">매입임대 짓는<br>업체에 팔면<br><span class="mk">감면되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2027년부터<br><span class="hl">15%</span>로 늘어요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">바뀌는 것 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">2027.1.1. 이후 양도분</div><div class="h1" style="margin-top:8px">바뀌는 3가지</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">감면율<br><span style="color:#1f8a57">10% → 15%</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">기한<br><span style="color:#1b5fa8">2028.12.31.까지</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">한도 신설<br><span style="color:#c0392b">연 2억·5년 3억</span></div></div>
</div>
{FT(3, True, '조특법 제97조의10·제133조②')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">2026년 9월에 판 땅은<br>무조건<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">10%만 된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 2027년 이후<br><b style="font-weight:900">신고하면 15% 가능</b>해요.</div>
{FT(4, True, '부칙 제59조②')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">산출세액 1억 원 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">감면세액</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>종전 10%</small><b style="color:#2fa36b;font-size:58px">1,000만</b></div><div class="op">→</div><div class="bx"><small>개정 15%</small><b style="color:#ff5c8a;font-size:58px">1,500만</b></div></div>
<div class="total" style="top:610px"><small>산출세액 15억 원이면</small><b>2억 원</b><span>15%는 2.25억 → 연 한도 2억</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">수용 감면과<br><b style="color:#e0463c">합쳐서 한도</b></div>
{FT(5, True, '조특법 제97조의10①·제133조②')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">계약 전에</div><div class="h1" style="margin-top:8px">이것만 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">매수 사업자<br><span style="color:#1f8a57">매입약정 체결 여부</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">신고<br><span style="color:#1b5fa8">감면 신청서 제출</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">5년 감면 내역<br><span style="color:#c0392b">종합한도 계산</span></div></div>
</div>
{FT(6, True, '조특법 제97조의10②, 제133조②')}</div>""",
CTA('토지 양도 감면,', '<span class="hl">약정서</span>부터 확인하세요!', '2026.12.25'),
]
