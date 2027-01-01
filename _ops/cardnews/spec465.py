import runpy, os
_D = os.path.dirname(os.path.abspath(__file__))
_B = runpy.run_path(os.path.join(_D, 'spec196.py'))
_CTA = _B['BODY'][_B['BODY'].index('<p class="small">※ 상담 요청 시'):]
CTA = runpy.run_path(os.path.join(_D, 'cta.py'))['CTA']

NUM = 465
SERIES = '66'
SLUG = 'auction-assumed-tenant-deposit-acquisition-cost'
CAT = '양도소득세'
DATE = '2027-01-01'
TITLE = '경매로 낙찰받은 집을 파실 때 — 낙찰자가 떠안아 돌려준 대항력 있는 임차인 보증금도 취득가액에 넣을 수 있습니다, 소유권 확보 소송비용도 포함됩니다'
DESC = '경매로 취득한 주택의 취득가액은 낙찰가(경락가액)가 기본이지만, 주택임대차보호법 제3조의 대항력 있는 임차인 보증금으로서 낙찰자(매수인)가 부담한 금액(구상권을 행사할 수 없는 것에 한함)은 취득가액에 포함됩니다(국세청 서면-2019-부동산-0047, 사전-2021-법규재산-1742, 부동산거래관리과-113). 임차인이 배당신청을 철회해 매수인이 별도로 부담하지 않은 보증금은 포함되지 않습니다(부동산납세과-181). 소유권 확보를 위한 소송비용·화해비용도 필요경비입니다(소득세법 시행령 제163조①2호·③2호). 2027-01-01 현행 법령 기준.'
OGDESC = '소득세법 제97조, 시행령 제163조①2호·③2호, 국세청 서면-2019-부동산-0047·사전-2021-법규재산-1742·부동산거래관리과-113·부동산납세과-181'
TAGS = ['양도소득세', '경매', '낙찰', '대항력', '임차보증금', '취득가액', '부산세무사']
ALTS = ['경매 낙찰 주택 취득가액 (표지)', '인수한 보증금 문의 (상담 질문)', '보증금 취득가액 포함 O·X 퀴즈', '취득가액에 넣는 것 (목록)', '포함 요건 (숫자 타일)', '보증금 포함 여부 세액 비교 (계산 예시)', '경매 주택 양도 (상담 안내)']

