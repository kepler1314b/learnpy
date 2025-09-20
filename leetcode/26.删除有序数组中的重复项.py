#
# @lc app=leetcode.cn id=26 lang=python
#
# [26] 删除有序数组中的重复项
#


# @lc code=start
class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        count = []
        for index, value in enumerate(nums):
            count.append(nums[:index].count(value))
        pop_cout = 0
        for count_index, count_value in enumerate(count):
            if count_value != 0:
                nums.pop(count_index - pop_cout)
                pop_cout = pop_cout + 1
        return len(nums)


# @lc code=end
