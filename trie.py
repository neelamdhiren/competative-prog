class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        current = self.root
        for ch in word:
            if ch not in current.children:
                current.children[ch] = TrieNode()
            current = current.children[ch]
        current.is_end = True

    def search(self, word):
        current = self.root
        for ch in word:
            if ch not in current.children:
                return False
            current = current.children[ch]
        return current.is_end

    def starts_with(self, prefix):
        current = self.root
        for ch in prefix:
            if ch not in current.children:
                return False
            current = current.children[ch]
        return True

cities = ["Delhi", "Dehradun", "Dharwad", "Mumbai", "Mysore"]

trie = Trie()
for city in cities:
    trie.insert(city)

print('City "Delhi" found →', trie.search("Delhi"))
print('City "Dublin" found →', trie.search("Dublin"))
print('Prefix "Dh" exists →', trie.starts_with("Dh"))
print('Prefix "My" exists →', trie.starts_with("My"))
