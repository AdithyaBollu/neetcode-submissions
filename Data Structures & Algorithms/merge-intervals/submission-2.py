class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        mp = defaultdict(int)

        for start, end in intervals:
            mp[start] += 1
            mp[end]-=1
            
        interval = []
        current_intervals = 0
        res = []

        print(mp)
        for key in sorted(mp):
            if not interval:
                interval.append(key)
            current_intervals += mp[key]

            if current_intervals == 0:
                interval.append(key)
                res.append(interval)
                interval = []

        return res