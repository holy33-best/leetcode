"""LeetCode 1. Two Sum (template for every problem file).

Link: https://leetcode.com/problems/two-sum/
Pattern: hash map
Time: O(n)  Space: O(n)
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 思路：边遍历边记录 value -> index，查找 target - num 是否出现过
        raise NotImplementedError


if __name__ == "__main__":
    # 本地自测用例
    assert sorted(Solution().twoSum([2, 7, 11, 15], 9)) == [0, 1]
    assert sorted(Solution().twoSum([3, 2, 4], 6)) == [1, 2]
    print("All tests passed")
