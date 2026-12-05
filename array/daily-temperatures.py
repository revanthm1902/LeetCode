class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n=len(temperatures)
        ans=[0]*n
        st=[]

        for i,temp in enumerate(temperatures):
            while st and temp>temperatures[st[-1]]:
                prev_i=st.pop()
                ans[prev_i]=i-prev_i
            st.append(i)
        return ans