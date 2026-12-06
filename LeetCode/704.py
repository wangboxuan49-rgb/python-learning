#  功能:二分查找
#  作者:wbx
#  日期:2026-12-6

# 思路：在闭区间上使用二分查找，开始时设左右两个指针分别在数组开头和末尾，每一轮取左右指针中点
# 每一轮当中点元素小于目标元素时，说明目标在右侧区间，更新移动左指针；反之说明目标在左侧区间，更新移动右指针
# 中点已经查找过，每次更新不用包括中点元素，否则可能陷入死循环
# `left == right` 表示当前查找区间只剩一个元素，这个元素仍可能是目标，所以要再比较一次
# 时间复杂度 O(nlogn) ，空间复杂度 O(1)
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = int((left + right) / 2)   #数组下标需要为整数

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
        
        return -1