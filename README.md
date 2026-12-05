# Poople Solver

Simple Python Algorithm to solve any length version of the game 'poople'.

Served frontend is specifically for 'poople': Finds a path from any 4 letter word to `poop`, changing one letter at a time and always landing on a real word.

Example: `cool -> pool -> poop`

## How it works

- `4.txt` is a plain list of 4 letter words, one per line. This is our dictionary. For a general, 'l' lettered problem, would need an equivalent word list.
- `solver.py` loads that list into a set. Then `solve()` starts a BFS from the starting word. For every word it tries swapping each of the 4 positions with all 26 letters, and pushes the new word into the queue if it's a real word and not seen before. A `seen` dict stores child -> parent so once we hit `poop` we can walk back and build the path. If the queue runs out, no solution.
- `main.py` is the FastAPI launcher. `POST /solve` takes a word and returns the path as JSON, `GET /` serves `index.html`. That's it.

## Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open http://127.0.0.1:8000



## Time & Space Complexity

Let:
- `L` = length of each word.
- `N` = number of valid words in the dictionary (`WORDS`).
- Alphabet size = 26.

The algorithm performs BFS on an implicit graph, where each word is a node and two words are connected if they differ by exactly one character.

### Time Complexity

For each word dequeued from the BFS queue:

1. Iterate over all `L` character positions.
2. Try all 26 possible characters at each position.
3. Construct a new word, which takes `O(L)` time in Python because of string slicing and concatenation.
4. Check membership in `words` and `seen` (both sets/dictionaries, expected `O(1)`).

Therefore, processing one word costs:

`O(L * 26 * L) = O(26L^2)`

Since 26 is constant, this simplifies to:

`O(L^2)`

In the worst case, BFS visits all `N` dictionary words.

Thus, the overall time complexity is:

**`O(N * L^2)`**

**Why BFS instead of DFS?**

Although BFS and DFS have the same worst-case time complexity here, BFS is preferable because it guarantees the shortest transformation path.

If the shortest solution is at depth d from the starting word, BFS explores all nodes at depths less than d before exploring depth d. Therefore, it is guaranteed to find the shortest path first.

DFS does not provide this guarantee. It may explore a much deeper path before finding a solution, even if a shorter path exists.

### Space Complexity

- `seen`: stores up to `N` words.
- `queue`: stores up to `N` words.
- Each word has length `L`.

Therefore, the space complexity is:

**`O(N * L)`**

## Note

The HTML/CSS frontend (`index.html`) is AI generated. The python logic is written without AI assistance. The word list was found from a public github repo.
