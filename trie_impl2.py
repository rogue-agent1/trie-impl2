#!/usr/bin/env python3
"""trie_impl2 - Trie with autocomplete and prefix counting."""
import sys
class TrieNode:
    def __init__(self):
        self.children = {}; self.is_end = False; self.count = 0
class Trie:
    def __init__(self): self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for c in word:
            if c not in node.children: node.children[c] = TrieNode()
            node = node.children[c]; node.count += 1
        node.is_end = True
    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end
    def _find(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children: return None
            node = node.children[c]
        return node
    def starts_with(self, prefix):
        node = self._find(prefix)
        return node.count if node else 0
    def autocomplete(self, prefix, limit=10):
        node = self._find(prefix)
        if not node: return []
        results = []
        def dfs(n, path):
            if len(results) >= limit: return
            if n.is_end: results.append(prefix + path)
            for c in sorted(n.children): dfs(n.children[c], path + c)
        dfs(node, ""); return results
if __name__ == "__main__":
    t = Trie()
    words = ["apple","app","application","apt","banana","band","bandana","bat","bath"]
    for w in words: t.insert(w)
    if len(sys.argv) > 1:
        prefix = sys.argv[1]
        print(f"Prefix '{prefix}': {t.starts_with(prefix)} words")
        print(f"Autocomplete: {t.autocomplete(prefix)}")
    else:
        for p in ["app","ba","ban"]:
            print(f"'{p}' → {t.autocomplete(p)} ({t.starts_with(p)} matches)")
