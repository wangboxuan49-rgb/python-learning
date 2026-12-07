#  功能:有效的字母异位词
#  作者:wbx
#  日期:2026-12-7

# 思路：先用源字符串创建哈希表，对其中出现的每一个字符进行计数
# 然后再遍历目标字符串，进行哈希查找，在哈希表中找到相同的键就计数减一，没有相同的键直接返回 False
# 最后遍历一遍哈希表，判断值是否全部归零，才能返回 True
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hash = {}
        for s_ch in s:
            if s_ch in s_hash:
                s_hash[s_ch] += 1
            else:
                s_hash[s_ch] = 1

        for t_ch in t:
            if t_ch in s_hash:
                s_hash[t_ch] -= 1
            else:
                return False
        
        for val in s_hash.values():
            if val != 0:
                return False
            
        return True