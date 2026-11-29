class TrieNode:
    def __init__(self):
        self.children = {}
        self.endOfWord = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.endOfWord = True

    def search(self, word: str) -> bool:
        cur = self.root
        return self.recsearch(word, cur)
    
    def recsearch(self, word, cur):
        for c in range(len(word)):
            if word[c:c+1] == ".":
                #we look through all children, have to see if theres a valid sequence
                for child in cur.children.values():
                    if(self.recsearch(word[c+1:], child)):
                        return True
                return False
            elif word[c:c+1] not in cur.children:
                return False
            else:
                cur = cur.children[word[c:c+1]]
        return cur.endOfWord
