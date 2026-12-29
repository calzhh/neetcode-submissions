class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        str_n = str(n)
        ans = 0 
        for i in range(len(str_n)):
            ans += (int(str_n[i]) * int(str_n[i]))

        while ans not in seen:
            if ans == 1:
                return True
            
            seen.add(ans)
            str_ans = str(ans)
            ans = 0 

            for i in range(len(str_ans)):
                ans += (int(str_ans[i]) * int(str_ans[i]))

        return False