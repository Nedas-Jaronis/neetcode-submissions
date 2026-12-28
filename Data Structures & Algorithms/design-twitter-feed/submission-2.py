from collections import defaultdict
class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.time = 0


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.time, tweetId])
        self.time -=1

    def getNewsFeed(self, userId: int) -> List[int]:
        fetchedList = list(self.tweets[userId])
        for num in self.follows[userId]:
            if num == userId:
                continue
            newList = self.tweets[num]
            fetchedList.extend(newList)
        
        fetched = sorted(fetchedList, key=lambda x: x[0])
        fetched = fetched[:10]
        res = []
        for time, tweet in fetched:
            res.append(tweet)
        return res

    def follow(self, followerId: int, followeeId: int) -> None:

        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)
