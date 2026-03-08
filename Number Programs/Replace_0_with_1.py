class Solution:
    def replaceZero(self,n):
        if n ==0:
            return 1
        result = 0
        place = 1

        while n>0:
            digit = n%10

            if digit == 0:
                digit = 1

            result= result + digit * place
            place = place*10
            n = n //10

        return result
    
obj = Solution()
print(obj.replaceZero(0))