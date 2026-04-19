
def create_trie():
    return {}


def insert(trie, word):
    node = trie
    for ch in word:
        if ch not in node:
            node[ch] = {}
        node = node[ch]
    node['*'] = True 


def dfs(node, prefix, results):
    if '*' in node:
        results.append(prefix)
    
    for ch in node:
        if ch != '*':
            dfs(node[ch], prefix + ch, results)

def autocomplete(trie, prefix):
    node = trie
    for ch in prefix:
        if ch not in node:
            return []
        node = node[ch]
    
    results = []
    dfs(node, prefix, results)
    return results

trie = create_trie()

words = ["discover","distinct","distribute","digital","dismiss"]

for word in words:
    insert(trie, word)

prefix = input("Enter prefix: ")
print("Suggestions:", autocomplete(trie, prefix))