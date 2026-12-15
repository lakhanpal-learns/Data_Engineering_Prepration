# The Tree Measurer

**Company:** Rackspace Technology

## Problem

Find the maximum depth of a binary tree.

Each node is represented by a dictionary containing:
- `val`: the node's value
- `left`: the left child, or `None`
- `right`: the right child, or `None`

The maximum depth is the number of nodes on the longest path from the root node down to a leaf.

## Solution

```python
def max_depth(root) -> int:
    if root is None:
        return 0

    left_depth = max_depth(root["left"])
    right_depth = max_depth(root["right"])

    return 1 + max(left_depth, right_depth)
```

## How it works

This solution uses **recursion**: the function calls itself to measure the depth of each subtree.

1. **Base case:** If `root is None`, return `0`. An empty tree has depth zero.
2. **Measure the left subtree:** `max_depth(root["left"])` returns the left child's maximum depth.
3. **Measure the right subtree:** `max_depth(root["right"])` returns the right child's maximum depth.
4. **Choose the deeper side:** `max(left_depth, right_depth)` selects the longer path.
5. **Count the current node:** Add `1` for the current root node.

The recursive calls keep going down until they reach `None`. Then their return values travel back up the call stack, allowing each parent node to calculate its depth.

## Dry run

Consider this tree:

```text
        3
       / \
      9   20
         /  \
        15   7
```

- Nodes `9`, `15`, and `7` are leaves. Each has no children, so its depth is `1`.
- Node `20` gets left depth `1` and right depth `1`. Its depth is `1 + max(1, 1) = 2`.
- Root node `3` gets left depth `1` and right depth `2`. Its depth is `1 + max(1, 2) = 3`.

Final answer: `3`.

## Complexity

Let **n** be the number of nodes and **h** be the height of the tree.

- **Time:** O(n) — each node is visited once.
- **Space:** O(h) — the recursive call stack can contain up to one call per level. In a skewed tree, this can be O(n); in a balanced tree, it is O(log n).

## Revision takeaway

For a recursive tree problem:

- Identify the base case for an empty node.
- Ask the same question for each child subtree.
- Combine the child answers.
- Include the current node in the result.

**Remember:** `max_depth` is the function we define. Python's built-in `max()` chooses the larger of the two returned depths.
