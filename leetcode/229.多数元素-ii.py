#
# @lc app=leetcode.cn id=229 lang=python
#
# [229] 多数元素 II
#

# @lc code=start
class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        # 摩尔投票法升级版：出现次数 > n/3 的元素最多 2 个，维护两个候选
        if not nums:
            return []
        cand1 = cand2 = None
        vote1 = vote2 = 0
        for num in nums:
            if cand1 == num:
                vote1 += 1
            elif cand2 == num:
                vote2 += 1
            elif vote1 == 0:
                cand1, vote1 = num, 1
            elif vote2 == 0:
                cand2, vote2 = num, 1
            else:
                vote1 -= 1
                vote2 -= 1
        # 投票只能选出候选，还要二次计数确认真的 > n/3
        res = []
        for c in {cand1, cand2}:
            if nums.count(c) > len(nums) // 3:
                res.append(c)
        return res

# @lc code=end

