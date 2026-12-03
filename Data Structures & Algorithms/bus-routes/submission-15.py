class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        '''

        '''
        if source == target:
            return 0

        busToStations = {b: set(stations) for b, stations in enumerate(routes)}

        stationToBuses = defaultdict(list)
        for bus, route in enumerate(routes):
            for station in route:
                stationToBuses[station].append(bus)
        print(stationToBuses)
        
        busCount = 0
        visitedStops = set() # set of visited bus
        visitedBuses = set()
        curStops = deque([source])
        while curStops:
            nextStops = set()
            while curStops:
                curStop = curStops.popleft()
                if curStop == target:
                    return busCount
                if curStop in visitedStops:
                    continue
                visitedStops.add(curStop)

                nextBuses = stationToBuses[curStop]
                for b in nextBuses:
                    if b in visitedBuses:
                        continue
                    visitedBuses.add(b)
                    for nextStop in routes[b]:
                        nextStops.add(nextStop)
            curStops = deque(nextStops) # deque(set()) works
            busCount += 1
        return -1


        '''
        find source bus

        visited the buz at 0th
        add the possible buses to some queue
        
        graph
        node: buses 
        edges: between buses
        count the number of buses

        BFS min
        adjMap: bus: bus
        visited
        a queue to store the next buses
        need to have another dict to store the bus: a set of stations

        starting from the source bus
        
        O(E+V)
        O(E+V)

        bus to satations
        {
        0: [0 1 2] # set
        1: [2 4]
        2: [4 6]
        }

        station to buses
        {
        0: 0
        1: 0
        2: 0 1
        4: 1 2
        6: 2
        }

        { # bus to bus
        0: {1}
        1: {0 2}
        2: {1}
        }
        '''
        if source == target:
            return 0

        busToStations = {b: set(stations) for b, stations in enumerate(routes)}

        stationToBuses = defaultdict(list)
        for bus, route in enumerate(routes):
            for station in route:
                stationToBuses[station].append(bus)
        print(stationToBuses)

        busToBuses = defaultdict(set)
        for bus, route in enumerate(routes):
            for station in route:
                buses = stationToBuses[station]
                for destBus in buses:
                    if bus != destBus:
                        busToBuses[bus].add(destBus)
        print(busToBuses)
        
        busCount = 0
        visited = set() # set of visited bus
        startingBuses = stationToBuses[source]
        curBuses = deque(startingBuses)
        while curBuses:
            busCount += 1
            nextBuses = set()
            while curBuses:
                curBus = curBuses.popleft()
                if curBus in visited:
                    continue
                visited.add(curBus)

                stations = busToStations[curBus] # set of stations
                if target in stations:
                    return busCount
                
                for b in busToBuses[curBus]: 
                    if b in visited:
                        continue
                    nextBuses.add(b)
            
            curBuses = deque(list(nextBuses)) # deque(set()) works

        return -1



