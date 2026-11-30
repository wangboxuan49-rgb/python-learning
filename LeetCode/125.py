#  功能:验证回文串
#  作者:wbx
#  日期:2026-11-10

#思路：先对原始字符串进行处理，全部转化为小写字符，并且去掉非字母和非数字符号，存为正序字符串，再与反序字符串比较
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # 保留原字符串中的字母和数字
        # 或者使用 re.sub(匹配规则, 替换成什么, 要处理的字符串)
        # r 表示原始字符串，让字符串里的反斜杠 \ 通常按原样保留，不会转化为换行等
        # [ ... ]   匹配括号内指定的一类字符
        # a-z       小写英文字母
        # A-Z       大写英文字母
        # 0-9       数字
        # ^         放在方括号开头，表示“不属于”
        order = ''
        for char in s:              #字符串可以直接遍历，每次取出一个字符
            if char.isalnum():      #isalnum() 判断字符是否属于字母或数字，中文字符也会被保留；空格、标点、下划线等会被移除
                order += char

        # 统一转换为小写
        order = order.lower()

        # 得到整理后字符串的逆序
        reverse = order[::-1]       #使用切片得到逆序字符串，[开始位置:结束位置:步长]

        # 比较正序和逆序是否相同
        if order == reverse:        #可以简化为 return order == order[::-1]，判断成功返回 True
            return True
        else:
            return False

"""
# 思路：利用双指针来判断回文串，两个指针指向字符串首尾，如果遇到非字符情况，指针会跳过
# 当两个指针都指着字符时，先将其转换为小写，再进行比较，相同则进行下一轮比较，直至左指针超过右指针
# 时间复杂度 O(n) ，空间复杂度 O(1)
class Solution:
    def isPalindrome(self, s: str) -> bool:
        if s == '':
            return True

        left = 0
        right = len(s) - 1

        while left <= right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue

            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        
        return True
"""