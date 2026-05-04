# huffman_codes.py
# Huffman Coding - greedy algorithm to generate prefix codes
chars = ['a', 'b', 'c', 'd', 'e', 'f']
freq = [5, 9, 12, 13, 16, 45]

# Create a list of nodes: [character, frequency, left, right]
nodes = []
for i in range(len(chars)):
    nodes.append([chars[i], freq[i], None, None])

# Find the index of the smallest frequency node
def find_smallest(nodes):
    smallest = 0
    for i in range(1, len(nodes)):
        if nodes[i][1] < nodes[smallest][1]:
            smallest = i
    return smallest

# Build the Huffman tree
while len(nodes) > 1:
    i = find_smallest(nodes)
    node1 = nodes.pop(i)
    j = find_smallest(nodes)
    node2 = nodes.pop(j)
    merged = [None, node1[1] + node2[1], node1, node2]
    nodes.append(merged)

# Generate codes by walking the tree
codes = {}
def build_codes(node, current_code):
    if node is not None:
        if node[0] is not None:
            codes[node[0]] = current_code
        build_codes(node[2], current_code + '0')
        build_codes(node[3], current_code + '1')

build_codes(nodes[0], '')
print('Characters:', chars)
print('Frequencies:', freq)
print('Huffman Codes:')
for ch in chars:
    print(ch, ':', codes[ch])
