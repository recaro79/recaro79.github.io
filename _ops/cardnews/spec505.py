import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 505
SERIES = '41'
SLUG = 'startup-fund-gift-special-incorporation-allowed-excluded-industries'
CAT = '증여세'
DATE = '2027-01-01'
TITLE = '창업자금 증여세 특례를 받은 개인사업, 법인으로 바꿔도 될까요? — 이월과세 요건을 갖춘 법인전환은 사후관리 위반이 아닙니다, 단 어린이놀이학원·심리상담센터는 대상 업종이 아닙니다'
DESC = '창업자금 증여세 과세특례(5억 원 공제 후 10%)를 받은 뒤 창업 후 10년 안에 사업을 폐업하면 증여세와 이자상당액이 추징되지만, 최초 창업 이후 영업상 필요 또는 사업전환을 위한 1회·2년 이내 휴업·폐업은 제외됩니다(조특령 제27조의5⑩2호나목). 국세청은 조특법 제32조 이월과세가 적용되는 현물출자나 사업양수도로 법인전환하는 경우가 이에 해당한다고 보았습니다(서면법규과-1016, 서면-2015-상속증여-0009). 또 어린이놀이학원과 심리상담센터는 특례 대상 업종이 아니라고 회신했습니다(서면-2025-상속증여-4781, 2026.4.13.). 2027-01-01 현행 법령 기준.'
OGDESC = '조세특례제한법 제6조③·제30조의5·제32조, 시행령 제27조의5⑩, 국세청 서면법규과-1016, 서면-2015-상속증여-0009, 서면-2025-상속증여-4781'
TAGS = ['증여세', '창업자금', '과세특례', '법인전환', '사후관리', '부산세무사']
ALTS = ['창업자금 특례 법인전환 (표지)', '법인전환 문의 (상담 질문)', '법인전환하면 추징 O·X 퀴즈', '괜찮은 경우·안 되는 경우 (목록)', '핵심 숫자 (숫자 타일)', '세액 비교 예시 (계산 예시)', '창업자금 상담 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
부모님께 <b>창업자금</b>을 받아 <b>5억 원 공제·10% 세율</b>의 증여세 특례로 개인사업을 시작한 분들이, 사업이 커지면 <b>법인전환</b>을 고민하게 됩니다. "창업 후 10년 안에 폐업하면 추징"이라는 규정 때문에 걱정하시는데, 요건을 갖춘 법인전환은 괜찮다는 것이 국세청 해석입니다. 반대로 <b>업종</b>을 잘못 고르면 처음부터 특례가 안 됩니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>창업 후 10년 안에 <b>폐업·휴업</b>하면 창업자금 증여세와 이자상당액이 추징되지만, <b>영업상 필요·사업전환을 위한 1회, 2년 이내</b> 휴업·폐업은 제외됩니다(조특령 제27조의5⑩2호나목).</li><li><b>이월과세(조특법 제32조)</b>가 적용되는 <b>현물출자·사업양수도</b>로 법인전환하면 이 예외에 해당합니다(서면법규과-1016, 서면-2015-상속증여-0009).</li><li>특례는 조특법 제6조③의 업종만 대상입니다. <b>어린이놀이학원·심리상담센터</b>는 대상이 아니라는 2026년 회신이 있습니다.</li></ol>
<div class="small" style="margin-top:8px">(조세특례제한법 제30조의5, 시행령 제27조의5 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"3년 전 아버지께 10억 원을 받아 창업자금 특례로 카페를 시작했는데, 매출이 늘어 법인으로 바꾸려 합니다. 개인사업자를 폐업하면 증여세를 다시 내야 하나요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>조특법 제30조의5①</td><td>18세 이상 거주자가 제6조③ 업종 중소기업을 창업할 목적으로 60세 이상 부모에게 토지·건물 등(양도세 과세대상 자산)을 제외한 재산을 받으면, 50억 원(10명 이상 신규 고용 시 100억 원) 한도로 <b>5억 원 공제 후 10%</b></td></tr>
<tr><td>같은 조 ②④</td><td>증여받은 날부터 <b>2년 이내 창업</b>, <b>4년이 되는 날까지</b> 창업자금 모두 사용. 개인사업의 법인전환, 폐업 후 같은 사업 재개 등은 "창업"으로 보지 않음</td></tr>
<tr><td>같은 조 ⑥6호, 시행령 ⑩2호</td><td>창업 후 10년 이내 폐업·휴업하면 창업자금등에 증여세·이자상당액 부과. 다만 가. 부채가 자산을 초과해 폐업, 나. <b>최초 창업 이후 영업상 필요 또는 사업전환을 위하여 1회에 한하여 2년(폐업은 다시 개업할 때까지 2년) 이내</b> 휴업·폐업은 제외</td></tr>
<tr><td>같은 조 ⑧</td><td>창업자금은 기간에 관계없이 나중에 <b>상속재산에 가산</b>하는 증여재산으로 봄</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면법규과-1016<br>(2014.9.21.)</td><td>창업 후 10년 이내에 조특법 제32조가 적용되는 <b>현물출자</b>로 개인사업을 법인으로 전환하면 "영업상 필요 또는 사업전환을 위하여 폐업하는 경우"에 해당</td></tr>
<tr><td>서면-2015-상속증여-0009<br>(2015.2.26.)</td><td>조특법 제32조①의 <b>사업 양도·양수 방법</b>으로 법인전환하는 경우도 같음</td></tr>
<tr><td>서면-2025-상속증여-4781<br>(2026.4.13.)</td><td>특례는 제6조③ 업종 중소기업 창업에 적용되며, <b>어린이놀이학원·심리상담센터는 대상 업종이 아님</b>. 대상 업종 창업 여부는 실질에 따라 사실판단</td></tr>
</table></div>

<h2>3. 특례가 얼마나 유리한가 (예시)</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>창업자금 특례</th><th>일반 증여(성년 자녀)</th></tr>
<tr><td>증여액</td><td>10억 원</td><td>10억 원</td></tr>
<tr><td>공제</td><td>5억 원</td><td>5천만 원</td></tr>
<tr><td><b>증여세(산출)</b></td><td><b>5,000만 원</b>(5억 × 10%)</td><td><b>2억 2,500만 원</b>(9.5억, 30% 구간)</td></tr>
</table></div>
<p class="small">※ 신고세액공제 전 단순 비교입니다. 창업자금은 나중에 상속세 계산 때 기간 제한 없이 합산되고, 낸 증여세는 공제됩니다. 추징되면 상속세 및 증여세법에 따라 증여세를 다시 계산하고 이자상당액을 더해 내므로 사후관리가 중요합니다.</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>법인전환은 <b>이월과세 요건(조특법 제32조)</b>을 갖춘 현물출자·사업양수도 방식이어야 안전합니다. 법인전환의 기본은 <a href="/column/16-incorporation-conversion.html">칼럼 16</a>을 참고하세요.</li>
<li>예외는 <b>1회, 2년 이내</b>입니다. 개인사업자 폐업과 법인 개업 사이 공백을 길게 두지 마세요.</li>
<li>창업 전에 업종이 <b>조특법 제6조③ 업종</b>인지 먼저 확인하세요. 특례의 기본은 <a href="/column/49-startup-fund-gift-special.html">칼럼 49</a>에 정리했습니다.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 창업자금 특례 신고서·사용명세서</li>
<li>☐ 사업자등록증(업종 코드)</li>
<li>☐ 법인전환 방식(현물출자·사업양수도) 계약서</li>
<li>☐ 개인사업 폐업일·법인 개업일</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>특례 신고서</td><td>창업자금·사후관리 기간</td></tr>
<tr><td>재무상태표</td><td>법인전환 방식 선택</td></tr>
<tr><td>업종 내역</td><td>제6조③ 해당 여부</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:90px;top:220px;width:120px;height:120px;background:#d9f2c4;opacity:.3"></div>
<div class="bokeh" style="left:860px;top:260px;width:90px;height:90px;background:#ffe3b0;opacity:.25"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">창업자금 특례 받은 개인사업</div><div class="t">법인전환해도<br>괜찮아요</div><div class="series">증여세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#11684a">대표님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">김○○ 대표님</div><div class="say">창업자금 특례로 시작,<br>법인으로 바꾸려면<br><span class="mk">증여세 추징되나요?</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">이월과세 법인전환은<br><span class="hl">추징 안 돼요</span></div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#11684a">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:56px;font-weight:900;line-height:1.3;letter-spacing:-2px">개인사업을 폐업하고<br>법인전환하면 <span style="background:linear-gradient(transparent 60%,#fff 60%)">무조건</span><br>추징된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 현물출자·사업양수도<br><b style="font-weight:900">법인전환은 예외예요</b></div>
{FT(3, True, '서면법규과-1016, 서면-2015-상속증여-0009')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">사후관리 체크</div><div class="h1" style="margin-top:8px">괜찮을까?</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#2fa36b">①</div><div class="tx">이월과세 법인전환<br><span style="color:#1f8a57">추징 X</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">②</div><div class="tx">10년 안에 그냥 폐업<br><span style="color:#c0392b">추징 O</span></div></div>
 <div class="row"><div class="ic" style="background:#e0463c">③</div><div class="tx">대상 아닌 업종<br><span style="color:#c0392b">특례 X</span></div></div>
</div>
{FT(4, True, '조특령 제27조의5⑩2호')}</div>""",
f"""<div class="c bg-forest">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">창업자금 특례</div><div class="h1" style="margin-top:8px">숫자로 기억</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">공제</div><div class="amt">5억</div></div>
 <div class="tile t-green"><div class="who">세율</div><div class="amt">10%</div></div>
 <div class="tile t-orange"><div class="who">창업 기한</div><div class="amt">2년</div></div>
 <div class="tile t-violet"><div class="who">사후관리</div><div class="amt">10년</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">폐업 예외는 1회·2년 이내예요</div>
{FT(5, True, '조특법 제30조의5')}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#1b5fa8">10억 원 증여 예시</div><div class="h1" style="font-size:62px;margin-top:6px">특례의 힘</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>창업자금 특례</small><b style="font-size:50px">5,000만</b></div><div class="op">vs</div><div class="bx"><small>일반 증여</small><b style="font-size:50px">2억 2,500만</b></div></div>
<div class="total" style="top:610px"><small>추징되면 상증법으로</small><b>다시 계산 + 이자</b><span>산출세액 · 신고세액공제 전</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">법인전환 전에<br><b style="color:#e0463c">꼭 상담하세요!</b></div>
{FT(6, True, '조특법 제30조의5⑥')}</div>""",
CTA('창업자금 특례를 받으셨다면,', '<span class="hl">사후관리</span>부터 확인해요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
