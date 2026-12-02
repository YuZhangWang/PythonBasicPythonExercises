# @author: YuZhangWang
# @date: 2022-02-13 17:33:33
# @link: https://yuzhang.wang/

InputValue = input("请输入正整数N：").strip()
try:
    IntegerCount = int(InputValue)
except ValueError:
    raise SystemExit("输入无效：必须输入整数。") from None

if IntegerCount < 1:
    raise SystemExit("输入无效：N 必须大于等于 1。")

# 1 + 2 + ... + N 使用等差数列公式，时间复杂度为 O(1)。
TotalSum = IntegerCount * (IntegerCount + 1) // 2
print("1到N求和结果：", TotalSum)
