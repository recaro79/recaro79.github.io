import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s11_장기보유특별공제80"; KEY = -4
BASIS = "소득세법 제95조, 같은 법 시행령 제159조의4·제160조 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("12억 넘는 집 한 채", ["오래 살수록", "양도세가 줄어요"], "양도세 절세 series 3편", "wow-calc-sweat", bg="bg-night", glow="#bff5d8"),
 tiles("1세대1주택 장기보유특별공제", "최대 80%", [
   ("보유 10년 이상", "40", "%", "#3d8bff", "#e2eeff"),
   ("거주 10년 이상", "40", "%", "#ff5c72", "#ffe3e7"),
   ("합계 최대", "80", "%", "#18b48a", "#dcf7ee")],
   "· 보유 3년 12%부터 1년마다 4%씩 늘어요 (거주는 2년 8%부터)<br>· 12억 원 넘는 고가주택의 과세 부분에 적용돼요"),
 ox("보유는 10년인데<br>거주는 1년뿐이라면<br>그래도 80% 표?", "X", "거주 <span class='hl'>2년 미만</span>이면<br>일반 공제표(최대 30%)를 써요", "worry-none-sweat"),
 compare("20억에 파는 집, 10년 보유 (가상 사례)", "거주 2년 vs 거주 10년", ("거주 2년 · 48%", "2억 3,040만", "#ff5c72", 62), "vs", ("거주 10년 · 80%", "3억 8,400만", "#18b48a", 62),
   "공제 차이", "1억 5,360만 원", "과세되는 금액이 <span class='hl'>이만큼</span> 줄어요",
   "<b style='color:#e0463c'>계산 기준</b><br>취득 8억 · 양도차익 12억 중<br>12억 초과분 과세 4억 8천만 원", "smile-calc", bg="bg-cream dk", kc="#a2652a"),
 ending("집 팔기 전 거주기간도 체크하세요", "팔기 <span class='hl'>전에</span><br>계산해 보세요!"),
]
