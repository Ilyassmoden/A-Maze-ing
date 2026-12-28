class UndergroundSystem:

    def __init__(self):
        self.check_in = {}
        self.check_out = {}
        self.trips = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_in[id] = (stationName,t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        self.check_out[id] = (stationName,t)
        start_station, start_time = self.check_in[id]
        tarvel_tiem = t - start_time
        rout = (start_station, stationName)
        
        if rout in self.trips:
            self.trips[rout][0] += tarvel_tiem
            self.trips[rout][1] += 1
        else:
            self.trips[rout] = [tarvel_tiem,1]
    def getAverageTime(self, startStation: str, endStation: str) -> float:
        route = (startStation, endStation)

        total = self.trips[route][0]
        count = self.trips[route][1]

        return total / count