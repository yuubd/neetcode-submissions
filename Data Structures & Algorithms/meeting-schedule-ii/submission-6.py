"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        '''
        start time
        [0 100]
        20 50
        40 60
        50 60

        [50, 100] <= len of heap 

        while heap[0] <= incomingStartTime:
            heap.pop()
        '''

        intervals.sort(key = lambda i: i.start)
        res = 0
        inProgress = [] # heap of endtimes
        for intv in intervals:
            start, end = intv.start, intv.end
            while inProgress and inProgress[0] <= start:
                heapq.heappop(inProgress)
            heapq.heappush(inProgress, end) # 60 60 100 
            res = max(res, len(inProgress)) # 2
        
        return res

    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    def minMeetingRooms2(self, intervals: List[Interval]) -> int:
        if len(intervals) == 0: return 0
        
        intervals.sort(key=lambda inv: inv.start)

        endTimeHeap = [] # this is also meetings in progress
        maxConcurrentMeetings = 0
        for currIntv in intervals:
            currStart, currEnd = currIntv.start, currIntv.end
            if len(endTimeHeap) > 0 and endTimeHeap[0] <= currStart: # << this has to be <= meaning when they touch, it s not overlapping so must pop
                heapq.heappop(endTimeHeap)
            heapq.heappush(endTimeHeap, currEnd) # adding one meeting and will end at currEnd
            # print(endTimeHeap)
            maxConcurrentMeetings = max(maxConcurrentMeetings, len(endTimeHeap))
        return maxConcurrentMeetings










