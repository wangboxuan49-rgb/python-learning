#  功能:有序数组的平方
#  作者:wbx
#  日期:2026-11-30

# 思路：先遍历数组，把每一个元素全都平方，然后再进行排序，sort 排序时间复杂度最坏能到 nlogn
# 时间复杂度 O(nlogn) ，空间复杂度 O(1)
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        for index, num in enumerate(nums):
            nums[index] = num ** 2      #平方
        nums.sort()     #返回 None，不能直接用这个 return
        
        return nums

"""
# 思路：使用双指针，已知原数组为非递减顺序，故平方后最大值必然出现在数组两端，双指针指向数组两端，比较平方后的大小
# 大的那一方，存入新数组的最后一个元素，指针前进或后退一位，小的那一方不动，直至左指针超过右指针
# 时间复杂度 O(n) ，空间复杂度 O(n)
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        site = len(nums) - 1    #新数组存元素用的指针，从后往前存
        res = [-1] * len(nums)  #创建一个和 nums 一样长的数组，每个位置用 -1 填上
        left = 0
        right = len(nums) - 1

        while left <= right:
            if (nums[left] ** 2) > (nums[right] ** 2):
                res[site] = nums[left] ** 2
                left += 1
                site -= 1
            else:
                res[site] = nums[right] ** 2
                right -= 1
                site -= 1

        return res
"""