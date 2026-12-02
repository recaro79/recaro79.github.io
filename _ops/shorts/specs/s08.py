import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from parts import *
NAME = "s08_종부세납부분납"; KEY = 4
BASIS = "종합부동산세법 제8조·제9조·제16조·제20조, 같은 법 시행령 제16조 · 2026.12.02 현행 법령 기준"
SCENES = [
 cover("12월 15일까지 내셔야 해요", ["종부세 고지서,", "한 번에 다 낼까?"], "종부세 절세 series 1편", "worry-piggy-sweat", bg="bg-navy", glow="#ffd08a"),
 big("2026년 종부세 납부 기한", "12.15", "(화)까지!", [
   ("기간", "#ff5c8a", "12월 1일부터<br><span style='color:#e83e6f'>12월 15일</span>까지 납부"),
   ("공제", "#ff9a3c", "공시가격 합계에서<br>1세대1주택 <span style='color:#e8761e'>12억</span>, 그 밖 9억")],
   "고지서 대신 직접 신고·납부도<br>같은 기간에 할 수 있어요", "worry-calc", bg="bg-pink"),
 tiles("세액이 250만 원을 넘으면", "나눠 낼 수 있어요", [
   ("세액 400만 원이면", "150만", "분납", "#3d8bff", "#e2eeff"),
   ("세액 1,000만 원이면", "500만", "분납", "#ff5c72", "#ffe3e7"),
   ("나눠 낸 금액은", "6개월", "안에", "#18b48a", "#dcf7ee")],
   "· 250만~500만 원: 250만 원 넘는 금액 / 500만 원 초과: 절반 이하<br>· 분납 신청은 <span class='hl'>12월 15일까지</span> 해야 해요 (가상 사례)"),
 ox("만 60세 이상이거나<br>5년 이상 가진<br>1세대1주택자는 덜 낸다?", "O", "고령자·장기보유 세액공제를<br>합쳐 <span class='hl'>최대 80%</span>까지 빼 줘요", "wink-thumb"),
 ending("고지서 금액, 맞는지 확인하세요", "궁금하면 <span class='hl'>바로</span><br>물어보세요!"),
]
