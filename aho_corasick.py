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