class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build AdjList
        adjList = {}
        for x,y in prerequisites:
            if x not in adjList:
                adjList[x] = []
            if y not in adjList:
                adjList[y] = []
            adjList[x].append(y)

        taken = set()
        def helper(cur_course, prev):
            if cur_course in taken:
                return True
            if cur_course not in adjList:
                taken.add(cur_course)
                return True
            prev.add(cur_course)
            for nei in adjList[cur_course]:
                if nei in prev or not helper(nei, prev):
                    return False
            prev.remove(cur_course)    
            return True

        # Iterate Through Each Course
        for i in adjList:
            if not helper(i, set()):
                return False
            taken.add(i)
        return True