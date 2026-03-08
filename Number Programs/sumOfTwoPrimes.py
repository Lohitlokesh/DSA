class Solution:
    
    def isPrime(self, n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True

    def sumOfTwoPrimes(self, n):
        for i in range(2, n):
            if self.isPrime(i) and self.isPrime(n - i):
                return True, i, n - i
        return False


obj = Solution()
print(obj.sumOfTwoPrimes(39))