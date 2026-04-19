
def build(tree, arr, node, start, end):
    if start == end:
        tree[node] = arr[start]
    else:
        mid = (start + end) // 2
        build(tree, arr, 2*node, start, mid)
        build(tree, arr, 2*node+1, mid+1, end)
        tree[node] = tree[2*node] + tree[2*node+1]


def query(tree, node, start, end, L, R):
    if R < start or end < L:
        return 0
    if L <= start and end <= R:
        return tree[node]
    
    mid = (start + end) // 2
    return query(tree, 2*node, start, mid, L, R) + \
           query(tree, 2*node+1, mid+1, end, L, R)


def update(tree, arr, node, start, end, idx, val):
    if start == end:
        arr[idx] = val
        tree[node] = val
    else:
        mid = (start + end) // 2
        if idx <= mid:
            update(tree, arr, 2*node, start, mid, idx, val)
        else:
            update(tree, arr, 2*node+1, mid+1, end, idx, val)
        
        tree[node] = tree[2*node] + tree[2*node+1]



arr = [10, 20, 30, 40]
n = len(arr)

tree = [0] * (4 * n)

build(tree, arr, 1, 0, n-1)

print("Sum (1 to 3):", query(tree, 1, 0, n-1, 1, 3))

update(tree, arr, 1, 0, n-1, 2, 50)

print("After update:")
print("Sum (1 to 3):", query(tree, 1, 0, n-1, 1, 3))