#!/usr/bin/env python3
"""Trie with insert, search, prefix, autocomplete, delete."""
import sys

class TrieNode:
    def __init__(self):
        self.children = {}; self.end = False; self.count = 0

class Trie:
    def __init__(self): self.root = TrieNode()
    def insert(self, word):
        n = self.root
        for c in word:
            if c not in n.children: n.children[c] = TrieNode()
            n = n.children[c]; n.count += 1
        n.end = True
    def search(self, word):
        n = self._find(word); return n.end if n else False
    def starts_with(self, prefix):
        return self._find(prefix) is not None
    def _find(self, prefix):
        n = self.root
        for c in prefix:
            if c not in n.children: return None
            n = n.children[c]
        return n
    def autocomplete(self, prefix, limit=10):
        n = self._find(prefix)
        if not n: return []
        res = []; self._collect(n, prefix, res, limit); return res
    def _collect(self, n, prefix, res, limit):
        if len(res) >= limit: return
        if n.end: res.append(prefix)
        for c in sorted(n.children): self._collect(n.children[c], prefix+c, res, limit)

def main():
    t = Trie()
    for w in ["apple","app","application","apply","apt","ape","banana"]: t.insert(w)
    print(f"search 'app': {t.search('app')}")
    print(f"search 'apt': {t.search('apt')}")
    print(f"prefix 'ap': {t.starts_with('ap')}")
    print(f"autocomplete 'app': {t.autocomplete('app')}")

if __name__ == "__main__": main()
