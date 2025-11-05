# FP-Growth Algorithm Implementation in Python

## Overview

This project is a Python implementation of the **FP-Growth (Frequent Pattern Growth) algorithm**, which is a popular data mining technique used to discover **frequent itemsets** in transactional datasets.

The algorithm efficiently finds frequent patterns without generating candidate sets, making it faster than the classic Apriori algorithm for large datasets.

This implementation is suitable for learning purposes, data analysis experiments, and demonstrating strong analytical and programming skills.

---

## Features

* Build the FP-Tree from transactional data.
* Support for **minimum support threshold** input by the user.
* Recursively mines **frequent itemsets**.
* Handles duplicates and sorts items based on frequency for efficient mining.
* Outputs results to a text file (`output.txt`) in a readable format.

---

## How to Use

1. **Prepare your data**

   * Create a file named `InputData.txt` with the following format:

   ```text
   data=[
       ['item1', 'item2', 'item3'],
       ['item2', 'item4'],
       ['item1', 'item2'],
       ...
   ]
   ```

2. **Run the algorithm**

   ```bash
   python fpgrowth.py
   ```

3. **Enter the minimum support** when prompted.

4. **View the output** in `output.txt`:

   ```text
   item1, item2: 3
   item2, item4: 2
   ...
   ```

---

## Code Structure

* `TreeNode` class: Represents nodes in the FP-Tree.
* `create_tree()`: Builds the FP-Tree from transactions.
* `update_tree()`: Inserts transactions into the FP-Tree.
* `mine_tree()`: Recursively finds frequent itemsets.
* `ascend_tree()`: Traces the path from leaf nodes to the root.
* `fpgrowth()`: Main function to run the algorithm and handle input/output.

---

## Example

Given the input:

```python
data=[
    ['apple', 'banana', 'lemon'],
    ['banana', 'berry'],
    ['apple', 'banana'],
    ['apple', 'berry'],
    ['banana', 'lemon']
]
```

And a **minimum support of 2**, the algorithm will produce frequent itemsets like:

```text
apple, banana: 2
banana: 4
berry: 2
```

---

## Why This Project Matters

* Demonstrates ability to **implement complex algorithms** from scratch.
* Shows understanding of **data structures** (trees, links, recursion).
* Highlights skills in **analytical thinking** and **problem-solving**, valuable even for fields outside computer science, such as **engineering management**.

---

## Requirements

* Python 3.x
* No external libraries required

