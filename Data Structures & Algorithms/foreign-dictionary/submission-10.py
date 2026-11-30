class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        adj = {char: set() for word in words for char in word} # letter: set of letters which can come agter the letter prereq: courses
        ind = {char: 0 for word in words for char in word} # letter to count that is required to come

        # populate
        for w1, w2 in zip(words, words[1:]):
            for char1, char2 in zip(w1, w2):
                if char1 == char2:
                    continue
                if char2 not in adj[char1]:
                    adj[char1].add(char2)
                    ind[char2] += 1
                break
            else:
                if len(w1) > len(w2):
                    return ""
        print(adj)
        print(ind)

        output = []
        q = deque([char for char, count in ind.items() if count == 0])

        while q:
            curl = q.popleft()
            output.append(curl)

            chars = adj[curl]
            for char in chars:
                ind[char] -= 1
                if ind[char] == 0:
                    q.append(char)

        return "".join(output) if len(output) == len(adj) else ""





        '''
        node is letter, edge is directed eeg z -> o
        output = the letters in directed order => topology sort

        we need adj and indeg maps
        for prev and curr words in words:
            for each i th letters in two words:
                if letters are diff and currL not in adj[prevL]:
                    adj[prevL].add(currL)
                    indeg[currL] += 1
                    break
                else:
                    if len prev > curr and i == len curr -1:
                        return ""
        
        output = []
        with a deque where init entry is letter with 0 indeg # if cycle, those nodes will not be added to queue
        while q:
            curr l popped 
            output append the curr l
            for adj in currl:
                indeg[adj] -= 1
                append to q if indeg[adj] == 0
            
        return output.join('') if len(output) == len(indeg) len is > 0 else "" # if 
        '''
        

        indegMap = {l:0 for w in words for l in w} # all letters. letter: indeg #
        adjMap = {l: set() for l in indegMap.keys()} # letter: adj letters
        
        for prev, curr in zip(words, words[1:]):
            print(prev, curr)
            for prevL, currL in zip(prev, curr):
                if prevL != currL:
                    if currL not in adjMap[prevL]:
                        adjMap[prevL].add(currL)
                        indegMap[currL] += 1
                    break
            else: # meaning no diff letter found 
                if len(prev) > len(curr):
                    return ""
            prev = curr
        
        q = deque([l for l, indeg in indegMap.items() if indeg == 0]) # letter with 0 indeg

        output = []
        while q:
            letter = q.popleft()
            output.append(letter)
            for adjLetter in adjMap[letter]:
                indegMap[adjLetter] -= 1
                if indegMap[adjLetter] == 0:
                    q.append(adjLetter)

        return ''.join(output) if len(output) == len(adjMap) else ""











