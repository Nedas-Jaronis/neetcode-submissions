class UndergroundSystem:
    def __init__(self):
        self.checkIns = {}
        self.trips = {}
        
    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.checkIns[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        startStation, startTime = self.checkIns.pop(id)
        route = (startStation, stationName)
        if route not in self.trips:
            self.trips[route] = [0, 0]
        self.trips[route][0] += t - startTime
        self.trips[route][1] += 1


    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.trips[(startStation, endStation)]
        return total / count
