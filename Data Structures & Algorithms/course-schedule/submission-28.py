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
        prev = set()

        def helper(cur):
            if cur in taken:
                return True
            if cur in prev:
                return False

            prev.add(cur)
            for nei in adjList[cur]:
                if not helper(nei):
                    return False

            prev.remove(cur)
            taken.add(cur)    
            return True

        # Iterate Through Each Course
        for i in adjList:
            if not helper(i):
                return False
        return True