class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:

        visit = set()
        steps = 0
        q = deque([('0000', 0)])
        if '0000' in deadends:
            return -1
        while q:
            curr, steps = q.popleft()
            new_steps = steps + 1 
            
            for i in range(4):
                new_curr_1 = curr[:i] + str((int(curr[i]) + 1) % 10) + curr[i+1:]
                new_curr_2 = curr[:i] + str((int(curr[i]) - 1 + 10) % 10) + curr[i+1:]

                if new_curr_1 == target or new_curr_2 == target:
                    return new_steps 

                if new_curr_1 not in deadends and new_curr_1 not in visit:
                    q.append((new_curr_1, new_steps))
                    visit.add(new_curr_1)
                if new_curr_2 not in deadends and new_curr_2 not in visit:
                    q.append((new_curr_2, new_steps))
                    visit.add(new_curr_2)
        return -1 