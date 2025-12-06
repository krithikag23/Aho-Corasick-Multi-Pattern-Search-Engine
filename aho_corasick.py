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