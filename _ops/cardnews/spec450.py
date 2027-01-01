import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 450
SLUG = 'regulated-area-announcement-day-contract-surcharge-exclusion'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '조정대상지역으로 지정 공고된 "바로 그날" 집을 팔기로 계약하셨다면 — 공고일 당일 계약·계약금도 "공고일 이전" 계약으로 보아 다주택자 양도세 중과에서 빠집니다(국세청 2026년 사전답변)'
DESC = '2주택을 보유한 1세대가 조정대상지역의 공고가 있은 날에 해당 지역의 주택을 양도하기 위하여 매매계약을 체결하고 계약금을 지급받은 사실이 증빙서류로 확인되면, 소득세법 시행령 제167조의10제1항제11호에 따라 다주택자 중과세율이 적용되지 않습니다(국세청 사전-2026-법규재산-1125, 2026.9.22.; 사전-2026-법규재산-0968, 2026.11.19.). 3주택 이상에 관한 시행령 제167조의3제1항제11호에도 같은 문구가 있습니다. 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제104조⑦, 제95조②, 시행령 제167조의10①11호·제167조의3①11호, 국세청 사전-2026-법규재산-1125·0968'
TAGS = ['양도소득세', '조정대상지역', '다주택중과', '중과배제', '계약금', '부산세무사']
ALTS = ['공고일 당일 계약 중과 제외 (표지)', '공고일 당일 계약 (상담 질문)', '중과 제외 요건 (목록)', '공고일 당일 계약 O·X 퀴즈', '중과 여부 비교 (숫자 타일)', '중과 제외 세액 비교 (계산 예시)', '공고일 당일 계약 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
2026년에는 조정대상지역이 새로 지정되면서 "하필 공고가 난 그날 매매계약을 했다"는 분들이 계셨습니다. 조정대상지역 지정 <b>공고일 이전</b>에 계약하고 계약금을 받은 집은 다주택자 중과에서 빠지는데, <b>공고일 당일</b> 계약은 어떻게 되는지 국세청이 2026년에 두 차례 사전답변을 내놓았습니다. 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>조정대상지역 <b>공고가 있은 날 이전</b>에 그 지역 집을 팔려고 매매계약을 하고 계약금을 받은 사실이 증빙으로 확인되면 다주택자 <b>중과세율이 적용되지 않습니다</b>(소득세법 시행령 제167조의10①11호).</li><li>국세청은 <b>공고가 있은 날(당일)</b>에 계약하고 계약금을 받은 경우도 "공고가 있은 날 이전"에 해당한다고 답했습니다(사전-2026-법규재산-1125, 0968).</li><li>중과가 빠지면 <b>기본세율(6~45%)</b>과 <b>장기보유특별공제</b>가 적용되어 세금 차이가 큽니다. 계약서·계약금 입금 내역을 꼭 보관하세요.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제104조⑦, 제95조②, 시행령 제167조의10①11호·제167조의3①11호 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"집이 두 채인데 한 채를 팔려고 계약서를 쓰고 계약금을 받았어요. 그런데 바로 그날 우리 동네가 조정대상지역으로 지정 공고됐다는 뉴스가 나왔습니다. 중과가 되나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제104조⑦</td><td>조정대상지역 주택을 파는 1세대 2주택자는 기본세율에 <b>20%p</b>, 3주택 이상은 <b>30%p</b>를 더함</td></tr>
<tr><td>소득세법 제95조②</td><td>제104조⑦에 따른 (중과 대상) 주택은 <b>장기보유특별공제 제외</b></td></tr>
<tr><td>시행령 제167조의10①11호<br>(2주택)</td><td>조정대상지역의 <b>공고가 있은 날 이전</b>에 해당 지역의 주택을 양도하기 위하여 매매계약을 체결하고 계약금을 지급받은 사실이 <b>증빙서류</b>로 확인되는 주택은 중과 제외</td></tr>
<tr><td>시행령 제167조의3①11호<br>(3주택 이상)</td><td>같은 문구의 중과 제외 규정</td></tr>
</table></div>

<h2>2. 국세청 사전답변</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>사전-2026-법규재산-1125<br>(2026.9.22.)</td><td>2주택을 보유한 1세대가 조정대상지역의 <b>공고가 있은 날에</b> 해당 지역의 주택을 양도하기 위하여 매매계약을 체결하고 계약금을 지급받은 사실이 증빙서류에 의하여 확인되는 주택은 시행령 제167조의10①11호에 따라 <b>중과세율이 적용되지 않음</b></td></tr>
<tr><td>사전-2026-법규재산-0968<br>(2026.11.19.)</td><td>같은 질의에 위 해석을 참고하도록 회신</td></tr>
</table></div>
<p class="small">※ 사전답변은 신청인의 사실관계를 전제로 합니다. 3주택 이상인 경우는 같은 문구의 제167조의3①11호가 적용될 것으로 보이지만, 위 사전답변은 2주택 사안이므로 실제 상황은 따로 확인하시기 바랍니다.</p>

<h2>3. 가상 사례로 비교하면</h2>
<p>2주택자가 10년 보유한 조정대상지역 주택을 팔아 <b>양도차익 3억 원</b>이 생긴 경우입니다(양도소득 기본공제 250만 원, 지방소득세 제외).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>중과 적용</th><th>중과 제외(공고일 당일 계약)</th></tr>
<tr><td>장기보유특별공제</td><td>없음</td><td>20%(10년) = 6,000만 원</td></tr>
<tr><td>과세표준</td><td>2억 9,750만 원</td><td>2억 3,750만 원</td></tr>
<tr><td>세율</td><td>기본세율 + 20%p</td><td>기본세율</td></tr>
<tr><td>산출세액</td><td>1억 5,261만 원</td><td><b>7,031만 원</b></td></tr>
</table></div>
<p>이 사례에서는 중과 여부에 따라 산출세액이 <b>8,230만 원</b> 차이 납니다.</p>
<p class="small">※ 가상 사례이며, 제104조⑦의 중과세율(+20%p)이 그대로 적용되는 경우를 기준으로 했습니다. 실제로는 비과세·감면, 다른 중과 제외 사유, 보유기간 등을 함께 따져야 합니다.</p>
<div class="sum" style="background:#fff7e6;border-color:#f0b429"><div class="t">📢 2027년 양도분 참고</div><p style="margin:6px 0 0">2026.12.22. 개정 소득세법 제104조⑧에 따라, 중과 대상 주택 중 <b>보유기간 등을 고려해 대통령령으로 정하는 주택</b>은 2027년 양도 시 기본세율 <b>+5%p</b>(3주택 이상 등 +10%p), 2028년 양도 시 +10%p(+15%p)만 더합니다. 대상 주택은 시행령으로 정해지므로 <a href="/column/327-multi-home-surcharge-relief-2027.html">칼럼 327</a>을 함께 확인하세요. 공고일 당일 계약으로 중과 자체가 제외되면 이 완화 여부와 관계없이 기본세율이 적용됩니다.</p></div>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li><b>계약서 작성일</b>과 <b>계약금이 실제로 들어온 날</b>이 모두 공고일 이전(당일 포함)이어야 합니다. 계약금은 통장 입금 내역으로 남겨 두세요.</li>
<li>가계약금만 주고받고 계약서는 나중에 쓴 경우처럼 사실관계가 다르면 결론이 달라질 수 있습니다.</li>
<li>2027·2028년에는 일부 중과 주택의 가산세율이 낮아집니다(소득세법 제104조⑧, <a href="/column/327-multi-home-surcharge-relief-2027.html">칼럼 327</a>).</li>
<li>조정대상지역 지정·해제 공고일은 국토교통부 공고로 확인합니다. 다주택 중과 전반은 <a href="/column/111-multi-home-surcharge-resumed.html">칼럼 111</a>을 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>매매계약서</b>(계약일 기재)</li>
<li>☐ 계약금 <b>입금 내역</b>(통장 사본)</li>
<li>☐ 조정대상지역 <b>지정 공고문</b>(공고일)</li>
<li>☐ 세대 전체 주택 보유 현황</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>계약서·입금 내역</td><td>계약일·계약금 수령일</td></tr>
<tr><td>등기부등본</td><td>취득일·보유기간</td></tr>
<tr><td>세대 주택 목록</td><td>주택 수·중과 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#d9f2c4;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">조정대상지역 공고 "당일" 계약</div><div class="t">다주택 중과<br>빠집니다</div><div class="series">양도세 절세 series 62편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">조○○ 고객님</div><div class="say">계약금 받은 바로 그날<br>조정대상지역 공고가 났어요.<br><span class="mk">중과되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">공고일 당일 계약도<br><span class="hl">중과 제외</span>예요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">중과 제외 요건</div><div class="h1" style="margin-top:8px">세 가지 확인</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">공고일 이전(당일 포함)<br><span style="color:#1b5fa8">매매계약 체결</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">같은 날까지<br><span style="color:#1f8a57">계약금 받음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">계약서·입금 내역<br><span style="color:#c0392b">증빙으로 확인</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제167조의10①11호')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">공고가 난 그날<br>계약하고 계약금 받으면<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">중과 대상?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 당일 계약도<br><b style="font-weight:900">"공고일 이전"</b>으로 봐요</div>
{FT(4, True, '국세청 사전-2026-법규재산-1125')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">양도차익 3억, 10년 보유 (가상)</div><div class="h1" style="margin-top:8px">중과 vs 제외</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-red"><div class="who">중과 장특공</div><div class="amt" style="font-size:54px">0원</div></div>
 <div class="tile t-green"><div class="who">제외 장특공</div><div class="amt" style="font-size:54px">6천만</div></div>
 <div class="tile t-red"><div class="who">중과 세율</div><div class="amt" style="font-size:54px">+20%p</div></div>
 <div class="tile t-green"><div class="who">제외 세율</div><div class="amt" style="font-size:54px">기본</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">⑦항 중과 기준 · 2027년 완화는 칼럼 327</div>
{FT(5, True, '소득세법 제95조②, 제104조⑦')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도차익 3억, 10년 보유 2주택 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액은?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>중과 적용</small><b style="font-size:50px">1억 5,261만</b></div><div class="op">→</div><div class="bx"><small>중과 제외</small><b style="font-size:50px">7,031만</b></div></div>
<div class="total" style="top:610px"><small>세금 차이</small><b>8,230만 원</b><span>계약서·계약금 입금 내역이 핵심</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">공고일은<br><b style="color:#e0463c">국토교통부 공고로 확인</b></div>
{FT(6, True, '소득세법 제55조①, 제104조⑦')}</div>""",
CTA('계약일과 공고일이 겹치셨다면,', '<span class="hl">중과 제외</span>부터 확인하세요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