BODY = """<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
경매로 집을 낙찰받으면 낙찰가 외에 <b>대항력 있는 임차인의 보증금</b>을 낙찰자가 떠안아 돌려주는 경우가 많습니다. 나중에 그 집을 파실 때 "취득가액은 낙찰가만 되는지, 돌려준 보증금도 넣을 수 있는지" 문의를 자주 받습니다. 국세청 해석과 법령을 기준으로 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>경매로 취득한 집의 취득가액은 <b>낙찰가(경락가액)</b>가 기본입니다.</li><li>여기에 주택임대차보호법상 <b>대항력 있는 임차인의 보증금</b>으로서 낙찰자가 부담한 금액(<b>구상권을 행사할 수 없는 것</b>에 한함)을 <b>더합니다</b>(국세청 서면-2019-부동산-0047, 사전-2021-법규재산-1742).</li><li>취득이나 취득 후 <b>소유권 확보를 위한 소송비용·화해비용</b>도 필요경비에 들어갑니다(소득세법 시행령 제163조①2호·③2호).</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제97조, 시행령 제163조 / 2027-01-01 현행 법령 기준)</div>
</div>

{{CARDNEWS}}
<div class="quote">"경매로 1억 5천만 원에 낙찰받았는데, 선순위 세입자가 있어서 보증금 1억 원을 제가 따로 돌려줬습니다. 이번에 집을 팔려는데 취득가액이 1억 5천만 원뿐인가요?"</div>

<h2>1. 법은 이렇게 정하고 있습니다</h2>
<div class="tbl"><table>
<tr><th>조문</th><th>내용</th></tr>
<tr><td>소득세법 제97조①</td><td>양도가액에서 빼는 필요경비는 <b>취득가액</b>(취득에 든 실지거래가액), <b>자본적지출액 등</b>, <b>양도비 등</b></td></tr>
<tr><td>소득세법 시행령 제163조①1호</td><td>취득에 든 실지거래가액은 <b>취득원가에 상당하는 가액</b> 등을 합한 금액</td></tr>
<tr><td>소득세법 시행령 제163조①2호</td><td>취득에 관한 쟁송이 있는 자산의 <b>소유권 등을 확보하기 위해 직접 든 소송비용·화해비용</b>(다른 소득 계산 때 필요경비로 넣은 금액 제외)</td></tr>
<tr><td>소득세법 시행령 제163조③2호</td><td>취득한 <b>후</b> 쟁송이 있는 경우 소유권 확보를 위해 직접 든 소송비용·화해비용 — 세금계산서 등 증명서류를 받아 두거나 금융거래로 지출 사실이 확인되어야 함(③ 각 호 외의 부분)</td></tr>
</table></div>

<h2>2. 국세청은 이렇게 봅니다</h2>
<div class="tbl"><table>
<tr><th>해석</th><th>내용</th></tr>
<tr><td>서면-2019-부동산-0047<br>(2019.1.10.)</td><td>경매로 취득한 주택을 팔 때 필요경비에는 주택임대차보호법 제3조의 <b>대항력 있는 전세보증금(구상권을 행사할 수 없는 것에 한함)</b>으로서 <b>매수인이 부담하는 금액</b>을 포함</td></tr>
<tr><td>사전-2021-법규재산-1742<br>(2022.2.23.)</td><td>경매로 취득한 주택의 1순위 대항력 있는 임차인 보증금을 낙찰자가 반환한 사안에서 위 해석을 참조하도록 회신</td></tr>
<tr><td>부동산거래관리과-113<br>(2010.1.22.)</td><td>대항력 있는 전세보증금으로서 매수인이 부담하는 금액은 취득 실지거래가액에 포함하되 <b>구상권을 행사할 수 없는 것에 한하며</b>, 해당 여부는 <b>사실판단</b> 사항</td></tr>
<tr><td>부동산납세과-181<br>(2013.11.29.)</td><td>대항력 있는 임차인(낙찰자의 배우자)이 <b>배당신청을 철회</b>하고 낙찰자가 그 보증금을 <b>별도로 부담하지 않은</b> 경우 그 보증금은 취득가액에 포함되지 않음</td></tr>
</table></div>
<p class="small">※ "구상권을 행사할 수 없는 것"이란, 낙찰자가 임차인에게 돌려준 보증금을 전 소유자(채무자) 등에게 다시 청구해 받을 수 없는 경우를 말합니다. 나중에 돌려받을 수 있는 돈이라면 낙찰자의 취득원가로 보기 어렵기 때문입니다.</p>

<h2>3. 가상 사례로 보면</h2>
<p>낙찰가 1억 5천만 원, 낙찰자가 떠안아 돌려준 대항력 있는 임차인 보증금 1억 원(구상권 행사 불가), 3년 보유 후 3억 5천만 원에 양도하는 경우입니다. 1세대1주택 비과세 대상이 아니고 다주택 중과도 적용되지 않는 일반세율 주택으로 가정하고, 취득세·중개수수료 등 다른 필요경비는 생략했습니다.</p>
<div class="tbl"><table>
<tr><th>구분</th><th>낙찰가만 취득가액</th><th>보증금 포함</th></tr>
<tr><td>취득가액</td><td>1억 5,000만 원</td><td>2억 5,000만 원</td></tr>
<tr><td>양도차익</td><td>2억 원</td><td>1억 원</td></tr>
<tr><td>장기보유특별공제(3년, 6%)</td><td>1,200만 원</td><td>600만 원</td></tr>
<tr><td>과세표준(기본공제 250만 원 차감)</td><td>1억 8,550만 원</td><td>9,150만 원</td></tr>
<tr><td>양도소득세</td><td>5,055만 원</td><td>1,658만 5천 원</td></tr>
<tr><td><b>지방소득세 포함</b></td><td><b>5,560만 5천 원</b></td><td><b>1,824만 3,500원</b></td></tr>
</table></div>
<p>보증금을 빠뜨리면 세금을 <b>약 3,736만 원</b> 더 내게 됩니다.</p>
<p class="small">※ 가상 사례입니다. 실제 세액은 보유기간, 주택 수, 조정대상지역 여부, 다른 필요경비에 따라 달라집니다(세율: 소득세법 제55조①·제104조①, 장기보유특별공제: 제95조② 표1).</p>

<h2>4. 이런 점을 꼭 확인하세요</h2>
<ul>
<li>임차인이 경매에서 <b>배당을 받아 간 금액</b>은 낙찰가 안에서 나간 돈이므로 따로 더하지 않습니다. 낙찰자가 <b>낙찰가와 별도로</b> 돌려준 금액만 해당합니다.</li>
<li>돌려준 보증금을 전 소유자에게 <b>다시 청구할 수 있는(구상권이 있는)</b> 경우는 포함되지 않습니다. 포함 여부는 사실관계로 판단하므로 증빙이 중요합니다.</li>
<li>가족이 임차인이었던 경우처럼 실제로 보증금을 <b>주고받지 않았다면</b> 포함되지 않습니다(부동산납세과-181).</li>
<li>경매를 당한 쪽(전 소유자)의 세금은 <a href="/column/159-auction-sale-capital-gains-tax.html">칼럼 159</a>를 참고하세요.</li>
</ul>

<h2>5. 챙겨 두실 것</h2>
<ul class="check">
<li>☐ 매각허가결정문·대금 완납 영수증(낙찰가)</li>
<li>☐ 법원 <b>매각물건명세서</b>(대항력 있는 임차인·인수 보증금 표시)와 배당표</li>
<li>☐ 임차인에게 보증금을 돌려준 <b>계좌이체 내역</b>, 임대차계약서, 보증금 반환 영수증</li>
<li>☐ 소유권 확보 소송의 판결문·변호사 보수 세금계산서 등 지출 증빙</li>
</ul>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>매각물건명세서·배당표</td><td>대항력 여부, 임차인 배당액, 인수 보증금</td></tr>
<tr><td>보증금 반환 이체 내역</td><td>낙찰자가 실제로 부담한 금액</td></tr>
<tr><td>등기사항증명서</td><td>취득일·보유기간, 주택 수</td></tr>
</table></div>
""" + _CTA

