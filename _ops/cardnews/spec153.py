TEMPLATE = 'template.html'  # v1 양식 유지(2026-12-11 자녀세액공제 연령 수정 재렌더)
NUM = 153
SLUG = 'dual-income-dependent-deduction'
CAT = '종합소득세'
DATE = '2026-12-11'
TITLE = '맞벌이 부부, 부양가족 공제는 누가 받을까요? — 1명당 150만 원·70세 이상 100만 원 추가, 소득 100만 원(근로 500만 원) 요건, 자녀세액공제(2026년 9세 이상)와 한계세율 비교'
DESC = '부양가족 기본공제는 1명당 150만 원(60세 이상 직계존속, 20세 이하 자녀 등, 연 소득금액 100만 원 이하·근로소득만 있으면 총급여 500만 원 이하), 70세 이상 100만 원·장애인 200만 원 추가, 자녀세액공제(2026년 귀속 9세 이상·2017년생 제외, 2030년부터 13세 이상) 25만·55만 원. 같은 가족은 한 사람만 공제하고 12월 31일 현재로 판정. 소득세법 제50조·제51조·제53조·제59조의2 기준. 2026-11-20 현행 법령 기준.'
OGDESC = '소득세법 제50조·제51조·제53조·제59조의2'
TAGS = ['종합소득세', '연말정산', '부양가족공제', '맞벌이', '자녀세액공제', '부산세무사']
ALTS = ['부양가족 공제 (표지)', '부양가족 공제 (기본공제)', '부양가족 공제 (추가공제)', '부양가족 공제 (자녀세액공제)', '부양가족 공제 (계산 사례)', '부양가족 공제 (점검)', '부양가족 공제 (상담 안내)']

