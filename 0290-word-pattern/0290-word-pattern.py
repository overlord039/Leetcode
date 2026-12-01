class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        n=len(pattern)
        arr=s.split()
        n1=len(arr)
        if n!=n1:
            return False
        dic={}
        word={}
        for i in range(n):
            char = pattern[i]
            st = arr[i]
            if char in dic:
                if dic[char]!=st:
                    return False
            else:
                if st in word:
                    return False
                dic[char]=st
                word[st]=char
        return True


                

        