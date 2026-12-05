class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st=[]
        for a in asteroids:
            while st and a<0 and st[-1]>0:
                if abs(a)>st[-1]:
                    st.pop()
                elif abs(a)<st[-1]:
                    a=0
                    break
                else:
                    st.pop()
                    a=0
                    break
            if a!=0:
                st.append(a)
        return st