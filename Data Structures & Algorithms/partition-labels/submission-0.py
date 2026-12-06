class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        #when a part contains a letter it must contain the letters last occurance 

        #we need to store the last index of every char , we override it everytime we see it 
        last_position = {}

        #we need the index and char of all letters in the substring 
        for index , char in enumerate(s) :
            last_position[char] = index

        #we need to store the index where each part starts and where it should end. It should end at the last occurance of that char

        result = []
        part_start = 0
        part_end = 0

        for index , char in enumerate(s) :

            #the last position of that part should be the index of last occurance of the char
            part_end = max(part_end , last_position[char])

            if index == part_end :
                part_length = part_end - part_start + 1 
                result.append(part_length)
                part_start = index + 1 
            
        
        return result 
