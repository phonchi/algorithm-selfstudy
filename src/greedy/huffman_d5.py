import heapq
from dataclasses import dataclass
from itertools import count

@dataclass
class Node:
    char: str = ""
    left: object = None
    right: object = None

def huffman(freq):
    serial = count()
    Q = [(f, next(serial), Node(c)) for c, f in freq.items()]
    heapq.heapify(Q)  # CLRS 2
    while len(Q) > 1:  # CLRS 3
        fx, _, x = heapq.heappop(Q)  # CLRS 5
        fy, _, y = heapq.heappop(Q)  # CLRS 6
        z = Node(left=x, right=y)  # CLRS 4, 7–8
        heapq.heappush(Q, (fx+fy, next(serial), z))  # CLRS 9–10
    return Q[0][2]  # CLRS 11

def codewords(node, prefix=""):
    if node.char:
        return {node.char: prefix}
    return (codewords(node.left, prefix+"0")
            | codewords(node.right, prefix+"1"))

freq = dict(zip("abcdef", [45000, 13000, 12000,
                          16000, 9000, 5000]))
tree = huffman(freq)
words = codewords(tree)
assert words == dict(zip("abcdef", ["0", "101", "100", "111",
                                    "1101", "1100"]))
for c in freq:
    print(c, words[c], len(words[c]))
cost = sum(freq[c]*len(words[c]) for c in freq)
assert cost == 224000 and sum(freq.values())*3 == 300000
print(cost, "bits")

def encode(text, words):
    return "".join(words[c] for c in text)

def decode(bits, root):
    node, result = root, []
    for bit in bits:
        node = node.left if bit == "0" else node.right
        if node.char:
            result.append(node.char)
            node = root
    if node is not root:
        raise ValueError("incomplete codeword")
    return "".join(result)

bits = encode("face", words)
assert bits == "110001001101"
assert decode(bits, tree) == "face"
print(bits, decode(bits, tree))
