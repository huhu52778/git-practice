# hello.py —— 我的第一个 Git 练习脚本


def add(a, b):
    """返回两个数的和"""
    return a + b


def multiply(a, b):
    """返回两个数的乘积"""
    return a * b


def subtract(a,b):
    """返回两个数的差"""
    return a - b


def divide(a,b):
    """返回两个数的商"""
    return a / b


if __name__ == "__main__":
    name = "同学"
    print(f"你好，{name}！这是我的第一个 Git 仓库。")


    x, y = 3, 5
    print(f"{x} + {y} = {add(x, y)}")
    print(f"{x} * {y} = {multiply(x, y)}")
    print(f"{x} - {y} = {subtract(x, y)}")
    print(f"{x} / {y} = {divide(x, y)}")