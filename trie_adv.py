#!/usr/bin/env python3
"""trie_adv - Advanced trie with prefix search, autocomplete, and delete."""
import sys

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False
        self.count = 0

class Trie:
    def __init__(self):
        self.root = TrieNode()
    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True
        node.count += 1
    def search(self, word):
        node = self._find(word)
        return node is not None and node.is_end
    def starts_with(self, prefix):
        return self._find(prefix) is not None
    def _find(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node
    def autocomplete(self, prefix, limit=10):
        node = self._find(prefix)
        if not node:
            return []
        results = []
        self._collect(node, prefix, results, limit)
        return results
    def _collect(self, node, prefix, results, limit):
        if len(results) >= limit:
            return
        if node.is_end:
            results.append(prefix)
        for ch in sorted(node.children):
            self._collect(node.children[ch], prefix + ch, results, limit)
    def delete(self, word):
        return self._delete(self.root, word, 0)
    def _delete(self, node, word, depth):
        if depth == len(word):
            if not node.is_end:
                return False
            node.is_end = False
            node.count = 0
            return len(node.children) == 0
        ch = word[depth]
        if ch not in node.children:
            return False
        should_delete = self._delete(node.children[ch], word, depth + 1)
        if should_delete:
            del node.children[ch]
            return not node.is_end and len(node.children) == 0
        return False

def test():
    t = Trie()
    for w in ["apple", "app", "application", "apt", "banana", "band"]:
        t.insert(w)
    assert t.search("app") and t.search("apple")
    assert not t.search("ap")
    assert t.starts_with("ap")
    ac = t.autocomplete("app")
    assert ac == ["app", "apple", "application"]
    ac2 = t.autocomplete("ban")
    assert ac2 == ["banana", "band"]
    t.delete("app")
    assert not t.search("app")
    assert t.search("apple")
    print("OK: trie_adv")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        test()
    else:
        print("Usage: trie_adv.py test")