BODY = '''<p>안녕하세요. 세무법인 인성 남기원 세무사입니다.<br>
연말정산 시즌이 다가오면 맞벌이 부부께서 “아이들과 부모님 공제는 누가 받는 게 좋을까요?”라고 많이 물으십니다. 부양가족 한 사람은 <b>한 사람만</b> 공제받을 수 있고, 공제 요건은 <b>12월 31일 현재</b> 상황으로 판단합니다. 요건과 유리한 선택 방법을 정리해 드립니다.</p>

<div class="sum">
<div class="t">📌 핵심 3줄 요약</div>
<ol><li>부양가족 1명당 <b>기본공제 150만 원</b>: 60세 이상 부모님, 20세 이하 자녀 등으로 <b>연 소득금액 100만 원 이하</b>(근로소득만 있으면 <b>총급여 500만 원 이하</b>)여야 합니다. 장애인은 나이 제한이 없습니다.</li><li>추가공제는 <b>70세 이상 100만 원</b>, <b>장애인 200만 원</b> 등이고, <b>자녀세액공제</b>는 2026년 귀속 9세 이상(2017년생 제외) 자녀(손자녀 포함) 1명 25만 원, 2명 55만 원, 3명부터 1명당 40만 원 추가, 출산·입양한 해에는 30·50·70만 원입니다.</li><li>같은 가족을 부부가 <b>중복으로 공제할 수 없고</b>, 소득공제는 <b>한계세율이 높은 쪽</b>이 받으면 절세 효과가 큽니다. 다만 다른 공제 한도·요건과 함께 따져야 합니다.</li></ol>
<div class="small" style="margin-top:8px">(소득세법 제50조·제51조·제53조·제59조의2, 부칙(2026.4.21.) 제2조 / 2026-12-11 현행 법령 기준 · 2026-11-20 게시 후 자녀세액공제 나이 기준 개정 반영해 수정)</div>
</div>

{{CARDNEWS}}
<div class="quote">"남편은 연봉 8천만 원, 저는 5천만 원입니다. 아이 둘과 시아버지 공제를 누가 받으면 좋을까요?"</div>

<h2>사례로 먼저 보겠습니다</h2>
<p><b>임○○ 님 부부</b>는 맞벌이로, 남편 총급여 <b>8,000만 원</b>, 아내 총급여 <b>5,000만 원</b>입니다. 자녀는 10세·6세 두 명이고, 따로 사시는 시아버지(72세)는 소득이 없습니다. 남편의 한계세율은 24%, 아내는 15%라고 가정합니다(지방소득세 별도).</p>
<p class="small">※ 이해를 돕기 위해 구성한 가상 사례입니다.</p>

<h2>1. 기본공제 요건</h2>
<div class="tbl"><table>
<tr><th>대상</th><th>나이</th><th>소득 요건</th></tr>
<tr><td>본인</td><td>—</td><td>—</td></tr>
<tr><td>배우자</td><td>—</td><td>연 소득금액 100만 원 이하(근로소득만 있으면 총급여 500만 원 이하)</td></tr>
<tr><td>직계존속(부모·조부모, 배우자의 부모 포함)</td><td><b>60세 이상</b></td><td rowspan="3">연 소득금액 100만 원 이하<br>(근로소득만 있으면 총급여 500만 원 이하)</td></tr>
<tr><td>직계비속·입양자(자녀·손자녀)</td><td><b>20세 이하</b></td></tr>
<tr><td>형제자매</td><td>20세 이하 또는 60세 이상</td></tr>
</table></div>
<p class="small">※ 장애인은 나이 제한이 없습니다(제50조제1항제3호). 부모님은 <b>주거 형편상 따로 사셔도</b> 생계를 같이하는 것으로 봅니다(제53조제3항). 공제 여부는 <b>그해 12월 31일 현재</b>로 판단하고, 나이는 그해 중 해당 나이가 되는 날이 있으면 인정합니다(제53조제4항·제5항).</p>

<h2>2. 추가공제와 자녀세액공제</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>금액</th><th>근거</th></tr>
<tr><td>경로우대(70세 이상)</td><td>1명당 연 100만 원</td><td>제51조제1항제1호</td></tr>
<tr><td>장애인</td><td>1명당 연 200만 원</td><td>같은 항 제2호</td></tr>
<tr><td>부녀자(종합소득금액 3천만 원 이하 등)</td><td>연 50만 원</td><td>같은 항 제3호</td></tr>
<tr><td>한부모</td><td>연 100만 원(부녀자와 중복 시 한부모)</td><td>같은 항 제6호</td></tr>
<tr><td>자녀세액공제(2026년 귀속 9세 이상·2017년생 제외, 해마다 1세씩 올라 2030년부터 13세 이상, 손자녀 포함)</td><td>1명 25만 원, 2명 55만 원, 3명 이상 55만 원 + 초과 1명당 40만 원</td><td>제59조의2제1항</td></tr>
<tr><td>출산·입양 세액공제</td><td>첫째 30만, 둘째 50만, 셋째 이상 70만 원</td><td>제59조의2제3항</td></tr>
</table></div>

<h2>3. 임○○ 님 부부 사례 계산</h2>
<div class="tbl"><table>
<tr><th>구분</th><th>남편이 공제 (한계세율 24%)</th><th>아내가 공제 (한계세율 15%)</th></tr>
<tr><td>자녀 2명 기본공제</td><td>300만 원</td><td>300만 원</td></tr>
<tr><td>시아버지 기본공제 + 경로우대</td><td>150만 + 100만 원</td><td>150만 + 100만 원</td></tr>
<tr><td>인적공제 합계</td><td>550만 원</td><td>550만 원</td></tr>
<tr><td>줄어드는 세금(지방소득세 포함)</td><td><b>약 145만 2천 원</b></td><td>약 90만 7,500원</td></tr>
<tr><td>자녀세액공제(나이 기준 충족 1명)</td><td colspan="2">25만 원 (자녀를 공제받는 쪽)</td></tr>
</table></div>
<p>같은 550만 원 공제라도 한계세율이 높은 남편이 받으면 약 <b>54만 원</b> 더 절세됩니다. 다만 시아버지는 남편의 직계존속이므로 아내도 공제받을 수 있지만(배우자의 직계존속 포함), 한 사람만 받아야 합니다. 의료비처럼 <b>총급여의 일정 비율을 넘어야</b> 공제되는 항목은 오히려 급여가 적은 쪽이 유리할 수 있어, 전체를 함께 계산해 보시는 것이 좋습니다.</p>
<p class="small">※ 가상 사례이며 한계세율을 가정해 python으로 계산·검산한 추정치입니다. 실제 절세액은 다른 공제와 과세표준 구간에 따라 달라집니다.</p>

<h2>4. 이렇게 점검하세요</h2>
<ul class="check">
<li>☐ 부모님의 연금·이자·임대 등 <b>소득금액이 100만 원 이하</b>인지 확인했다(근로소득만 있으면 총급여 500만 원).</li>
<li>☐ 형제자매와 <b>부모님 공제를 중복</b>하지 않았다.</li>
<li>☐ 부부 중 <b>한계세율이 높은 쪽</b>을 기준으로 배분을 검토했다.</li>
<li>☐ 자녀세액공제는 <b>2026년 9세 이상(2017년생 제외)</b>부터(2030년까지 13세 이상으로 단계 상향, <a href="/column/226-child-birth-adoption-tax-credit.html">칼럼 226</a>), 출산한 해에는 출산·입양 공제를 확인했다.</li>
<li>☐ 장애인 가족은 <b>장애인증명서</b>로 나이와 관계없이 공제를 챙겼다.</li>
</ul>
<p>연말정산은 부부가 함께 설계하면 결과가 달라집니다. 놓친 공제는 5년 안에 경정청구로 돌려받을 수 있으니(<a href="/column/109-income-tax-refund-claim.html">칼럼 109</a>) 편하게 상의해 주세요.</p>

<h2>상담 때 준비하시면 좋은 자료</h2>
<div class="tbl"><table>
<tr><th>자료</th><th>확인 내용</th></tr>
<tr><td>가족관계증명서·주민등록표 등본</td><td>부양가족 범위, 동거 여부</td></tr>
<tr><td>부모님 소득 자료(연금·이자·임대 등)</td><td>소득금액 100만 원 요건</td></tr>
<tr><td>장애인증명서(해당 시)</td><td>장애인 추가공제, 나이 제한 없음</td></tr>
<tr><td>부부 각자의 예상 총급여</td><td>누가 공제받는 것이 유리한지</td></tr>
<tr><td>작년 연말정산 내역</td><td>중복 공제 여부</td></tr>
</table></div>
<p class="small">※ 상담 요청 시 주민등록번호, 계좌번호, 서류 원본은 문자나 카카오톡으로 보내지 않으셔도 됩니다. 상담 때 필요한 자료를 따로 안내해 드리겠습니다.</p>
<div class="cta">
<p><b>📞 상담 안내</b></p>
<p>세무법인 인성 남기원 세무사</p>
<p>부산광역시 연제구 월드컵대로 153 연희빌딩 3층</p>
<p>평일 09:00~18:00 · ☎ 010-7741-4822 · recaro798@gmail.com</p>
<p style="font-size:14px;opacity:.9">그 외 시간에는 카카오톡 채널이나 문자로 상담 요청을 남겨 주시면, 상담 가능한 시간에 연락드리겠습니다.</p>
<div class="btns"><a class="btn kakao" href="https://pf.kakao.com/_wdZNX/chat" target="_blank" rel="noopener">💬 카카오톡 상담</a><a class="btn gold" href="tel:01077414822">☎ 전화 상담</a><a class="btn line" href="sms:01077414822">문자 상담</a></div>
</div>
'''

