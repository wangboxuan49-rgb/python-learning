#  功能:移动零
#  作者:wbx
#  日期:2026-11-28

# 思路：使用双指针，一个读指针，一个写指针
# 第一次循环列表时，读指针负责遍历，判断当前下标元素是否为零，为零则不动写指针，写指针用于记录下一个非零元素该写入的下标
# 读指针下标元素不为零时，交换当前元素和写指针所指元素，并且写指针下标加一
# 第一次遍历结束后，写指针后续元素应该全部设零，为此进行第二次循环
# 时间复杂度 O(n) ，空间复杂度 O(1)
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # 第一次循环，用于把非零数都移动到列表前面，后面值无用
        count = 0
        for index,num in enumerate(nums):
            if num == 0:
                pass
            else:
                nums[count] = nums[index]
                count += 1

        # 第二次循环，把后面都设为零
        for val in range(count,len(nums)):
            nums[val] = 0

"""
# 思路：遇到零，快指针继续遍历。遇到非零元素且两个指针位置不同，移动元素并将原位置清零。遇到非零元素，无论是否发生移动，慢指针都向右移动。
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        write = 0

        for index,num in enumerate(nums):
            if num != 0:
                if write != index:
                    nums[write] = num
                    nums[index] = 0
                write += 1
"""