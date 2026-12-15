#  功能:删除字符串中的所有相邻重复项
#  作者:wbx
#  日期:2026-12-15

# 思路：将当前字符与栈顶字符比较，重复就弹出栈顶字符，且当前字符不入栈，不重复就入栈
# 栈中始终保存着已经遍历过的部分消除相邻重复项后的结果，因此每次只需要比较当前字符和栈顶元素
class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            # 短路求值，先判断是否为空栈，再查看栈顶元素
            if stack and ch == stack[-1]:
                stack.pop()
            else:
                stack.append(ch)
        return ''.join(stack)