F = '<div class="foot"><b>세무법인 인성 남기원 세무사</b><span>{} / 7</span></div>'
CARDS = [
'<div class="c navy pad"><span class="tag">연말정산</span><div class="gold serif" style="font-size:42px;font-weight:700;margin-top:90px">맞벌이 부부라면</div><div class="h serif" style="font-size:76px;margin-top:30px">부양가족 공제<br><em>누가</em><br>받을까요?</div><div class="swipe">넘겨 보세요 →</div><div class="foot"><b>세무법인 인성 남기원 세무사</b><span>2026.11.20 현행 법령 기준</span></div></div>',
'<div class="c cream pad"><div class="no">01</div><span class="tag">기본공제</span><div class="h serif" style="font-size:60px">1명당<br><em>150만 원</em></div><div class="list" style="margin-top:30px"><div class="it"><div class="n">1</div><div><b>부모님 60세 이상</b><span>따로 사셔도 가능</span></div></div><div class="it"><div class="n">2</div><div><b>자녀 20세 이하</b><span>장애인은 나이 무관</span></div></div><div class="it"><div class="n">3</div><div><b>소득 100만 원 이하</b><span>근로만 있으면 총급여 500만</span></div></div></div><div class="law" style="margin-top:20px">소득세법 제50조 · 제53조</div>' + F.format(2) + '</div>',
'<div class="c navy pad"><div class="no">02</div><span class="tag">추가공제</span><div class="h serif" style="font-size:60px">70세 이상 100만<br><em>장애인 200만</em></div><div class="list" style="margin-top:24px"><div class="it"><div class="n">1</div><div><b>경로우대</b><span>70세 이상 100만 원</span></div></div><div class="it"><div class="n">2</div><div><b>장애인</b><span>200만 원</span></div></div><div class="it"><div class="n">3</div><div><b>부녀자 · 한부모</b><span>50만 · 100만 원</span></div></div></div><div class="law">소득세법 제51조</div>' + F.format(3) + '</div>',
'<div class="c cream pad"><div class="no">03</div><span class="tag">자녀세액공제</span><div class="h serif" style="font-size:58px">9세 이상 자녀<br><em>25만 · 55만 원</em></div><div class="box"><div class="t">2026년 9세 이상(2017년생 제외·손자녀 포함)</div><div class="f" style="font-size:32px">1명 25만 · 2명 55만<br>3명부터 1명당 40만 원 추가</div></div><div class="box" style="margin-top:26px"><div class="t">출산·입양한 해</div><div class="f" style="font-size:32px">첫째 30만 · 둘째 50만 · 셋째 70만</div></div><div class="law">소득세법 제59조의2</div>' + F.format(4) + '</div>',
'<div class="c navy pad"><div class="no">04</div><span class="tag">계산 사례</span><div class="h serif" style="font-size:52px">자녀 2명 + 72세 부친<br>인적공제 550만</div><div class="sub" style="font-size:28px;margin-top:22px">한계세율 가정, 지방세 포함 (가상 사례)</div><div class="cmp"><div class="a"><small>아내(15%)가 공제</small><strong>90.8만 원</strong><i>절세 추정</i></div><div class="b"><small>남편(24%)이 공제</small><strong>145.2만 원</strong><i>절세 추정</i></div></div><div class="diff">차이 <span>약 54만 원</span></div><div class="law">가상 사례 · python 검산</div>' + F.format(5) + '</div>',
'<div class="c cream pad"><div class="no">05</div><span class="tag">꼭 확인</span><div class="h serif" style="font-size:62px">놓치기 쉬운<br>3가지</div><div class="list" style="margin-top:36px"><div class="it"><div class="n">!</div><div><b>중복 공제 금지</b><span>형제자매·부부 사이</span></div></div><div class="it"><div class="n">!</div><div><b>12월 31일 기준</b><span>그해 상황으로 판정</span></div></div><div class="it"><div class="n">!</div><div><b>의료비는 따로</b><span>급여 적은 쪽이 유리할 수도</span></div></div></div><div class="law">소득세법 제50조제3항 · 제53조제4항</div>' + F.format(6) + '</div>',
'<div class="c navy pad"><div class="gold serif" style="font-size:40px;font-weight:700">연말정산, 부부가 함께 설계</div><div class="h serif" style="font-size:80px;margin-top:20px">먼저 상의하세요</div><div class="cta-p"><img class="ph" src="profile.jpg"><div class="r"><small>지점대표세무사</small><b class="serif">남기원</b><span>세무법인 인성 · 세무 경력 20년</span></div></div><div class="contact"><img src="qr.png"><div><div class="tel">010-7741-4822</div><p>카카오톡 상담: QR을 찍어 주세요<br>평일 09:00~18:00<br>recaro79.github.io</p></div></div><div class="foot"><b>세무법인 인성</b><span>부산 연제구 월드컵대로 153</span></div></div>',
]
