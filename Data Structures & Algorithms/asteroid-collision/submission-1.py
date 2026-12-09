class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stk = []
        for ast in asteroids:
            alive = True
            while alive and stk and ast < 0 and stk[-1] > 0:
                if stk[-1] < -ast:
                    stk.pop()
                elif stk[-1] == -ast:
                    stk.pop()
                    alive = False
                else:
                    alive = False
                
            if alive:
                stk.append(ast)
        
        return stk