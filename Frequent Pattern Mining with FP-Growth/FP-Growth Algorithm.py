import ast

# Define TreeNode class to create tree nodes
class TreeNode:
    def __init__(self, name, frequency, parent):
        self.name = name
        self.frequency = frequency
        self.parent = parent
        self.link = None
        self.children = {}

    def increment(self, frequency):
        self.frequency += frequency

# Update the tree with filtered transactions
def update_tree(items, node, header_table):
    first_item = items[0]
    if first_item in node.children:
        node.children[first_item].increment(1)
    else:
        new_node = TreeNode(first_item, 1, node)
        node.children[first_item] = new_node

        # Link the new node to nodes having the same item name
        if not header_table[first_item][1]:
            header_table[first_item][1] = new_node
        else:
            update_header(new_node, header_table[first_item][1])

    if len(items) > 1:
        update_tree(items[1:], node.children[first_item], header_table)

# Update the header table to link similar items
def update_header(node_to_test, target_node):
    while target_node.link is not None:
        target_node = target_node.link
    target_node.link = node_to_test

# Find frequent itemsets
def mine_tree(header_table, min_support, prefix: set, freq_items: list):
    # Elements should be sorted based on their frequency in ascending order
    items = sorted(list(header_table.items()), key=lambda item: item[1][0])
    for item, nodes in items:
        # Add to our item prefix
        new_prefix = prefix.copy()
        new_prefix.add(item)
        support = nodes[0]
        freq_items.append((new_prefix, support))

        # Construct conditional pattern base
        conditional_patterns = []
        node = nodes[1]
        while node:
            itemset = set()
            ascend_tree(node, itemset)
            for _ in range(node.frequency):
                conditional_patterns.append(itemset)
            node = node.link

        # Construct conditional FP-Tree
        conditional_tree_root, new_header_table = create_tree(conditional_patterns, min_support)
        if new_header_table:
            # Call mine_tree recursively
            mine_tree(new_header_table, min_support, new_prefix, freq_items)


# Ascend tree
def ascend_tree(leaf_node, prefix_path):
    """Ascend from a leaf node to root collecting only the item names."""
    if leaf_node.parent and leaf_node.parent.name != 'Null Set':
        prefix_path.add(leaf_node.parent.name)
        ascend_tree(leaf_node.parent, prefix_path)

# Find prefix path
def find_prefix_path(base_pat, treeNode):
    cond_pats = {}
    while treeNode is not None:
        prefix_path = []
        ascend_tree(treeNode, prefix_path)
        if len(prefix_path) > 1:
            cond_pats[frozenset(prefix_path[1:])] = treeNode.frequency
        treeNode = treeNode.link
    return cond_pats

# Create the FP-growth tree
def create_tree(transactions, min_support):
    header_table = {}
    for transaction in transactions:
        unique_transaction = set(transaction)  # حذف تکراری‌ها با تبدیل به مجموعه (set)
        for item in unique_transaction:
            header_table[item] = header_table.get(item, 0) + 1

    # Remove items not meeting min_support
    for k in list(header_table):
        if header_table[k] < min_support:
            del(header_table[k])

    freq_itemset = set(header_table.keys())
    if not freq_itemset:
        return None, None

    for k in header_table:
        header_table[k] = [header_table[k], None]
    
    tree_root = TreeNode('Null Set', 1, None)
    for transaction in transactions:
        transaction_filtered = [item for item in set(transaction) if item in freq_itemset]
        transaction_filtered.sort(key=lambda item: header_table[item][0], reverse=True)
        if transaction_filtered:
            update_tree(transaction_filtered, tree_root, header_table)

    return tree_root, header_table


# Load data from file
def load_data(file_path):
    with open(file_path) as f:
        return ast.literal_eval(f.read().split('=')[1])

# Main function to run FP-growth algorithm
def fpgrowth():
    file_path = "InputData.txt"  # Specify your dataset file name
    transactions = load_data(file_path)
    min_support = int(input("Please enter the minimum support: "))

    # Build the FP-growth tree
    tree, header_table = create_tree(transactions, min_support)

    # Find frequent itemsets
    freq_items = []
    if tree is not None:
        mine_tree(header_table, min_support, set(), freq_items)

    # Write the frequent itemsets to the output file
    output_file_name = "output.txt"
    with open(output_file_name, 'w') as f:
        for itemset, support in sorted(freq_items, key=lambda i: i[1], reverse=True):
            # Make sure to write the output in readable format
            f.write(f"{', '.join(itemset)}: {support}\n")    
        print(f"Frequent itemsets written to {output_file_name}")

# Run the FP-growth algorithm
fpgrowth()
