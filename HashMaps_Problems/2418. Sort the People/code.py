class Solution(object):
    def sortPeople(self, names, heights):
        """
        :type names: List[str]
        :type heights: List[int]
        :rtype: List[str]
        """

        people = list(zip(heights, names))
        
        people.sort(reverse=True)
        
        sorted_names = [person[1] for person in people]
        
        return sorted_names