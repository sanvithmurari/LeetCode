class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        lst=[]
        if(s.isalpha()):
            return -1
        for i in s:
            if i.isdigit() and int(i) not in lst:
                lst+=[int(i)]
        lst.remove(max(lst))
        if(not lst):
            return -1
        return max(lst)