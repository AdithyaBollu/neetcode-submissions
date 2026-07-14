class Twitter:

    def __init__(self):
        self.tweetMap = {}
        self.followmap = {}
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.tweetMap:
            self.tweetMap[userId] = [[self.time, tweetId]]
        else:
            self.tweetMap[userId].append([self.time, tweetId])
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        if userId in self.followmap:
            self.followmap[userId].add(userId)
        else:
            self.followmap[userId] = {userId}
        for user in self.followmap[userId]:
            if user in self.tweetMap:
                index = len(self.tweetMap[user])-1
                time, tweetId = self.tweetMap[user][index]
                heapq.heappush(heap, [time, tweetId, user, index-1])
        
        feed = []
        while heap and len(feed) < 10:
            time, tid, user, index = heapq.heappop(heap)
            feed.append(tid)
            if index >= 0:
                time, tid = self.tweetMap[user][index]
                heapq.heappush(heap, [time, tid, user, index-1])

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in  self.followmap:
            self.followmap[followerId] = {followeeId}
        else:
            self.followmap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followmap[followerId]:
            self.followmap[followerId].remove(followeeId)
        
