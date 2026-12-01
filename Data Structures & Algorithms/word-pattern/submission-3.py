class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        '''
        dict word: pattern
        '''

        ptrnToWord = defaultdict(str)
        wordToPtrn = defaultdict(str)
        words = s.split(" ")
        
        if len(pattern) != len(words):
            return False

        for word, p in zip(words, pattern):
            if p in ptrnToWord:
                if ptrnToWord[p] != word:
                    return False
            if word in wordToPtrn:
                if wordToPtrn[word] != p:
                    return False
            
            ptrnToWord[p] = word
            wordToPtrn[word] = p

        # for word, p in zip(words, pattern):
        #     if ptrnToWord[p] != word or wordToPtrn[word] != p:
        #         return False

        return True

        '''
        wordToPattern:
            dog: a
            cat: b
        '''
