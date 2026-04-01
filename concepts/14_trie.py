"""
╔══════════════════════════════════════════════════════════════════╗
║         CONCEPT: TRIE (PREFIX TREE)                             ║
╠══════════════════════════════════════════════════════════════════╣
║ WHEN TO USE:                                                    ║
║  - Autocomplete / prefix matching                               ║
║  - Word dictionary with pattern search (wildcard '.')           ║
║  - Longest common prefix                                        ║
║  - Word search in grid with dictionary                          ║
║  - XOR maximum (bit-trie)                                       ║
║                                                                  ║
║ KEY IDEA:                                                        ║
║  Tree where each node represents one character.                 ║
║  Path from root → leaf spells out a word.                       ║
║  Common prefixes share nodes.                                   ║
║  Insert/Search/StartsWith: O(L) where L = word length.         ║
╚══════════════════════════════════════════════════════════════════╝
"""

# ─────────────────────────────────────────────
# CORE TRIE IMPLEMENTATION
# ─────────────────────────────────────────────

class TrieNode:
    def __init__(self):
        self.children = {}              # char → TrieNode
        self.is_end = False             # marks end of a complete word
        self.word = None                # optionally store the full word here


class Trie:
    """Standard Trie supporting insert, search, startsWith. (LC #208)"""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        node.word = word                # store for retrieval

    def search(self, word):
        """Returns True if word is in trie."""
        node = self._find_node(word)
        return node is not None and node.is_end

    def starts_with(self, prefix):
        """Returns True if any word starts with prefix."""
        return self._find_node(prefix) is not None

    def _find_node(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def autocomplete(self, prefix):
        """All words starting with prefix."""
        node = self._find_node(prefix)
        if not node:
            return []

        results = []
        self._dfs(node, results)
        return results

    def _dfs(self, node, results):
        if node.is_end:
            results.append(node.word)
        for child in node.children.values():
            self._dfs(child, results)


# ─────────────────────────────────────────────
# PATTERN 1: WORD DICTIONARY (WILDCARD SEARCH)
# ─────────────────────────────────────────────

class WordDictionary:
    """Dict supporting '.' wildcard in search. (LC #211)"""

    def __init__(self):
        self.root = TrieNode()

    def add_word(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        return self._search(word, 0, self.root)

    def _search(self, word, idx, node):
        if idx == len(word):
            return node.is_end

        ch = word[idx]
        if ch == '.':
            # Try all children
            return any(self._search(word, idx+1, child)
                       for child in node.children.values())
        elif ch in node.children:
            return self._search(word, idx+1, node.children[ch])

        return False


# ─────────────────────────────────────────────
# PATTERN 2: WORD SEARCH II (trie + grid DFS)
# ─────────────────────────────────────────────

def find_words(board, words):
    """Find all words from list in grid. (LC #212)
    
    Build trie of all words. DFS from every cell.
    Prune: if no trie path matches current prefix, stop DFS.
    """
    trie = Trie()
    for word in words:
        trie.insert(word)

    ROWS, COLS = len(board), len(board[0])
    found = set()

    def dfs(r, c, node):
        if node.is_end and node.word:
            found.add(node.word)

        if r < 0 or r >= ROWS or c < 0 or c >= COLS:
            return

        ch = board[r][c]
        if ch not in node.children or ch == '#':
            return

        child = node.children[ch]
        board[r][c] = '#'               # mark visited

        for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
            dfs(r+dr, c+dc, child)

        board[r][c] = ch                # restore (backtrack)

    for r in range(ROWS):
        for c in range(COLS):
            dfs(r, c, trie.root)

    return list(found)


# ─────────────────────────────────────────────
# PATTERN 3: LONGEST COMMON PREFIX
# ─────────────────────────────────────────────

def longest_common_prefix(words):
    """Longest prefix common to all words. (LC #14)"""
    trie = Trie()
    for word in words:
        trie.insert(word)

    prefix = []
    node = trie.root

    while True:
        # Single child + not end of a word → part of common prefix
        if len(node.children) == 1 and not node.is_end:
            ch = next(iter(node.children))
            prefix.append(ch)
            node = node.children[ch]
        else:
            break

    return "".join(prefix)


# ─────────────────────────────────────────────
# PATTERN 4: XOR MAXIMUM (BIT TRIE)
# ─────────────────────────────────────────────
# Store binary representations. At each bit, try to go opposite
# direction (to maximize XOR).

class BitTrie:
    """Trie for XOR maximization."""

    def __init__(self):
        self.root = TrieNode()

    def insert(self, num):
        node = self.root
        for i in range(31, -1, -1):    # 32-bit integers
            bit = (num >> i) & 1
            if bit not in node.children:
                node.children[bit] = TrieNode()
            node = node.children[bit]

    def max_xor(self, num):
        node = self.root
        xor = 0
        for i in range(31, -1, -1):
            bit = (num >> i) & 1
            opposite = 1 - bit
            if opposite in node.children:
                xor |= (1 << i)         # we can get a 1 bit here
                node = node.children[opposite]
            else:
                node = node.children[bit]
        return xor


def maximum_xor(nums):
    """Max XOR of any two numbers in array. (LC #421)"""
    bt = BitTrie()
    for num in nums:
        bt.insert(num)
    return max(bt.max_xor(num) for num in nums)


# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== TRIE ===")

    t = Trie()
    for word in ["apple", "app", "application", "apply", "apt"]:
        t.insert(word)

    print(f"Search 'app': {t.search('app')}")              # True
    print(f"Search 'ap': {t.search('ap')}")                # False
    print(f"Starts with 'app': {t.starts_with('app')}")    # True
    print(f"Autocomplete 'app': {sorted(t.autocomplete('app'))}")
    # ['app', 'apple', 'application', 'apply']

    wd = WordDictionary()
    wd.add_word("bad")
    wd.add_word("dad")
    wd.add_word("mad")
    print(f"Search '.ad': {wd.search('.ad')}")             # True
    print(f"Search 'b..': {wd.search('b..')} ")            # True
    print(f"Search 'bat': {wd.search('bat')}")             # False

    board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
    dict_words = ["oath","pea","eat","rain"]
    print(f"Word search II: {sorted(find_words(board, dict_words))}")  # ['eat','oath']

    words_lcp = ["flower","flow","flight"]
    print(f"Longest common prefix {words_lcp}: '{longest_common_prefix(words_lcp)}'")  # 'fl'

    nums = [3,10,5,25,2,8]
    print(f"Max XOR in {nums}: {maximum_xor(nums)}")  # 28
