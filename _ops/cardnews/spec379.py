import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 379
SLUG = 'non-capital-area-house-unavoidable-reason-two-house'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '전근·진학·요양 때문에 수도권 밖에 집을 한 채 더 사셨다면 — 그 사유가 끝난 날부터 3년 안에 원래 집(일반주택)을 팔면 1세대1주택 비과세, 세대 전원이 다른 시·군으로 옮겨야 합니다'
DESC = '소득세법 시행령 제155조제8항에 따라 취학(고등학교·대학교), 직장 변경·전근, 1년 이상 치료·요양이 필요한 질병, 학교폭력으로 인한 전학 때문에 세대 전원이 다른 시·군으로 이사하면서 취득한 수도권 밖 주택과 일반주택을 1개씩 가진 1세대가, 그 사유가 해소된 날부터 3년 안에 일반주택을 양도하면 1주택으로 보아 비과세(2년 보유 등 요건, 12억 원 초과분 과세)를 적용합니다(시행규칙 제71조제3항·제72조제7항). 2026-12-25 현행 법령 기준.'
OGDESC = '소득세법 제89조제1항제3호, 시행령 제154조제1항·제155조제8항, 시행규칙 제71조제3항·제72조제7항~제9항'
TAGS = ['1세대1주택', '부득이한사유', '전근', '수도권밖주택', '양도세비과세', '부산세무사']
ALTS = ['수도권 밖 주택 부득이한 사유 특례 (표지)', '수도권 밖 주택 부득이한 사유 특례 (상담 질문)', '수도권 밖 주택 부득이한 사유 특례 (요건)', '수도권 밖 주택 부득이한 사유 특례 (O·X 퀴즈)', '수도권 밖 주택 부득이한 사유 특례 (세금 비교)', '수도권 밖 주택 부득이한 사유 특례 (인정 사유)', '수도권 밖 주택 부득이한 사유 특례 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부산에 집이 있는데 <b>회사 발령으로 가족 모두 다른 도시로 이사</b>하면서 그곳에 집을 한 채 더 사시는 경우가 있습니다. 집이 두 채가 되니 "나중에 원래 집을 팔면 양도세가 나오겠구나" 걱정하시는데, 이사 간 곳의 집이 <b>수도권(서울·인천·경기) 밖</b>에 있고 그 이사가 <b>전근·진학·요양 같은 부득이한 사유</b> 때문이었다면, <b>사유가 끝난 날부터 3년 안에</b> 원래 집을 팔 때 <b>1세대1주택 비과세</b>를 받을 수 있습니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부득이한 사유로 취득한 <b>수도권 밖 주택</b> 1채 + <b>일반주택</b> 1채를 가진 1세대가, 사유가 <b>해소된 날부터 3년 안에 일반주택</b>을 팔면 1주택으로 보아 비과세를 판단합니다.</li><li>부득이한 사유는 <b>고등학교·대학교 취학, 직장 변경·전근, 1년 이상 치료·요양이 필요한 질병, 학교폭력 전학</b>으로 <b>세대 전원</b>이 다른 시·군으로 이사하는 경우입니다.</li><li>일반주택은 그대로 <b>2년 이상 보유</b>(취득 당시 조정대상지역이면 2년 거주) 요건을 갖춰야 하고, 양도가액 <b>12억 원 초과분</b>은 과세됩니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 시행령 제154조제1항·제155조제8항, 시행규칙 제71조제3항·제72조제7항~제9항 / 2026-12-25 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"연제구 아파트에 살다가 남편이 창원 공장으로 발령 나서 가족 모두 창원으로 이사했고, 창원에 집을 샀습니다. 남편이 다시 부산으로 발령 나면 연제구 집을 팔 생각인데, 2주택이라 양도세를 내야 하나요?"</div>

<h2>1. 비과세를 받기 위한 요건</h2>
<div class="tbl"><table>
<tr><th>요건</th><th>내용</th><th>근거</th></tr>
<tr><td>보유 주택</td><td>부득이한 사유로 취득한 <b>수도권 밖 주택</b> 1개 + 그 밖의 주택(<b>일반주택</b>) 1개</td><td>시행령 제155조⑧</td></tr>
<tr><td>부득이한 사유</td><td>세대 전원이 아래 사유로 <b>다른 시·군으로 주거 이전</b></td><td>시행규칙 제72조⑦, 제71조③</td></tr>
<tr><td>양도 기한</td><td>부득이한 사유가 <b>해소된 날부터 3년 이내</b>에 일반주택 양도</td><td>시행령 제155조⑧</td></tr>
<tr><td>일반주택 요건</td><td>1세대1주택 비과세 요건(2년 이상 보유, 취득 당시 조정대상지역이면 2년 이상 거주) 충족</td><td>시행령 제154조①</td></tr>
<tr><td>고가주택</td><td>양도가액 12억 원 초과분은 과세</td><td>소득세법 제89조①3호</td></tr>
</table></div>
<p class="small">※ 특례는 <b>일반주택을 팔 때</b> 적용됩니다. 광역시 안에서 구 지역과 읍·면 지역 사이, 도농복합 시 안에서 동 지역과 읍·면 지역 사이 이사도 "다른 시·군으로 이전"에 포함됩니다(시행규칙 제71조③). 부산은 2022.9.26.부터 조정대상지역이 아닙니다(<a href="/column/186-busan-adjusted-area-residence-requirement.html">칼럼 186</a> 참고).</p>

<h2>2. 인정되는 "부득이한 사유" (시행규칙 제71조제3항)</h2>
<ul>
<li>「초·중등교육법」에 따른 학교(<b>초등학교·중학교 제외</b>)와 「고등교육법」에 따른 학교에의 <b>취학</b></li>
<li>직장의 변경이나 <b>전근</b> 등 근무상의 형편</li>
<li><b>1년 이상</b> 치료나 요양이 필요한 질병의 치료·요양</li>
<li>학교폭력대책자치위원회가 전학이 필요하다고 인정한 <b>학교폭력 전학</b></li>
</ul>
<p>원칙은 <b>세대 전원</b>이 이사하는 것이지만, 사유가 생긴 당사자 외의 세대원 일부가 취학·근무·사업상 형편으로 함께 옮기지 못한 경우에도 세대원이 이전한 것으로 봅니다(시행규칙 제72조⑨). 사실 확인은 <b>재학증명서·재직증명서·요양증명서</b> 등으로 합니다(같은 조 ⑧).</p>

<h2>3. 세금 비교 (가상 사례)</h2>
<p>연제구 아파트(일반주택)를 <b>3억 원</b>에 취득(취득 당시 조정대상지역 아님)해 <b>9년 이상 10년 미만</b> 보유하다가 <b>9억 원</b>에 판다고 가정합니다(필요경비는 없다고 보고, 현행 세율 기준).</p>
<div class="tbl"><table>
<tr><th>구분</th><th>특례 적용(비과세)</th><th>특례 미적용(2주택 일반과세)</th></tr>
<tr><td>양도차익</td><td>6억 원</td><td>6억 원</td></tr>
<tr><td>장기보유특별공제</td><td>-</td><td>6억 × 18% = 1억 800만 원</td></tr>
<tr><td>과세표준</td><td>-</td><td>6억 − 1억 800만 − 기본공제 250만 = 4억 8,950만 원</td></tr>
<tr><td>양도소득세</td><td><b>0원</b></td><td>4억 8,950만 × 40% − 2,594만 = <b>1억 6,986만 원</b></td></tr>
<tr><td>지방소득세 포함</td><td><b>0원</b></td><td>약 <b>1억 8,685만 원</b></td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 양도가액 12억 원 이하라 비과세 시 세금이 없습니다. 특례 미적용 금액은 중과가 없는 지역 주택을 가정한 것이며, 실제로는 보유·거주 기간, 필요경비, 조정대상지역 여부 등에 따라 달라집니다.</p>

<h2>4. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 이사 당시 <b>재직증명서(발령 내역)·재학증명서·요양증명서</b>와 주민등록표등본을 보관하세요.</li>
<li>☐ <b>사유가 끝난 날</b>(복귀 발령, 졸업, 치료 종료 등)을 정확히 기록해 두세요. 3년은 그날부터 셉니다.</li>
<li>☐ 새로 산 집이 <b>수도권 밖</b>인지 확인하세요. 수도권 안의 집이면 이 특례가 아닙니다.</li>
<li>☐ 새 집을 산 날부터 3년 안에 원래 집을 판다면 <b>일시적 2주택 특례</b>(<a href="/column/04-temporary-two-house.html">칼럼 04</a>)도 함께 검토하세요.</li>
<li>☐ 2년을 못 채우고 이사하신 경우는 <a href="/column/122-one-house-unavoidable-reason-exemption.html">칼럼 122(부득이한 사유 보유기간 특례)</a>를 보세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>두 주택의 등기부등본·매매계약서</td><td>취득일·소재지·취득가액</td></tr>
<tr><td>재직·재학·요양증명서</td><td>부득이한 사유와 해소일</td></tr>
<tr><td>주민등록표등본(초본)</td><td>세대 전원 이전 여부, 거주기간</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 현행 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#bfe3ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wink-wave.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">전근·진학으로 집이 두 채</div><div class="t">사유 끝나고 3년 안<br>원래 집 비과세</div><div class="series">양도세 절세 series 44편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 고객님</div><div class="say">남편 창원 발령으로 이사해<br>창원에 집을 샀어요.<br><span class="mk">부산 집 팔면 과세인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">복귀 후 <span class="hl">3년 안</span>이면<br>비과세 가능해요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">요건 보기 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">수도권 밖 주택 + 일반주택</div><div class="h1" style="margin-top:8px">비과세 요건</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">부득이한 사유로<br><span style="color:#1f8a57">세대 전원 이사</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">새 집은<br><span style="color:#1b5fa8">수도권 밖</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">사유 해소 후<br><span style="color:#c0392b">3년 안 일반주택 양도</span></div></div>
</div>
{FT(3, True, '소득세법 시행령 제155조⑧')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">아이 중학교 진학으로<br>이사한 것도<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">부득이한 사유다?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 초등학교·중학교는 빠지고<br><b style="font-weight:900">고등학교·대학교 취학</b>부터 인정돼요.</div>
{FT(4, True, '시행규칙 제71조③1호')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3억 취득 → 9억 양도, 9년 보유 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">양도세 비교</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>특례 적용</small><b style="color:#2fa36b;font-size:54px">0원</b></div><div class="op">vs</div><div class="bx"><small>2주택 과세</small><b style="color:#e0463c;font-size:54px">1.7억</b></div></div>
<div class="total" style="top:610px"><small>지방소득세 포함 차이</small><b>약 1억 8,685만 원</b><span>장기보유공제 18%·기본공제 반영</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">12억 원 넘는 집은<br><b style="color:#e0463c">넘는 부분만 과세</b></div>
{FT(5, True, '소득세법 제89조·제95조·제55조')}</div>""",
f"""<div class="c bg-sunset">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">이런 이사가</div><div class="h1" style="margin-top:8px">부득이한 사유</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">직장 변경·<span style="color:#1b5fa8">전근</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">고교·대학 <span style="color:#1f8a57">취학</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">1년 이상 <span style="color:#c0392b">치료·요양</span></div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:34px;font-weight:800;color:#fff">+ 학교폭력 전학 · 증명서 꼭 보관!</div>
{FT(6, True, '시행규칙 제71조③·제72조⑧')}</div>""",
CTA('이사로 집이 두 채라면,', '<span class="hl">3년 기한</span> 확인!', '2026.12.25'),
]
