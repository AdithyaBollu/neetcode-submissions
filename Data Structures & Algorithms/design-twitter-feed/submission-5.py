class Twitter:

    def __init__(self):
        self.tweets = []
        self.followmap = {}
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.append([tweetId, userId, self.time])
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        for tid, uid, time in self.tweets:
            if uid == userId or uid in self.followmap.get(userId, []):
                heapq.heappush(feed, (time, tid))
        res = []

        for _ in range(min(10, len(feed))):
            res.append(heapq.heappop(feed)[1])
        

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId not in  self.followmap:
            self.followmap[followerId] = {followeeId}
        else:
            self.followmap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followmap[followerId]:
            self.followmap[followerId].remove(followeeId)
        
