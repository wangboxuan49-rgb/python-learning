#  功能:有效的括号
#  作者:wbx
#  日期:2026-12-14

# 思路：遇到左括号就入栈，遇到右括号就检查栈顶
class Solution:
    def isValid(self, s: str) -> bool:
        # 栈的特点是后进先出（LIFO），就像叠放的盘子，最后放上去的盘子最先被取走
        # 初始化栈，创建空栈
        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}
        for ch in s:
            # 使用 in 判断字符
            if ch in '([{':
                # 入栈，将元素放入栈顶
                stack.append(ch)
            elif ch in ')]}':
                # 短路求值，如果栈为空，not stack 为 True，后面的 stack.pop() 不会执行，避免空栈报错
                # 如果栈非空，继续执行 stack.pop()，判断括号是否匹配
                # 判断空栈
                # 出栈，删除并返回栈顶元素
                if not stack or stack.pop() != pairs[ch]:
                    return False
        # not stack 本身就是一个布尔值
        return not stack