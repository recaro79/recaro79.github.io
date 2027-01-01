import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 434
SLUG = 'gifted-copyright-sale-royalty-other-income-expense'
CAT = '종합소득세'
DATE = '2027-01-01'
TITLE = '가족에게 물려받은 저작권을 파시거나 빌려주신다면 — 작가 본인이 아닌 분이 받는 대가는 기타소득, 팔 때는 증여받은 가액을 필요경비로 뺍니다'
DESC = '저작자 외의 자가 저작권을 양도하거나 사용하게 하고 받는 대가는 소득세법 제21조제1항제5호의 기타소득입니다. 국세청은 증여받은 저작권을 양도할 때 그 저작권의 증여재산가액을 기타소득의 필요경비로 본다고 회신했습니다(서면-2025-소득-1045, 2026.5.28.). 사용료를 받는 경우에는 받은 금액의 60%를 필요경비로 보는 규정(시행령 제87조)이 적용되지 않고 실제 비용만 필요경비가 됩니다(소득세과-572). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제21조①5호·제37조②·제127조①6호·제129조①6호, 시행령 제41조①·제87조, 국세청 서면-2025-소득-1045'
TAGS = ['기타소득', '저작권', '저작권양도', '인세', '증여재산가액', '부산세무사']
ALTS = ['물려받은 저작권 기타소득 (표지)', '물려받은 저작권 기타소득 (상담 질문)', '누가 받느냐에 따른 소득 구분 (목록)', '저작권 필요경비 O·X 퀴즈', '저작권 양도 기타소득 계산 예시', '숫자로 보는 저작권 세금 (숫자 타일)', '물려받은 저작권 기타소득 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
작가·작곡가이셨던 부모님이나 배우자에게서 <b>저작권</b>을 물려받거나 증여받으신 분들이 그 저작권을 <b>팔거나(양도)</b> 출판사·음원사에 <b>빌려주고 사용료</b>를 받으시는 경우가 있습니다. 저작권을 만든 본인이 아니라면 이 돈은 <b>기타소득</b>이고, 팔 때는 <b>증여받은 가액을 필요경비</b>로 뺄 수 있다는 국세청 해석이 2026년에 나왔습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>저작자(작가) 외의 사람</b>이 저작권을 양도하거나 사용하게 하고 받는 대가는 <b>기타소득</b>입니다(소득세법 제21조①5호). 상속·증여·양도로 저작권을 받은 분이 여기에 해당합니다(시행령 제41조①).</li><li><b>증여받은 저작권을 양도</b>하면 그 저작권의 <b>증여재산가액</b>이 필요경비가 됩니다(서면-2025-소득-1045).</li><li><b>사용료</b>를 받을 때는 작가 본인의 원고료·인세처럼 <b>60%를 필요경비로 보는 규정이 적용되지 않고</b> 실제 든 비용만 뺍니다(소득세과-572).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제21조①5호·15호, 제37조②, 시행령 제41조①·제87조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"작곡가인 남편이 감정가 3억 원짜리 곡 저작권을 제게 증여했습니다. 이걸 음원 회사에 3억 5천만 원에 팔려고 하는데 세금이 어떻게 되나요?"</div>

<h2>1. 누가 받느냐에 따라 소득이 다릅니다</h2>
<div class="tbl"><table>
<tr><th>받는 사람</th><th>소득 구분</th><th>필요경비</th></tr>
<tr><td>작가 본인이 받는 <b>원고료·인세</b>(계속적 사업이 아닌 경우)</td><td>기타소득(제21조①15호)</td><td>받은 금액의 <b>60%</b>(실제 비용이 더 크면 그 금액)</td></tr>
<tr><td>작가 외의 사람(상속·증여·매수로 저작권을 받은 분)이 받는 <b>사용료</b></td><td>기타소득(제21조①5호)</td><td><b>실제 든 비용만</b>(60% 의제 없음)</td></tr>
<tr><td>작가 외의 사람이 저작권을 <b>양도</b>하고 받는 대가</td><td>기타소득(제21조①5호)</td><td>증여받은 저작권이면 <b>증여재산가액</b></td></tr>
</table></div>
<p class="small">※ 60% 필요경비 규정(시행령 제87조1호의2)은 제21조①7호·8호의2·9호·15호·19호 기타소득에 적용되고 5호는 포함되지 않습니다. 작가 본인의 강연료·원고료는 <a href="/column/101-other-income-lecture-fee.html">칼럼 101</a>을 참고하세요.</p>

<h2>2. 국세청은 이렇게 답했습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2025-소득-1045<br>(소득세과-1223, 2026.5.28.)</td><td>저작자가 배우자에게 감정평가액 3억 원의 저작권을 증여하고 배우자가 이를 양도하려는 질의에, 저작자 외의 자가 저작권을 양도하고 받는 대가는 <b>기타소득</b>이며 <b>해당 저작권의 증여재산가액은 기타소득의 필요경비</b>에 해당한다고 회신</td></tr>
<tr><td>소득세과-572<br>(2012.7.20.)</td><td>저작자 외의 자가 저작권을 타인에게 사용하게 하고 받는 대가는 기타소득이며, 필요경비는 총수입금액에 대응하는 통상적인 비용으로 계산하고 <b>시행령 제87조는 적용할 수 없음</b></td></tr>
</table></div>
<p class="small">※ 저작권의 증여재산가액은 상속세 및 증여세법 제64조·시행령 제59조에 따라 평가한 시가입니다(사전-2025-법규재산-0408). 저작권 평가 방법은 <a href="/column/405-copyright-patent-inheritance-valuation.html">칼럼 405</a>를 참고하세요.</p>

<h2>3. 이렇게 계산합니다 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th></tr>
<tr><td>양도 대가(총수입금액)</td><td>3억 5,000만 원</td></tr>
<tr><td>필요경비(증여재산가액)</td><td>3억 원</td></tr>
<tr><td>기타소득금액</td><td>5,000만 원</td></tr>
<tr><td>사는 쪽(법인·사업자)의 원천징수 20%</td><td><b>1,000만 원</b>(지방소득세 별도)</td></tr>
</table></div>
<p>기타소득금액이 300만 원을 넘으므로 <b>다음 해 5월</b>에 다른 소득과 합산해 종합소득세를 신고하고, 원천징수된 1,000만 원은 기납부세액으로 뺍니다. 배우자에게 증여할 때는 10년간 6억 원까지 증여재산공제가 있습니다(상증법 제53조1호).</p>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 원천징수(소득세법 제127조①6호, 제129조①6호라목), 분리과세 300만 원 기준(제14조③8호가목). 가족 간 증여 후 바로 양도하는 거래는 거래 경위·실질에 따라 달리 볼 여지가 있으니 사전에 검토하세요.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>증여받을 때 <b>감정평가서</b> 등으로 증여재산가액을 분명히 해 두세요. 이 금액이 나중에 필요경비가 됩니다.</li>
<li>사용료를 꾸준히 받으시면 실제 든 비용(관리 수수료 등) 증빙을 모아 두세요. 60%가 자동으로 빠지지 않습니다.</li>
<li>상속받은 저작권은 상속세 신고 때 평가액에 포함됩니다. 신고를 빠뜨리지 마세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 저작권 <b>증여계약서·증여세 신고서</b>(또는 상속세 신고서)</li>
<li>☐ 증여·상속 당시 <b>감정평가서</b></li>
<li>☐ 저작권 <b>양도계약서·사용료 계약서</b>와 원천징수영수증</li>
<li>☐ 저작권 등록 자료(한국저작권위원회 등록 등)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>증여·상속 신고서</td><td>필요경비가 될 증여재산가액</td></tr>
<tr><td>양도·사용 계약서</td><td>소득 구분과 귀속 연도</td></tr>
<tr><td>그해 다른 소득</td><td>5월 종합소득세 합산</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-forest">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">작가 가족이 받은 저작권</div><div class="t">팔 때는 증여가액을<br>필요경비로!</div><div class="series">종합소득세 절세 series 59편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">임○○ 고객님</div><div class="say">남편에게 3억짜리 곡 저작권을<br>증여받아 3.5억에 팔아요.<br><span class="mk">세금은 얼마죠?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">3억은 빼고<br><span class="hl">5천만 원만</span> 기타소득!</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">소득 구분 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">누가 받느냐에 따라</div><div class="h1" style="margin-top:8px">필요경비가 달라요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">작가 본인 인세·원고료<br><span style="color:#1f8a57">60% 필요경비</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">물려받은 분의 사용료<br><span style="color:#c0392b">실제 비용만</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">③</div><div class="tx">물려받은 분의 양도<br><span style="color:#1b5fa8">증여재산가액 차감</span></div></div>
</div>
{FT(3, True, '소득세법 제21조①5호·15호, 시행령 제87조')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">물려받은 저작권 사용료도<br>60%는 자동으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">필요경비?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 작가 외의 사람은<br><b style="font-weight:900">실제 든 비용만 빼요</b></div>
{FT(4, True, '국세청 소득세과-572')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">증여가 3억 저작권을 3.5억에 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">기타소득은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>양도 대가</small><b style="font-size:54px">3.5억</b></div><div class="op">−</div><div class="bx"><small>증여재산가액</small><b style="font-size:54px">3억</b></div></div>
<div class="total" style="top:610px"><small>기타소득금액</small><b>5,000만 원</b><span>원천징수 20% = 1,000만 원(지방세 별도)</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">다음 해 5월<br><b style="color:#e0463c">종합소득세 합산</b></div>
{FT(5, True, '국세청 서면-2025-소득-1045')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">숫자로 기억하세요</div><div class="h1" style="margin-top:8px">저작권 세금</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-green"><div class="who">작가 본인 원고료</div><div class="amt" style="font-size:54px">60% 경비</div></div>
 <div class="tile t-red"><div class="who">물려받은 분 사용료</div><div class="amt" style="font-size:54px">실비만</div></div>
 <div class="tile t-blue"><div class="who">원천징수</div><div class="amt" style="font-size:54px">20%</div></div>
 <div class="tile t-green"><div class="who">분리과세 선택</div><div class="amt" style="font-size:54px">300만 이하</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">증여 때 감정평가서를 꼭 보관하세요</div>
{FT(6, True, '소득세법 제14조③8호·제129조①6호')}</div>""",
CTA('물려받은 저작권이 있으시다면,', '<span class="hl">소득 구분</span>부터 확인!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