BASIS = '2027.01.01 현행 법령 기준'
def HD(): return '<div class="ver">2027 Ver.</div><div class="brand"><img src="mark.png">세무법인 인성</div>'
def FT(n, basis=True, law=''): return (f'<div class="basis">{law + " · " if law else ""}{BASIS}</div>' if basis else '') + f'<div class="pg">{n} / 7</div>'

CARDS = [
f"""<div class="c bg-night">{HD()}
<div class="bokeh" style="left:100px;top:230px;width:110px;height:110px;background:#ffe3b0;opacity:.25"></div>
<div class="bokeh" style="left:850px;top:270px;width:90px;height:90px;background:#c4e0f2;opacity:.3"></div>
<div class="cv-glow"></div>
<img class="ch" src="ch/wow-magnify.svg" style="left:250px;top:150px;width:580px">
<div class="cv-shade"></div>
<div class="cv-txt"><div class="kick">경매로 낙찰받은 집</div><div class="t">떠안은 보증금,<br>취득가액에 넣으세요</div><div class="series">양도세 절세 series {SERIES}편</div></div>
{FT(1, False)}</div>""",
f"""<div class="c dk bg-sky">{HD()}
<div class="abs kick" style="left:60px;top:150px;font-size:40px;font-weight:900;color:#1b5fa8">고객님의 질문</div>
<div class="bub" style="left:60px;top:240px;width:840px"><div class="who">박○○ 고객님</div><div class="say">1억 5천에 낙찰받고<br>세입자 보증금 1억을<br><span class="mk">제가 따로 돌려줬어요</span></div></div>
<div class="bub r" style="right:60px;top:690px;width:680px"><div class="who">남기원 세무사</div><div class="say" style="font-size:44px">그 1억도<br><span class="hl">취득가액</span>에 들어가요</div></div>
<img class="ch" src="ch/smile-thumb.svg" style="left:10px;top:700px;width:380px">
<div class="abs" style="right:60px;top:1140px;font-size:36px;font-weight:900;color:#1b5fa8">퀴즈로 확인 →</div>
{FT(2, False)}</div>""",
f"""<div class="c dk bg-yellow">{HD()}
<div class="abs" style="left:60px;top:150px"><span class="badge">O X 퀴즈</span></div>
<div class="abs" style="left:60px;right:60px;top:240px;font-size:58px;font-weight:900;line-height:1.3;letter-spacing:-2px">경매 집 취득가액은<br><span style="background:linear-gradient(transparent 60%,#fff 60%)">낙찰가만</span> 인정된다?</div>
<div class="ox x" style="left:60px;top:640px"></div>
<img class="ch" src="ch/wink-none.svg" style="left:470px;top:620px;width:460px">
<div class="note" style="top:1020px">정답은 <b class="hl" style="font-weight:900">X</b>! 낙찰자가 떠안은<br><b style="font-weight:900">대항력 있는 보증금</b>도 더해요</div>
{FT(3, True, '국세청 서면-2019-부동산-0047')}</div>""",
f"""<div class="c bg-navy">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick hl" style="font-size:36px">경매 주택 필요경비</div><div class="h1" style="margin-top:8px">이것도 넣으세요</div></div>
<div class="rows" style="top:400px">
 <div class="row"><div class="ic" style="background:#3d8bff">①</div><div class="tx">낙찰가(경락가액)<br><span style="color:#1b5fa8">기본 취득가액</span></div></div>
 <div class="row"><div class="ic" style="background:#2fa36b">②</div><div class="tx">떠안은 임차 보증금<br><span style="color:#1f8a57">구상권 없는 것</span></div></div>
 <div class="row"><div class="ic" style="background:#e08a1e">③</div><div class="tx">소유권 확보 소송비용<br><span style="color:#b36b12">화해비용 포함</span></div></div>
</div>
{FT(4, True, '소득세법 시행령 제163조①2호·③2호')}</div>""",
f"""<div class="c bg-pink">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="font-size:34px;color:#fff3b0">보증금이 들어가려면</div><div class="h1" style="margin-top:8px">세 가지 확인</div></div>
<div class="tiles" style="top:390px">
 <div class="tile t-blue"><div class="who">임차인</div><div class="amt" style="font-size:50px">대항력 있음</div></div>
 <div class="tile t-green"><div class="who">낙찰자가</div><div class="amt" style="font-size:50px">따로 지급</div></div>
 <div class="tile t-orange"><div class="who">전 소유자에게</div><div class="amt" style="font-size:50px">구상권 X</div></div>
 <div class="tile t-violet"><div class="who">증빙</div><div class="amt" style="font-size:50px">이체 내역</div></div>
</div>
<div class="abs" style="left:60px;right:60px;top:1060px;font-size:32px;font-weight:800;color:#fff">배당으로 받아 간 돈·안 준 돈은 제외</div>
{FT(5, True, '부동산거래관리과-113, 부동산납세과-181')}</div>""",
f"""<div class="c dk bg-mint">{HD()}
<div class="abs" style="left:60px;right:60px;top:150px"><div class="kick" style="color:#11684a">3억 5천에 팔면 (가상·3년 보유)</div><div class="h1" style="font-size:62px;margin-top:6px">세금 차이는?</div></div>
<div class="eq" style="top:360px"><div class="bx"><small>낙찰가만</small><b style="font-size:50px">5,561만</b></div><div class="op">→</div><div class="bx"><small>보증금 포함</small><b style="font-size:50px">1,824만</b></div></div>
<div class="total" style="top:610px"><small>빠뜨리면 더 내는 세금</small><b>약 3,736만 원</b><span>지방소득세 포함 · 일반세율 가정</span></div>
<img class="ch" src="ch/smile-calc.svg" style="right:20px;top:880px;width:330px">
<div class="abs small" style="left:60px;width:640px;top:950px;color:#16213e">매각물건명세서와<br><b style="color:#e0463c">보증금 이체 내역 보관!</b></div>
{FT(6, True, '소득세법 제55조①·제95조②·제104조①')}</div>""",
CTA('경매로 산 집을 파신다면,', '<span class="hl">떠안은 보증금</span>부터 챙겨요!', '2027.01.01').replace('2026 Ver.', '2027 Ver.'),
]
