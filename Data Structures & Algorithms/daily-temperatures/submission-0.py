class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        # [30,38,30,36,35,40,28]

        res = [0] * len(temperatures)
        stack = [0]

        prev = temperatures[0]
        for i in range(1, len(temperatures)):
            while len(stack) > 0 and temperatures[i] > prev:
                val = stack.pop()
                res[val] = i - val
                if stack:
                    prev = temperatures[stack[-1]]
            
            
            stack.append(i)
            prev = temperatures[stack[-1]]
        
        print(res)
        return res

            

