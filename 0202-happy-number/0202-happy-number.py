class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        visited=set()
        
        while n!=1:
            if n in visited:
                return False

            visited.add(n)

            y=0
            x=str(n)

            for i in x:
                y+=int(i)**2
            n=y
        return True    
            
            

            

        