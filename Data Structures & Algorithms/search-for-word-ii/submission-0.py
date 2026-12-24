from typing import List


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False
        self.word = ""


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            curr = root
            for ch in w:
                if ch not in curr.children:
                    curr.children[ch] = TrieNode()
                curr = curr.children[ch]
            curr.is_word = True
            curr.word = w

        rows, cols = len(board), len(board[0])
        res = []
        visit = set()

        def dfs(r: int, c: int, node: TrieNode) -> None:
            if (
                r < 0
                or c < 0
                or r >= rows
                or c >= cols
                or (r, c) in visit
                or board[r][c] not in node.children
            ):
                return

            visit.add((r, c))
            ch = board[r][c]
            next_node = node.children[ch]

            if next_node.is_word:
                res.append(next_node.word)
                next_node.is_word = False

            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                dfs(r + dr, c + dc, next_node)

            visit.remove((r, c))

            # Prune leaf trie nodes that no longer lead to any remaining words
            if not next_node.children and not next_node.is_word:
                del node.children[ch]

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return res