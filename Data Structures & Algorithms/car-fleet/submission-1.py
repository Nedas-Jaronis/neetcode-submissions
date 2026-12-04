class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stk = []
        
        fleet = sorted(zip(position, speed), reverse = True)
        for pos, spd in fleet:
            time = (target - pos) / spd
            if not stk or time > stk[-1]:
                stk.append(time)
        
        return len(stk)