class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        """current_len=0
        max_len=current_len
        s1=""
        for i in range(len(s)):
            if s[i] not in s1:
                s1+=s[i]
                current_len=len(s1)
                max_len=max(current_len,max_len)
            else:
                while s[i] in s1:
                    s1=s1[1:]
                s1+=s[i]  
                current_len=len(s1)
                max_len=max(current_len,max_len)
        return max_len        """




















        left=0
        seen=set()
        max_len=0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1

            seen.add(s[right])
            max_len=max(max_len,right-left+1)  
        return max_len    
        
        