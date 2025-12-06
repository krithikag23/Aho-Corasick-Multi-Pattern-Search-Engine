# aho_corasick.py

from collections import deque, defaultdict
from typing import Dict, List, Tuple


class AhoCorasick:
    """
    Aho–Corasick automaton for multi-pattern string matching.

    Usage:
        ac = AhoCorasick()
        ac.add_pattern("he")
        ac.add_pattern("she")
        ac.add_pattern("hers")
        ac.add_pattern("his")
        ac.build()
        matches = ac.search("ushers")
    """

    def __init__(self):
        # Each node: { 'next': {char: state}, 'fail': int, 'output': [pattern_ids] }
        self.next: List[Dict[str, int]] = []
        self.fail: List[int] = []
        self.output: List[List[int]] = []
        self.patterns: List[str] = []

        # Create root node (state 0)
        self._create_node()

    def _create_node(self) -> int:
        self.next.append(defaultdict(lambda: -1))
        self.fail.append(0)
        self.output.append([])
        return len(self.next) - 1

    def add_pattern(self, pattern: str) -> None:
        """
        Add a pattern to the trie (must call build() later).
        """
        if not pattern:
            return

        state = 0
        for ch in pattern:
            if self.next[state][ch] == -1:
                self.next[state][ch] = self._create_node()
            state = self.next[state][ch]

        pattern_id = len(self.patterns)
        self.patterns.append(pattern)
        self.output[state].append(pattern_id)

    def build(self) -> None:
        """
        Build failure links using BFS. Must be called after all patterns are added.
        """
        q = deque()

        # Initialize depth-1 fail links to root
        for ch, nxt in self.next[0].items():
            if nxt != -1:
                self.fail[nxt] = 0
                q.append(nxt)
            else:
                self.next[0][ch] = 0

        # BFS to build the automaton
        while q:
            state = q.popleft()

            for ch, nxt in list(self.next[state].items()):
                if nxt == -1:
                    continue
                q.append(nxt)

                # Compute failure link for child
                f = self.fail[state]
                while f != 0 and self.next[f][ch] == -1:
                    f = self.fail[f]
                self.fail[nxt] = self.next[f][ch] if self.next[f][ch] != -1 else 0

                # Merge output from failure state
                self.output[nxt].extend(self.output[self.fail[nxt]])

    def search(self, text: str) -> List[Tuple[int, int, str]]:
        """
        Search all patterns in the given text.

        Returns list of (start_index, end_index, pattern).
        """
        state = 0
        results: List[Tuple[int, int, str]] = []

        for i, ch in enumerate(text):
            # Follow fail links if there's no edge for this char
            while state != 0 and self.next[state][ch] == -1:
                state = self.fail[state]

            nxt = self.next[state][ch]
            if nxt != -1:
                state = nxt
            else:
                state = 0

            # If this state has any pattern outputs, record matches
            for pattern_id in self.output[state]:
                pattern = self.patterns[pattern_id]
                end = i
                start = i - len(pattern) + 1
                results.append((start, end, pattern))

        return results
