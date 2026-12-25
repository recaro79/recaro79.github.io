import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 365
SLUG = 'public-housing-in-kind-compensation-right-2027'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '도심 공공주택 복합사업에 내 집이 들어가 "현물보상 분양권"을 받으셨다면 — 2027년부터 조합원입주권처럼 1세대1주택 비과세·장기보유 공제, 사업 기간 중 산 대체주택도 비과세 특례'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제97조의12가 신설되어, 도심 공공주택 복합사업 등 공공주택공급사업에 기존 주택을 공공주택사업자에게 넘기고 현물보상으로 받은 공공주택 분양권(공공주택 현물보상분양권)을 양도하면, 기준일 현재 1세대1주택 비과세 요건을 갖춘 기존주택을 가진 1세대 등 요건을 충족한 경우 조합원입주권으로 보아 소득세법 제89조①4호의 비과세를 적용합니다. 기존주택이 1세대1주택이면 장기보유(장기거주) 공제 표2 공제율, 사업 기간 중 거주용으로 산 주택은 대체주택 비과세 특례(제89조② 단서) 적용. 신청 필요, 세부 요건은 대통령령. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제97조의12(2027.1.1. 시행) — 공공주택 현물보상분양권 등 양도소득세 과세특례'
TAGS = ['현물보상분양권', '도심공공주택복합사업', '1세대1주택비과세', '분양권', '2027세법개정', '부산세무사']
ALTS = ['현물보상분양권 과세특례 (표지)', '현물보상분양권 과세특례 (상담 질문)', '현물보상분양권 과세특례 (요건)', '현물보상분양권 과세특례 (O·X 퀴즈)', '현물보상분양권 과세특례 (계산 예시)', '현물보상분양권 과세특례 (대체주택)', '현물보상분양권 과세특례 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
재개발·재건축 조합원이 받는 <b>조합원입주권</b>은 요건을 갖추면 팔 때 1세대1주택 비과세를 받을 수 있습니다(<a href="/column/58-redevelopment-membership-right.html">칼럼 58</a>). 그런데 LH 등이 시행하는 <b>도심 공공주택 복합사업</b> 같은 공공주택 사업에 집을 내놓고 <b>현물보상으로 새 아파트 분양권</b>을 받은 분들은, 이 권리가 "분양권"이어서 팔면 60~70% 세율이 걱정이었습니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>에 이분들을 위한 과세특례(제97조의12)가 새로 생겼습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>공공주택 현물보상분양권</b>을 팔 때 요건을 갖추면 <b>조합원입주권으로 보고 1세대1주택 비과세</b>(소득세법 제89조①4호)를 적용합니다.</li><li>기준일 현재 기존주택이 <b>1세대1주택</b>이었다면, 장기보유(장기거주) 공제도 <b>조합원입주권처럼</b>(제95조② 표2) 적용합니다.</li><li>사업 기간 중 살기 위해 산 <b>대체주택</b>을 팔 때도 요건을 갖추면 비과세 특례를 받을 수 있습니다. 특례는 <b>신청</b>해야 하고 세부 요건은 시행령으로 정합니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제97조의12, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"공공주택 복합사업으로 집을 넘기고 새 아파트 분양권을 받았는데, 이걸 팔면 분양권이라 세금이 60%라던데요?"</div>

<h2>1. 비과세 특례 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th></tr>
<tr><td>사업</td><td>「공공주택 특별법」의 도심 공공주택 복합사업 등 시행령으로 정하는 공공주택공급사업</td></tr>
<tr><td>대상 권리</td><td>기존주택을 공공주택사업자에게 넘기고 현물보상으로 받은 공공주택 분양권(분양계약으로 취득한 권리)</td></tr>
<tr><td>기준일 요건</td><td>현물보상분양권 1개를 가진 1세대로서, 기준일(현물보상 기준 공고일 등 시행령) 현재 1세대1주택 비과세 요건(제89조①3호가목)을 갖춘 기존주택을 소유</td></tr>
<tr><td>양도일 요건(둘 중 하나)</td><td>① 다른 주택·조합원입주권·다른 분양권이 없음<br>② 사업 기간 중 거주용으로 산 1주택만 있고(입주권·다른 분양권 없음), 그 주택 취득일부터 <b>3년 이내</b>에 현물보상분양권을 양도</td></tr>
<tr><td>효과</td><td>조합원입주권으로 보아 제89조①4호 요건을 갖춘 것으로 보고 비과세 적용(고가 부분은 과세)</td></tr>
</table></div>
<p class="small">※ 기준일 현재 기존주택이 장기보유 공제 1세대1주택(제95조② 단서)이었다면 양도차익에 조합원입주권과 같은 공제율(표2)을 적용합니다(제97조의12③). 사업·기준일·대체주택 요건 등은 시행령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 공포되지 않았습니다.</p>

<h2>2. 계산 예시 (가상 사례)</h2>
<p>기준일 현재 1세대1주택이던 집을 넘기고 받은 현물보상분양권을 2027년에 양도가액 10억 원(12억 원 이하)에 팔아 양도차익이 3억 원 생겼다고 가정하면,</p>
<div class="tbl"><table>
<tr><th>구분</th><th>계산</th><th>양도소득세</th></tr>
<tr><td>특례 없이 분양권으로 과세(보유 1년 이상 60%)</td><td>(3억 − 기본공제 250만) × 60%</td><td>약 1억 7,850만 원</td></tr>
<tr><td>특례 적용(조합원입주권으로 보아 비과세)</td><td>양도가액 12억 원 이하</td><td><b>0원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세는 별도이며, 실제 비과세 여부는 시행령 요건 충족 여부에 따라 달라집니다.</p>

<h2>3. 사업 기간 중 산 집(대체주택)</h2>
<p>현물보상분양권을 기다리는 동안 살 집을 사서 거주하다가 시행령 요건을 갖추어 그 집을 팔면, 소득세법 제89조② 단서(조합원입주권 대체주택 특례)의 요건을 갖춘 것으로 보아 1세대1주택 비과세를 적용합니다(제97조의12②).</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ <b>기준일 현재</b> 기존주택이 1세대1주택 비과세 요건(보유·거주기간 등)을 갖추었는지 확인하세요.</li>
<li>☐ 대체주택을 샀다면 <b>취득일부터 3년 이내</b>에 현물보상분양권을 팔아야 ②요건이 됩니다.</li>
<li>☐ 특례는 <b>신청</b>해야 적용됩니다. 예정신고 때 함께 내세요.</li>
<li>☐ 시행령에서 정할 대상 사업·기준일을 꼭 확인하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>현물보상 계약서·분양계약서</td><td>권리 취득일·분양가</td></tr>
<tr><td>기존주택 등기부·주민등록초본</td><td>보유·거주기간</td></tr>
<tr><td>세대원 주택 보유 현황</td><td>1세대1주택 요건</td></tr>
<tr><td>대체주택 매매계약서</td><td>취득일·3년 요건</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-lilac">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#fff;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe0f0;opacity:.35"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/smile-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">공공주택 복합사업 현물보상</div><div class="t">분양권도 입주권처럼<br>비과세 특례</div><div class="series">양도세 절세 series 43편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">집주인의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">노○○ 님</div><div class="say">현물보상 분양권,<br>팔면<br><span class="mk">60%인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">요건 갖추면<br><span class="hl">입주권처럼 비과세</span></div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">현물보상분양권</div><div class="h1" style="margin-top:8px">비과세 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">기준일 현재<br><span style="color:#1f8a57">1세대1주택 비과세 요건</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">양도일 현재<br><span style="color:#1b5fa8">다른 주택 없음</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">대체주택 있으면<br><span style="color:#c0392b">3년 안에 양도</span></div></div>
</div>
{FT(3, True, '조특법 제97조의12①')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">특례는 신고 안 해도<br>자동으로<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">적용된다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 과세특례는<br><b style="font-weight:900">신청</b>해야 해요.</div>
{FT(4, True, '조특법 제97조의12④')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">양도가액 10억, 차익 3억 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도소득세</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>분양권 60%</small><b style="color:#ff5c8a;font-size:52px">1억 7,850만</b></div><div class="op">→</div><div class="bx"><small>특례 적용</small><b style="color:#2fa36b;font-size:58px">0원</b></div></div>
<div class="total" style="top:610px"><small>조합원입주권으로 보아</small><b>비과세</b><span>양도가액 12억 원 이하</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">요건은<br><b style="color:#e0463c">시행령으로 확정</b></div>
{FT(5, True, '조특법 제97조의12①, 소득세법 제104조')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">사업 기간 중 산 집</div><div class="h1" style="margin-top:8px">대체주택 특례</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">거주용 대체주택<br><span style="color:#1f8a57">비과세 특례</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">장기보유 공제<br><span style="color:#1b5fa8">입주권 공제율</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">세부 요건<br><span style="color:#c0392b">시행령 확인</span></div></div>
</div>
{FT(6, True, '조특법 제97조의12②③')}</div>""",
CTA('현물보상 분양권 매도,', '<span class="hl">기준일</span>부터 확인하세요!', '2026.12.25'),
]
