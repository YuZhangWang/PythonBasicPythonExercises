# @author: YuZhangWang
# @date: 2022-02-13 17:33:33
# @link: https://yuzhang.wang/

# 华氏度和摄氏度转换器
def Transformation():
    while True:
        Temporary = eval(input("请输入需要转换的温度:"))
        Temporary1 = input("该温度是华氏度(F)还是摄氏度(C)？")
        if Temporary1 in {"F", "f"}:
            C = (Temporary - 32) / 1.8
            print("转换后的温度为:%dC" % C)
            break
        elif Temporary1 in {"C", "c"}:
            F = Temporary * 1.8 + 32
            print("转换后的温度为:%dF" % F)
            break
        else:
            print("ERROR INPUT!")


Transformation()
