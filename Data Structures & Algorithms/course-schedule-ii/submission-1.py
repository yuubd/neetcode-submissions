class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        '''
        4:17
        directed graph
        adj graph
        course: indeg counts
        start with node with 0 counts

        n of courses 3: 0 1 2
        [1,0]

        indeg
        0: 0
        1: 1
        2: 0

        outdeg
        0: [1]
        1: []
        2: []

        indeg
        0: 1
        1: 2
        2: 0

        outdeg
        0: [1]
        1: [0, 2]
        2: [1]
        '''

        # indeg: map of course: counts of prerequisites
        indeg = {course: 0 for course in range(numCourses)}
        # out deg: map of course: courses that the course is prerequisite of 
        outdeg = {course: [] for course in range(numCourses)}

        for course, prereq in prerequisites:
            indeg[course] += 1
            outdeg[prereq].append(course)
        
        order = []
        q = deque([course for course, count in indeg.items() if count == 0])

        while q:
            cur = q.popleft()
            courses = outdeg[cur]
            for course in courses:
                indeg[course] -= 1
                if indeg[course] == 0:
                    q.append(course)
            order.append(cur)

        return order if len(order) == numCourses else []


        




























        
        res = []

        current_path = set()
        checked = set() # before adding to checked, do sth to preverse the order
        c_to_prereqs = defaultdict(list)
        for n in range(numCourses):
            c_to_prereqs[n] = []
        for c, prereq in prerequisites:
            c_to_prereqs[c].append(prereq)
 
        def can_complete(c):
            if c in current_path:
                return False
            if c in checked:
                return True
            current_path.add(c)
            for prer in c_to_prereqs[c]:
                if not can_complete(prer):
                    return False
            current_path.remove(c)
            res.append(c)
            checked.add(c)
            return True
        

        for c in range(numCourses):
            if not can_complete(c):
                return []
        return res

