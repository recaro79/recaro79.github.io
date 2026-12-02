import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s14_노란우산공제"; KEY = 7
BASIS = "조세특례제한법 제86조의3, 소득세법 제55조 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("사장님, 12월 31일 전에!", ["노란우산공제로", "종소세 줄이기"], "종합소득세 절세 series 1편", "wink-piggy", bg="bg-navy", glow="#ffe066"),
 tiles("사업소득금액에 따라", "소득공제 한도", [
   ("4천만 원 이하", "600만", "원", "#3d8bff", "#e2eeff"),
   ("4천만~6천만 원", "500만", "원", "#18b48a", "#dcf7ee"),
   ("6천만~1억 원", "400만", "원", "#ff9f2e", "#fff0dc"),
   ("1억 원 초과", "200만", "원", "#9a6bff", "#ece4ff")],
   "· 법인 대표는 총급여 8천만 원 이하일 때 가능해요<br>· 부동산임대 소득 부분은 공제되지 않아요"),
 ox("올해 공제받으려면<br>12월 31일까지<br>내야 한다?", "O", "그 해에 <span class='hl'>낸 금액</span>만큼<br>그 해 소득에서 빼 줘요", "smile-thumb", bg="bg-yellow dk"),
 compare("사업소득금액 4천만 원 이하 (가상 사례)", "올해 600만 원 내면", ("과세표준 (전)", "3,000만", "#ff5c72", 84), "→", ("과세표준 (후)", "2,400만", "#3d8bff", 84),
   "줄어드는 소득세", "90만 원", "지방소득세는 <span class='hl'>별도</span>",
   "<b style='color:#e0463c'>꼭 확인!</b><br>폐업 등 사유 없이 해지하면<br>기타소득으로 과세돼요", "wow-calc", bg="bg-mint dk", kc="#0f5a4c"),
 ending("연말 절세, 놓치지 마세요", "올해 가기 <span class='hl'>전에</span><br>챙기세요!"),
]
