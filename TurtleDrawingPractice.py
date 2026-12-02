# @author: YuZhangWang
# @date: 2022-02-13 17:33:33
# @link: https://yuzhang.wang/

from turtle import (
    begin_fill,
    done,
    end_fill,
    fillcolor,
    forward,
    pos,
    right,
)

fillcolor("red")
begin_fill()
while True:
    forward(200)
    right(144)
    if abs(pos()) < 1:
        break
end_fill()
done()
