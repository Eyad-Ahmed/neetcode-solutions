class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # print(f'nums: {nums}')
        print(f'sorted_nums: {nums}')
        for i in range(len(nums)):
            # print(f'i: {i}')
            for j in range(len(nums) - 1, i, -1):
                # print(f'j: {j}')
                if nums[i] + nums[j] == target: 
                    return [i, j]
        return []