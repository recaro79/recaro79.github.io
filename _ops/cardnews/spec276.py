import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]

NUM = 276
SLUG = 'tax-arrears-sanctions'
CAT = '국세징수·기타'
DATE = '2026-12-11'
TITLE = '세금을 오래 밀리면 어떻게 될까요 — 500만 원 이상 1년이면 신용정보 제공, 5천만 원 이상은 출국금지 요청, 1년 지난 2억 원 이상은 명단 공개, 사업 허가 제한, 어려우면 납부기한 연장부터 신청하세요'
DESC = '국세를 체납하면 하루 0.022%의 납부지연가산세가 붙고 압류·공매 등 강제징수가 진행됩니다. 체납 후 1년이 지나거나 1년에 3회 이상 체납하고 체납액이 500만 원 이상이면 신용정보집중기관에 체납자료가 제공되고, 정당한 사유 없이 5천만 원 이상 체납하고 국외 송금·국외 자산 등 요건에 해당하면 출국금지가 요청되며, 체납 후 1년이 지난 국세가 2억 원 이상이면 명단이 공개될 수 있습니다. 허가 사업 관련 세금을 3회 이상·500만 원 이상 체납하면 사업 정지·허가 취소 요구도 가능합니다. 사업 손실·질병 등이 있으면 납부기한 연장·분할납부를 신청할 수 있습니다. 국세징수법 제13조·제110조·제112조~제115조, 시행령 제98조·제103조 기준. 2026-12-11 현행 법령 기준.'
OGDESC = '국세징수법 제13조·제110조·제112조·제113조·제114조·제115조'
TAGS = ['세금체납', '출국금지', '명단공개', '납부기한연장', '분할납부', '부산세무사']
ALTS = ['세금 체납 제재 (표지)', '세금 체납 제재 (상담 질문)', '세금 체납 제재 (금액별 제재)', '세금 체납 제재 (O·X 퀴즈)', '세금 체납 제재 (가산세)', '세금 체납 제재 (해결 방법)', '세금 체납 제재 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
사업이 어려워지면 세금 납부를 미루게 되는 경우가 있습니다. 그런데 체납이 길어지면 가산세가 붙는 것은 물론이고 <b>신용정보 제공, 출국금지, 명단 공개, 사업 허가 제한</b>까지 이어질 수 있습니다. 오늘은 체납 금액과 기간에 따라 어떤 조치가 있는지, 그리고 <b>어려울 때 먼저 할 수 있는 방법</b>을 정리해 드리겠습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>체납하면 하루 <b>0.022%</b> 납부지연가산세가 붙고 재산 <b>압류·공매</b>가 진행됩니다. 1년 넘게 또는 1년에 3회 이상 <b>500만 원 이상</b> 체납하면 신용정보기관에 체납자료가 제공될 수 있습니다.</li><li><b>5천만 원 이상</b> 체납자가 국외 송금·국외 자산 등 요건에 해당하면 출국금지가 요청되고, 1년 지난 체납액이 <b>2억 원 이상</b>이면 명단이 공개될 수 있습니다.</li><li>사업 손실·질병 등으로 내기 어렵다면 체납 전에 <b>납부기한 연장(분할납부 포함)</b>을 신청하는 것이 가장 좋은 방법입니다.</li></ol>
<div class="small" style="margin-top:8px">(국세징수법 제13조·제110조·제112조~제115조, 시행령 제98조·제103조 / 2026-12-11 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"부가세 5천만 원을 못 냈는데, 해외 출장도 못 가게 되나요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p>제조업을 하시는 유○○ 대표님(가칭)은 거래처 부도로 부가가치세 <b>5천만 원</b>을 내지 못했습니다. 그대로 1년이 지나면 어떤 일이 생기는지, 그리고 지금 할 수 있는 일을 살펴보겠습니다.</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 체납 금액·기간별 조치</h2>
<div class="tbl"><table>
<tr><th>조치</th><th>요건</th><th>근거</th></tr>
<tr><td>체납자료 제공(신용정보)</td><td>체납 후 <b>1년 경과</b> 또는 1년에 <b>3회 이상</b> 체납 + 체납액 <b>500만 원 이상</b>. 불복 진행 중이면 제외</td><td>국세징수법 제110조, 영 제98조</td></tr>
<tr><td>사업 허가 제한</td><td>허가 사업 관련 소득세·법인세·부가세 체납 시 갱신·신규 허가 제한 요구, <b>3회 이상·500만 원 이상</b>이면 사업 정지·허가 취소 요구 가능</td><td>제112조</td></tr>
<tr><td>출국금지 요청</td><td>정당한 사유 없이 <b>5천만 원 이상</b> 체납 + 배우자·자녀 국외 이주, 최근 2년 5만 달러 이상 국외 송금, 5만 달러 이상 국외 자산, 명단 공개자, 잦은 출국 등 중 하나 + 강제징수 회피 우려</td><td>제113조, 영 제103조</td></tr>
<tr><td>명단 공개</td><td>체납 후 <b>1년이 지난 국세 합계 2억 원 이상</b>. 불복 진행 중이면 제외</td><td>제114조</td></tr>
<tr><td>감치</td><td>3회 이상·각 1년 경과·합계 <b>2억 원 이상</b>, 납부능력이 있는데도 체납 등 요건을 모두 갖추면 법원 결정으로 30일 이내 감치</td><td>제115조</td></tr>
</table></div>
<p>출국금지는 체납액이 5천만 원 이상이라는 이유만으로 되는 것이 아니라, 재산을 해외로 빼돌릴 우려 등 요건이 함께 있어야 합니다. 체납액을 내거나 담보를 제공하면 즉시 해제를 요청하게 되어 있습니다(제113조③).</p>

<h2>2. 유○○ 대표님 사례 — 1년 동안 그대로 두면</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액(원)</th></tr>
<tr><td>체납 세액</td><td>50,000,000</td></tr>
<tr><td>납부지연가산세(하루 0.022% × 365일)</td><td>약 4,015,000</td></tr>
<tr><td>1년 경과 후</td><td>체납자료 제공 대상(500만 원 이상)</td></tr>
</table></div>
<p>여기에 고지세액을 기한까지 내지 않으면 붙는 3% 등 가산세 체계는 <a href="/column/257-tax-penalty-basics-nonfiling-underreporting.html">칼럼 257</a>에서 확인하실 수 있습니다. 거래처 부도처럼 사업에 현저한 손실이 생긴 경우라면 체납하기 전에 <b>납부기한 연장</b>을 먼저 신청하셨어야 합니다.</p>
<p class="small">※ python으로 계산·검산했습니다. 가산세 일수 상한 등 세부 계산은 생략했습니다.</p>

<h2>3. 어려울 때 먼저 할 일</h2>
<ul class="check">
<li>☐ 재난·도난, <b>사업의 현저한 손실·부도 우려</b>, 본인·동거가족의 6개월 이상 치료, 상중 등이면 <b>납부기한 연장(분할납부 포함)</b>을 신청한다(제13조).</li>
<li>☐ 납부기한 만료 <b>10일 전까지</b> 신청했는데 세무서가 10일 안에 답하지 않으면 승인된 것으로 봅니다(제13조⑤).</li>
<li>☐ 고지된 세금이 부당하다면 <b>90일 안</b> 불복을 검토한다(<a href="/column/250-tax-appeal-90-days.html">칼럼 250</a>).</li>
<li>☐ 일부라도 먼저 내서 체납액과 가산세를 줄인다.</li>
</ul>
<p>체납은 시간이 지날수록 해결이 어려워집니다. 세금 납부가 부담되시면 기한 전에 편하게 상담해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>납부고지서·체납 내역(홈택스)</td><td>체납액·가산세</td></tr>
<tr><td>매출 감소·거래처 부도 자료</td><td>납부기한 연장 사유</td></tr>
<tr><td>진단서·가족관계 자료</td><td>질병·상중 사유</td></tr>
<tr><td>자금 계획표</td><td>분할납부 계획</td></tr>
</table></div>
''' + _CTA

BASIS = '2026.12.11 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

_S217 = runpy.run_path(os.path.join(_D, 'spec217.py'))

CARDS = [
# 1 표지
f'''<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#9fe0ff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc-sweat.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">세금을 오래 밀리면</div><div class="t">출국금지·명단 공개<br>될 수 있어요</div><div class="series">부가세·기타 series 18편</div></div>
{FT(1, False)}</div>''',
# 2 대화
f'''<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:820px"><div class="who">유○○ 대표님</div><div class="say">부가세 <span class="mk">5천만 원</span><br>못 냈는데 출장도<br>못 가나요?</div></div>
<div class="bub r" style="right:60px;top:690px;width:660px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건이 더 있어요,<br><span class="hl">연장 신청부터</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">기준 보기 →</div>
{FT(2, False)}</div>''',
# 3 타일
f'''<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">체납액이 이 정도면</div><div class="h1" style="margin-top:8px">금액별 조치</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">500만 원 · 1년<br><span style="color:#1b5fa8">신용정보 제공</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">5천만 원 + 요건<br><span style="color:#c0392b">출국금지 요청</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">2억 원 · 1년<br><span style="color:#1f8a57">명단 공개</span></div></div>
</div>
{FT(3, True, '국세징수법 제110조·제113조·제114조')}</div>''',
# 4 OX
f'''<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:62px;font-weight:900;line-height:1.3;letter-spacing:-2px">5천만 원 넘게<br>체납하면 누구나<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">바로 출국금지?</span></div>
<div class="ox x" style="left:60px;top:600px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:580px;width:480px">
<div class="note" style="top:1000px">정답은 <b class="hl" style="font-weight:900">X</b>! 국외 송금·자산 등<br><b style="font-weight:900">회피 우려 요건</b>이 함께 있어야 해요.</div>
{FT(4, True, '국세징수법 시행령 제103조②')}</div>''',
# 5 가산세
f'''<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">체납 5천만 원을 1년 두면 (가상 사례)</div><div class="h1" style="font-size:62px;margin-top:6px">늘어나는 세금</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>체납액</small><b style="color:#2fa36b">5,000만</b></div><div class="op">×</div><div class="bx"><small>0.022% × 365일</small><b style="color:#ff5c8a">8.03%</b></div></div>
<div class="total" style="top:610px"><small>납부지연가산세</small><b>약 401만 원</b><span>1년 지나면 신용정보 제공 대상</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e"><b style="color:#e0463c">참고</b><br>· 고지 후 미납 3% 별도<br>· 압류·공매 진행</div>
{FT(5, True, '국세기본법 제47조의4')}</div>''',
# 6 해결
f'''<div class="c bg-orange">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#fff3c4;font-size:34px">어려울 때 먼저</div><div class="h1" style="margin-top:8px">납부기한 연장</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">사업 손실·부도 우려<br><span style="color:#c0392b">연장·분할납부 신청</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">기한 10일 전 신청<br><span style="color:#1b5fa8">10일 무응답 → 승인</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">고지가 부당하면<br><span style="color:#1f8a57">90일 안 불복</span></div></div>
</div>
{FT(6, True, '국세징수법 제13조')}</div>''',
# 7 상담 안내
_S217['CARDS'][6].replace('공익 출연 전에', '세금 납부가 어려우시면').replace('<span class="hl">기한</span> 확인!', '<span class="hl">기한 전</span> 상담!').replace('2026.11.27 현행', '2026.12.11 현행'),
]
