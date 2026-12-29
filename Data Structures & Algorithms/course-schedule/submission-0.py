class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq_map = {i: [] for i in range(numCourses)}
        for course, prereq in prerequisites:
            prereq_map[course].append(prereq)

        # 0 = unvisited, 1 = visiting (in current DFS path), 2 = visited (safe)
        state = [0] * numCourses

        def dfs(course: int) -> bool:
            if state[course] == 1:
                return False  # Cycle detected
            if state[course] == 2:
                return True   # Already verified as doable

            state[course] = 1
            for prereq in prereq_map[course]:
                if not dfs(prereq):
                    return False

            state[course] = 2
            return True

        for course in range(numCourses):
            if not dfs(course):
                return False

        return True