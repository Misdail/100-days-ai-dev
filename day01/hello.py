# -*- coding: utf-8 -*-
"""
晋文的第一课：你的第一个 Python 脚本
运行方式：在终端输入  python day01/hello.py
"""

def main():
    # 1. 输入：向用户要一个名字
    name = input("你叫什么名字？ ")

    # 2. 处理：拼出问候语
    message = f"你好，{name}！欢迎来到 AI 原生产品开发的世界。"

    # 3. 输出：打印结果
    print(message)
    print("加油，100天后见！")
    print("第二课：Git 已上线！")
    print("第二课：修改文件1")
    print("第三课：代码上云了")
    print("第四课：分支已合并！")

if __name__ == "__main__":
    main()
