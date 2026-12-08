class UndergroundSystem:
    def __init__(self):
        self.checkIns = {} # id -> (station, t)
        self.trips = {} # (start, end) -> [total, count]

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.checkIns[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start, startT = self.checkIns[id]
        duration = t - startT
        end = stationName
        
        if (start, end) not in self.trips:
            self.trips[(start, end)] = [0, 0]
        
        self.trips[(start, end)][0] += duration
        self.trips[(start, end)][1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, count = self.trips[(startStation, endStation)]
        return total / count