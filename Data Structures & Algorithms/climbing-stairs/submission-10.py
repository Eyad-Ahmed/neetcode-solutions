class Solution:
    memoization_map: dict[int, int] = dict()

    def climbStairs(self, n: int) -> int:
        return self.climb_paths(n)
    
    def climb_paths(self, n: int):
        if n in Solution.memoization_map.keys():
            return Solution.memoization_map[n]

        if n >= 2:
            num_paths = self.climb_paths(n - 2) + self.climb_paths(n - 1)
        elif n >= 1:
            num_paths = self.climb_paths(n - 1)
        else: # ie n == 0
            num_paths = 1
        
        Solution.memoization_map[n] = num_paths
        return num_paths