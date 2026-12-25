import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 362
SLUG = 'regulated-area-rental-apartment-special-2028'
CAT = '양도소득세'
DATE = '2026-12-25'
TITLE = '조정대상지역에 매입임대 아파트를 갖고 계신 임대사업자라면 — 2028년 한 해 동안 팔면 중과 +10%p(3주택 이상 +15%p)·장기보유 공제 적용, 공공임대 공급자에게 팔면 2027년 25%·2028년 15% 감면, 그 뒤에는 장기임대 특례 공제 배제'
DESC = '2026년 12월 22일 공포된 개정 조세특례제한법(법률 제22152호) 제97조의11이 신설되었습니다. 종전 민간임대주택법상 장기일반·단기 민간매입임대주택 중 아파트로서 조정대상지역에 있는 주택(매입임대아파트)을 적용기간(원칙 2028년 1월 1일~12월 31일) 중 양도하면 다주택 중과세율을 2주택 +10%p, 3주택 이상 +15%p로 하고 장기보유(장기거주) 공제를 적용하며, 종전 장기일반민간임대주택등은 임대기간 양도소득에 30% 공제율을 적용합니다. 공공지원민간임대·공공매입임대 공급 사업자에게 양도하면 2027년 25%, 2028년 15% 감면(거주자별 2억 원·1억 원 한도). 적용기간 후 양도하면 종전 제97조의3 특례 배제. 세부 요건·예외 기간은 대통령령. 2026-12-25 공포 법령 기준.'
OGDESC = '조세특례제한법 제97조의11(2027.1.1. 시행, ③④는 2028.1.1.), 법률 제22152호 부칙 제1조'
TAGS = ['임대사업자', '매입임대아파트', '조정대상지역', '다주택중과', '2027세법개정', '부산세무사']
ALTS = ['매입임대아파트 과세특례 (표지)', '매입임대아파트 과세특례 (상담 질문)', '매입임대아파트 과세특례 (2028년 양도)', '매입임대아파트 과세특례 (O·X 퀴즈)', '매입임대아파트 과세특례 (계산 예시)', '매입임대아파트 과세특례 (주의할 것)', '매입임대아파트 과세특례 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
2020년 법 개정으로 <b>아파트 매입임대 등록 제도가 폐지</b>되면서, 그 전에 등록해 둔 <b>조정대상지역 아파트</b>를 가진 임대사업자분들은 "언제, 어떻게 팔아야 하나" 고민이 많으셨습니다. <b>2026년 12월 22일 공포된 개정 조세특례제한법</b>에 이분들을 위한 <b>"조정대상지역 내 매입임대아파트에 대한 양도소득세 과세특례"</b>(제97조의11)가 새로 생겼습니다. 핵심은 <b>정해진 기간(원칙 2028년 한 해) 안에 팔면 세금을 덜어 주고</b>, 그 뒤에 팔면 기존의 장기임대 특례 공제를 더 이상 주지 않는다는 것입니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li><b>대상</b>: 종전 민간임대주택법의 장기일반·단기 <b>민간매입임대주택 중 아파트</b>(도시형 생활주택 제외)로서 <b>조정대상지역</b>에 있는 주택(시행령으로 범위 확정).</li><li><b>적용기간(원칙 2028. 1. 1.~12. 31.) 중 양도</b>: 다주택 중과세율 <b>2주택 +10%p, 3주택 이상 +15%p</b>, 장기보유(장기거주) 공제 적용. 종전 장기일반민간임대주택등은 임대기간 양도소득에 <b>30%</b> 공제율.</li><li><b>공공지원민간임대·공공매입임대 공급 사업자에게 양도</b>: 2027년 <b>25%</b>, 2028년 <b>15%</b> 감면(거주자별 한도 2억 원·1억 원). 적용기간 후 양도하면 종전 장기임대 특례(제97조의3) 공제는 적용하지 않습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제97조의11, 법률 제22152호(2026. 12. 22. 공포) 부칙 제1조 / 2026-12-25 공포 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"예전에 등록한 조정지역 아파트 임대주택, 임대기간 끝나면 팔려고 하는데 중과가 걱정이에요."</div>

<h2>1. 적용기간 중 양도하면</h2>
<div class="tbl"><table>
<tr><th>항목</th><th>내용</th><th>근거</th></tr>
<tr><td>적용기간</td><td>원칙 <b>2028년 1월 1일~12월 31일</b>. 임대의무기간 중, 조정대상지역 신규 지정, 재개발·재건축 시행 등은 시행령으로 정하는 기간</td><td>제97조의11⑧</td></tr>
<tr><td>개인 — 2주택 중과 대상(소득세법 제104조⑦1·2호)</td><td>기본세율 <b>+10%p</b></td><td>같은 조 ①</td></tr>
<tr><td>개인 — 3주택 이상 중과 대상(같은 항 3·4호)</td><td>기본세율 <b>+15%p</b></td><td>같은 조 ①</td></tr>
<tr><td>장기보유(장기거주) 공제</td><td>중과 대상이어도 소득세법 제95조②의 공제액 적용</td><td>같은 조 ③</td></tr>
<tr><td>종전 장기일반민간임대주택등(종전 제97조의3)</td><td>임대기간 중 발생한 양도소득에 <b>30%</b> 공제율</td><td>같은 조 ④</td></tr>
<tr><td>법인</td><td>주택 양도 추가 법인세를 양도소득의 <b>10%</b>로</td><td>같은 조 ②</td></tr>
</table></div>
<p class="small">※ 적용기간이 지난 뒤 ④가 적용되는 주택을 팔면 종전 제97조의3(장기임대 장기보유특별공제 특례)을 적용하지 않습니다(같은 조 ⑤). 특례를 받으려면 신청해야 합니다(같은 조 ⑨). 대상 주택·예외 기간 등은 시행령으로 정하며, 이 글을 쓰는 2026년 12월 25일 현재 공포되지 않았습니다.</p>

<h2>2. 공공임대 공급 사업자에게 팔면 감면</h2>
<div class="tbl"><table>
<tr><th>양도 시기</th><th>감면율</th><th>거주자별 한도</th></tr>
<tr><td>2027년 1월 1일~12월 31일</td><td>양도소득세의 <b>25%</b></td><td>2억 원</td></tr>
<tr><td>2028년 1월 1일~12월 31일</td><td>양도소득세의 <b>15%</b></td><td>1억 원</td></tr>
</table></div>
<p class="small">※ 매입임대아파트를 공공지원민간임대주택(민간매입임대) 또는 공공매입임대주택으로 공급하려는 시행령상 사업자에게 양도하는 경우입니다. 시행령 예외 적용기간이 있는 경우 기간 구분이 달라집니다. 공동소유이면 한도를 지분 비율로 나눕니다(같은 조 ⑦).</p>

<h2>3. 계산 예시 (가상 사례)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>2027년 양도</th><th>2028년 양도</th></tr>
<tr><td>양도소득세 산출세액 1억 원 — 공공임대 공급 사업자에게 양도</td><td>감면 <b>2,500만 원</b>(25%)</td><td>감면 <b>1,500만 원</b>(15%)</td></tr>
</table></div>
<p class="small">※ python으로 계산·검산한 가상 사례입니다. 지방소득세·농어촌특별세 등은 별도입니다. 적용기간 중 일반 양도의 세율·공제 효과는 보유 주택 수, 보유·임대기간에 따라 크게 달라지므로 개별 계산이 필요합니다.</p>

<h2>4. 임대사업자께서 챙기실 것</h2>
<ul class="check">
<li>☐ 내 임대주택이 <b>종전 법에 따른 아파트 매입임대</b>인지, <b>조정대상지역</b>에 있는지 확인하세요.</li>
<li>☐ <b>임대의무기간</b>이 남아 있으면 적용기간이 달리 정해질 수 있습니다(시행령).</li>
<li>☐ 종전 장기임대 특례(제97조의3)를 기대하셨다면, <b>적용기간 후 양도 시 배제</b>된다는 점을 꼭 고려하세요(<a href="/column/285-long-term-rental-housing-special-deduction-70.html">칼럼 285</a>).</li>
<li>☐ 2027~2028년 다주택 중과 완화(<a href="/column/327-multi-home-surcharge-relief-2027.html">칼럼 327</a>), 거주주택 비과세 특례(<a href="/column/110-rental-owner-residence-exemption.html">칼럼 110</a>)와 함께 매도 순서를 계획하세요.</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>임대사업자 등록증·임대조건 신고증명서</td><td>임대주택 유형·등록일</td></tr>
<tr><td>등기부등본·취득 서류</td><td>취득일·취득가액</td></tr>
<tr><td>보유 주택 목록</td><td>중과 대상 주택 수</td></tr>
<tr><td>매수 예정자 정보</td><td>공공임대 공급 사업자 해당 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2026.12.25 공포 법령 기준'
def HD(): return '<div class="ver">2026 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-navy">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#ffd27a;opacity:.25"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#9ec5ff;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-doc.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">조정지역 매입임대 아파트</div><div class="t">2028년 안에 팔면<br>중과 완화</div><div class="series">양도세 절세 series 42편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-cream">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#a0522d">임대사업자의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 님</div><div class="say">조정지역 임대 아파트,<br>팔면<br><span class="mk">중과인가요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">2028년 적용기간엔<br><span class="hl">+10%p</span>예요</div></div>
<img class="ch" src="ch/smile-doc.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#a0522d">2028년 양도 →</div>
{FT(2, False)}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">적용기간(원칙 2028년) 양도</div><div class="h1" style="margin-top:8px">이렇게 덜어 줘요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#e0463c">①</div><div class="tx">2주택 중과<br><span style="color:#c0392b">+10%p</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">3주택 이상 중과<br><span style="color:#1b5fa8">+15%p</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">③</div><div class="tx">장기보유 공제<br><span style="color:#1f8a57">적용</span></div></div>
</div>
{FT(3, True, '조특법 제97조의11①③⑧')}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:60px;font-weight:900;line-height:1.3;letter-spacing:-2px">적용기간이 지나서<br>팔아도 장기임대<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">특례 공제 그대로?</span></div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wow-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 종전 제97조의3<br><b style="font-weight:900">특례를 배제</b>해요.</div>
{FT(4, True, '조특법 제97조의11⑤')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">공공임대 공급 사업자에게 양도 (가상)</div><div class="h1" style="font-size:62px;margin-top:6px">산출세액 1억 원</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>2027년 25%</small><b style="color:#2fa36b;font-size:58px">2,500만</b></div><div class="op">→</div><div class="bx"><small>2028년 15%</small><b style="color:#ff5c8a;font-size:58px">1,500만</b></div></div>
<div class="total" style="top:610px"><small>거주자별 한도</small><b>2억 · 1억 원</b><span>2027년 · 2028년</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">감면액<br><b style="color:#e0463c">2027년이 더 커요</b></div>
{FT(5, True, '조특법 제97조의11⑥⑦')}</div>""",
f"""<div class="c bg-night">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:34px">매도 전에</div><div class="h1" style="margin-top:8px">이것만 확인</div></div>
<div class="rows" style="top:390px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">아파트 매입임대<br><span style="color:#1f8a57">종전 법 등록 여부</span></div></div>
 <div class="row"><div class="ic" style="background:#3d8bff">②</div><div class="tx">임대의무기간<br><span style="color:#1b5fa8">남았는지 확인</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">특례 신청<br><span style="color:#c0392b">신고 때 꼭</span></div></div>
</div>
{FT(6, True, '조특법 제97조의11⑧⑨')}</div>""",
CTA('임대 아파트 매도,', '<span class="hl">적용기간</span>부터 확인하세요!', '2026.12.25'),
]
