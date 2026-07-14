class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        counts = {}

        for start, end in intervals:
            if start in counts:
                counts[start] += 1
            else:
                counts[start] = 1
            
            if end in counts:
                counts[end] -= 1
            else:
                counts[end] = -1
        
        res = []
        interval = []
        have=0

        print(counts)
        for i in sorted(counts):
            print(i)
            if not interval:
                interval.append(i)
            
            have += counts[i]
            if have == 0:
                interval.append(i)
                res.append(interval)
                interval = []

        return res