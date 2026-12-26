class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        res = [0] * len(temperatures) 
        for i in range(0,len(temperatures)):
            while stack and (stack[-1][0] < temperatures[i]):
                res[stack[-1][1]] = (i - stack[-1][1]) 
                stack.pop()

            stack.append([temperatures[i],i])

        return res