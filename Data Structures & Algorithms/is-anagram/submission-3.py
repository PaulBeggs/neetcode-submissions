class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts = {}
        t_counts = {}
        if len(s) != len(t):
            return False
        for s_char, t_char in zip(s, t):
            if s_char in s_counts:
                s_counts[s_char] += 1
            elif s_char not in s_counts:
                s_counts[s_char] = 1

            if t_char in t_counts:
                t_counts[t_char] += 1
            elif t_char not in t_counts:
                t_counts[t_char] = 1
        
        for val, count in s_counts.items():
            if val not in t_counts:
                return False
            if count != t_counts[val]:
                return False

        return True 
                
            
        