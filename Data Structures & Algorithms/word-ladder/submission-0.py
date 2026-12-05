class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        #all the words are in a set of wordList 
        words = set(wordList)

        # the endword we are looking has to be in wordlist 
        if endWord not in words :
            return 0 
        

        #we create a queue , the queue will have all the words that are possible added into it , so when we do BFS its easy 

        #the queue has 2 parameters the word and length of sequence so far. Since we start with begining word the len = 1 
        queue = deque([(beginWord , 1)])
        
        #once a word is in the queue we mark that as visited 
        words.discard(beginWord)

        while queue : 

           #as we pop an element from the queue , the 2 values we get are the curr_val and the length of sequence so far
            curr_word , length = queue.popleft()

           #if the word we popped is the endword , return the length 
            if curr_word == endWord :
                return length
            

            #if not then we need to change any 1 letter , we just try all possibilities
            for index in range(len(curr_word)):
                for letter in "abcdefghijklmnopqrstuvwxyz" :

                    #keep all the other letters of the curr_word the same 
                    next_word = (curr_word[:index] + letter + curr_word[index+1:])

                
                    #now check if the new formed next word is in the allowed list of words
                    if next_word in words :
                        words.remove(next_word)
                        queue.append((next_word , length + 1))#two brackets are needed cause they are just 1 value in the queue and not 2 
        
        return 0 



        