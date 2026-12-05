from collections import defaultdict, deque

with open("4.txt", "r") as f:
    WORDS = set(word for word in f.read().splitlines() if len(word) == 4)

ALPHABETS = [chr(i + ord('a')) for i in range(26)]
TARGET = 'poop'

#do a dfs/bfs, exploring all words at each 'level'(depth).
def solution_path(curr_word, seen, target):
    path = [target]
    while seen[curr_word]:
        path.append(curr_word)
        curr_word = seen[curr_word]
    path.append(curr_word)
    return path[::-1]

def solve(word, target=TARGET, words=WORDS):
    seen = {} # child -> parent mapping for tracing the solution path
    seen[word] = None
    queue = deque([word])
    while queue:
        curr_word = queue.popleft()
        for i in range(len(word)):
            for c in ALPHABETS:
                new_word = curr_word[:i] + c + curr_word[i+1:]
                if new_word == target:
                    return solution_path(curr_word, seen, target)
                if new_word in words and new_word not in seen:
                    seen[new_word] = curr_word
                    queue.append(new_word)
    return None
