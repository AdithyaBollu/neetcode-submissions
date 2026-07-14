class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = {}

        min_distances= []

        for point in points:
            distance = ((point[0]**2) + (point[1] ** 2))

            print(point, distance)
            if distance not in distances:
                distances[distance] = [point]
            else:
                distances[distance].append(point)
            min_distances.append(distance)
        
        heapq.heapify(min_distances)

        results = []
        for _ in range(k):
            minimum = heapq.heappop(min_distances)
            results.append(distances[minimum].pop())
        print(results)
        return results