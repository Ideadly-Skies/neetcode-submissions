class Solution:
    def climbStairs(self, n: int, memo={}) -> int:
        if memo is None:
            memo = {} 
        
        if n <= 2:
            return n
        
        if n in memo:
            return memo[n]
        
        memo[n] = self.climbStairs(n-1, memo) + self.climbStairs(n-2, memo)
        return memo[n] 
        
if __name__ == "__main__":
    s1 = Solution()
    print(s1.climbStairs(2)) 
    print(s1.climbStairs(3)) 
    print(s1.climbStairs(38)) 