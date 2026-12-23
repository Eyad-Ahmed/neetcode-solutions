class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequencies = defaultdict(int)
        
        for num in nums:
            frequencies[num] += 1
        
        frequencies = sorted(frequencies.items(), key= lambda tup: tup[1], reverse=True)

        relevant_nums = frequencies[:k]
        result = []
        
        for n, _ in relevant_nums:
            result.append(n)
        
        return result