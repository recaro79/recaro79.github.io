import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 478
SERIES = '35'
SLUG = 'sme-grace-period-after-re-entry'
CAT = '법인세'
DATE = '2027-01-01'
TITLE = '대기업집단 편입 등으로 중소기업에서 빠졌다가 다시 돌아온 회사, 나중에 매출이 늘어 벗어나도 중소기업 유예기간 5년을 받을 수 있습니다 — 2026년 재정경제부 해석'
DESC = '중소기업이 매출액 증가 등 규모 확대로 중소기업 기준을 넘으면 최초 사유 발생 과세연도와 그 다음 5개 과세연도(상장 시 7개)까지 중소기업으로 보지만, 공시대상기업집단 편입 등 독립성 요건 위반으로 벗어나면 유예를 적용하지 않습니다(조세특례제한법 시행령 제2조②). 재정경제부는 유예 배제 사유로 중소기업에서 벗어났다가 다시 중소기업으로 복귀한 법인이 이후 매출 증가로 다시 벗어나는 경우 유예기간을 적용할 수 있다고 해석했습니다(재정경제부 조세특례제도과-12, 2026.1.6., 사전-2025-법규법인-0254). 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 시행령 제2조①②, 법인세법 제25조④, 재정경제부 조세특례제도과-12, 국세청 사전-2025-법규법인-0254'
TAGS = ['법인세', '중소기업', '유예기간', '조세특례제한법', '중소기업졸업', '부산세무사']
ALTS = ['중소기업 유예기간 재적용 (표지)', '유예기간 문의 (상담 질문)', '한 번 빠지면 유예 없음 O·X 퀴즈', '유예 되는 사유·안 되는 사유 (목록)', '유예 핵심 숫자 (숫자 타일)', '기업업무추진비 한도 차이 (계산 예시)', '중소기업 판정 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
회사가 커져 세법상 <b>중소기업</b> 기준을 넘으면 곧바로 혜택이 사라지는 것이 아니라 <b>유예기간</b> 동안은 계속 중소기업으로 봅니다. 그런데 예전에 한 번 중소기업에서 빠졌던 회사라면 "유예기간은 최초 1회뿐이라 못 받는 것 아니냐"는 질문이 생깁니다. 2026년 1월 재정경제부가 이에 대한 답을 내놓았습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>중소기업이 <b>매출액 증가 등 규모 확대</b>로 기준을 넘으면, 그 과세연도와 다음 <b>5개 과세연도</b>(상장 시 7개)까지 중소기업으로 봅니다(조특령 제2조②).</li><li>그러나 <b>공시대상기업집단 편입, 실질적 독립성 위반, 중소기업 외 기업과 합병</b> 등으로 벗어나면 유예가 없습니다.</li><li>이런 <b>유예 배제 사유로 빠졌다가 다시 중소기업이 된 회사</b>가 나중에 매출 증가로 벗어나면 <b>유예기간을 적용받을 수 있습니다</b>(재정경제부 조세특례제도과-12).</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 시행령 제2조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"저희 회사는 2020년에 대기업집단 계열로 편입돼 잠시 중소기업에서 빠졌다가 2022년에 다시 중소기업이 됐습니다. 작년에 매출이 기준을 넘었는데 유예기간을 받을 수 있을까요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>조특령 제2조①</td><td>중소기업 요건: ① 업종별 매출액 기준 이내 ③ 공시대상기업집단 소속이 아니고 실질적 독립성 충족 ④ 부동산임대업·소비성서비스업이 주된 사업이 아닐 것 ⑤ 소규모 성실신고확인 대상 법인(법인세법 시행령 제42조②)이 아닐 것, 자산총액 5천억 원 미만</td></tr>
<tr><td>조특령 제2조② 본문</td><td>규모 확대 등으로 자산 5천억 원 이상이 되거나 매출액 기준·관계기업 기준을 넘으면 <b>최초 사유 발생 과세연도와 다음 5개 과세연도</b>(그때 상장되어 있으면 7개)까지 중소기업으로 봄</td></tr>
<tr><td>조특령 제2조② 단서</td><td>유예 배제: ① 중소기업 외 기업과 합병 ② 유예기간 중인 기업과 합병 ③ 공시대상기업집단 소속 등 <b>독립성 요건 위반</b>(관계기업 기준 제외) ④ 창업 후 2년 이내 과세연도 말 기준 초과</td></tr>
</table></div>

<h2>2. 정부 해석은 이렇습니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>재정경제부 조세특례제도과-12<br>(2026.1.6.)</td><td>유예기간 배제사유로 중소기업에서 이탈한 뒤 복귀한 법인이, 이후 유예기간 적용사유로 이탈하는 경우 <b>유예기간 적용 가능</b>(1안 타당)</td></tr>
<tr><td>사전-2025-법규법인-0254<br>(2026.1.7.)</td><td>2006년 설립 후 중소기업 → 2020년 공시대상기업집단 편입으로 이탈 → 2022년 집단 제외로 복귀 → 2024년 <b>설립 이래 처음으로 매출액 기준 초과</b>: 위 재정경제부 해석을 참조하도록 회신(유예 적용 가능)</td></tr>
</table></div>
<p class="small">※ 유예기간은 "최초로 그 사유가 발생한" 과세연도부터 계산합니다. 규모 확대(매출 초과)가 처음이라는 점이 핵심입니다.</p>

<h2>3. 유예를 받으면 이런 차이가 있습니다 (가상 사례)</h2>
<p>과세표준 10억 원 구간(2026 사업연도부터 세율 20%)인 법인이 한 해 기업업무추진비(접대비)를 5천만 원 쓰는 경우, 기본한도만 비교한 것입니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>중소기업(유예 적용)</th><th>일반기업</th></tr>
<tr><td>접대비 기본한도</td><td>3,600만 원</td><td>1,200만 원</td></tr>
<tr><td>한도 차이</td><td colspan="2" style="text-align:center">2,400만 원</td></tr>
<tr><td><b>세금 차이</b>(지방소득세 포함)</td><td colspan="2" style="text-align:center"><b>약 528만 원</b></td></tr>
</table></div>
<p>이 밖에도 중소기업 특별세액감면·각종 세액공제율·최저한세율 등에서 차이가 납니다.</p>
<p class="small">※ 가상 사례입니다. 실제 영향은 회사가 받는 감면·공제 항목에 따라 달라집니다(법인세법 제25조④, 제55조①, 지방소득세 포함 22% 적용).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>중소기업에서 벗어난 <b>사유가 무엇인지</b>(매출 초과인지, 기업집단 편입·독립성 위반인지)를 연도별로 정리해 두세요.</li>
<li>유예기간은 5년으로 늘었습니다(<a href="/column/430-sme-graduation-grace-period-5-years.html">칼럼 430</a>). 유예기간 이후에는 매년 다시 판정합니다.</li>
<li>부동산임대업이 주된 사업이거나 소규모 성실신고확인 법인은 중소기업에서 제외되니 함께 확인하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 연도별 중소기업 기준 검토표(매출액·자산총액)</li>
<li>☐ 공시대상기업집단 편입·제외 통지 자료</li>
<li>☐ 관계기업 지분 구조도</li>
<li>☐ 최근 5년 법인세 신고서(중소기업 여부 표시)</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>재무제표(최근 수년)</td><td>매출액·자산총액 기준</td></tr>
<tr><td>주주명부·계열 현황</td><td>독립성, 기업집단 소속</td></tr>
<tr><td>법인세 신고서</td><td>유예기간 시작 연도</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#c4e0f2;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">중소기업에서 빠졌다 돌아온 회사</div><div class="t">유예기간 5년,<br>받을 수 있어요</div><div class="series">법인세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">오○○ 대표님</div><div class="say">예전에 대기업집단 편입으로<br>빠졌다 돌아왔는데<br><span class="mk">유예 받을 수 있나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">매출 초과가 처음이면<br><span class="hl">유예 가능</span>해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">한 번이라도 중소기업에서<br>빠졌던 회사는<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">유예가 없다</span>?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 배제 사유로 빠졌다<br><b style="font-weight:900">복귀했으면 유예 가능</b></div>
{FT(3, True, '재정경제부 조세특례제도과-12')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">벗어난 사유가 중요</div><div class="h1" style="margin-top:8px">유예 O · X</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">O</div><div class="tx">매출액 기준 초과<br><span style="color:#1f8a57">5년 유예(상장 7년)</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">기업집단 편입·독립성 위반<br><span style="color:#c0392b">유예 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">X</div><div class="tx">중소기업 외 기업과 합병<br><span style="color:#c0392b">유예 없음</span></div></div>
</div>
{FT(4, True, '조특령 제2조②')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">중소기업 유예기간</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">유예기간</div><div class="amt" style="font-size:50px">+5개 연도</div></div>
 <div class="tile t-green"><div class="who">상장기업</div><div class="amt" style="font-size:50px">+7개 연도</div></div>
 <div class="tile t-orange"><div class="who">자산총액</div><div class="amt" style="font-size:50px">5천억 원</div></div>
 <div class="tile t-violet"><div class="who">창업 초기</div><div class="amt" style="font-size:50px">2년 내 X</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">최초 사유 발생 과세연도부터 계산</div>
{FT(5, True, '조특령 제2조①②')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">접대비 기본한도 (가상·세율 20%)</div><div class="h1" style="font-size:62px;margin-top:6px">유예 차이</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>중소기업</small><b style="font-size:50px">3,600만</b></div><div class="op">vs</div><div class="bx"><small>일반기업</small><b style="font-size:50px">1,200만</b></div></div>
<div class="total" style="top:610px"><small>세금 차이(지방소득세 포함)</small><b>약 528만 원</b><span>기본한도 차이 2,400만 원 기준</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">연도별 이탈 사유<br><b style="color:#e0463c">표로 정리해 두세요!</b></div>
{FT(6, True, '법인세법 제25조④·제55조①')}</div>""",
CTA('회사가 커지고 있다면,', '<span class="hl">중소기업 판정</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
