# 💥 Aho–Corasick Multi-Pattern Search Engine
This project implements the **Aho–Corasick algorithm** for
**multi-pattern string matching**.

Unlike naive search or even Rabin–Karp, Aho–Corasick can search for
**dozens or hundreds of patterns in a single pass** over the text.

---

## ✨ Features

- Build a trie of patterns
- Construct failure links (like KMP on a trie)
- Find all occurrences of all patterns in `O(text_length + matches)` time
- Pure Python implementation (no external libraries)

---

## 🧠 Use Cases

- Spam / keyword filtering
- Intrusion detection systems (like Snort)
- Antivirus signature matching
- Log scanning for multiple error patterns

---

## 🚀 Run

```bash
python main.py

