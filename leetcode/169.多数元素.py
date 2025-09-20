#
# @lc app=leetcode.cn id=169 lang=python
#
# [169] 多数元素
#第一种解法，首先是大于一半以上的元素，那么排序之后，必然中间的元素就是那个有超过len/2个数的元素
#第二种解法，摩尔投票法：维护一个候选者candidate和票数votes，推举一个当前最多的元素作为候选，
#默认值为第一个元素和0，遍历如果后一个元素和前一个元素相同vote+1,不同则vote-1,vote等于0时更换候选人
#

# @lc code=start
# class Solution(object):
#     def majorityElement(self, nums):
#         """
#         :type nums: List[int]
#         :rtype: int
#         """
#         k=int(len(nums)/2)
#         nums_1=sorted(nums)
#         return nums_1[k]
    

class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        candidate = nums[0]
        vote = 0
        for i in range(len(nums)):
            if vote == 0:
                candidate = nums[i]
            if nums[i] == candidate:
                vote += 1
            else:
                vote -= 1
        return candidate

        
# @lc code=end

