# 방법1
import magic_calc.basic_ops as myops
# result_add = magic_calc.basic_ops.add(10, 5)
result_add = myops.add(10, 5)
print(f"add(10,5) {result_add}")

import magic_calc.advanced_ops
result_sqrt = magic_calc.advanced_ops.sqrt(9)
print(f"sqrt(9) {result_sqrt}")

# 방법2
from magic_calc import basic_ops, advanced_ops
result_sub = basic_ops.subtract(100, 30)
result_magic = advanced_ops.magic_multiply(1)
print(f"subtract(100, 30) {result_sub}")
print(f"magic_multiply(1) {result_magic}")





# 방법3: 패키지 내 모듈에서 특정 함수 직접 임포트
from magic_calc.basic_ops import multiply, divide
from magic_calc.advanced_ops import power
print("\n--- 방법 3: multiply, divide, power 직접 사용 ---")
result_mul = multiply(7, 8)
result_divide = divide(4, 2)
result_power = power(3, 3)
print(f"7 * 8 = {result_mul}")
print(f"4 / 2 = {result_divide}")
print(f"power(3,3) {result_power}")