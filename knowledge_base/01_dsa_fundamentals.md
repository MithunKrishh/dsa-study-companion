# DSA Fundamentals

## 1. What are Data Structures and Algorithms?

Data Structures and Algorithms (DSA) is the study of organizing data and designing step-by-step procedures to solve computational problems. A data structure defines how data is stored, related, and accessed. An algorithm is a finite sequence of instructions that transforms input into an output.

A good solution is not judged only by whether it produces the correct answer. It is also judged by how much time and memory it needs as the input grows. DSA helps a programmer select a suitable representation and a suitable algorithm for a problem.

Examples of data structures include arrays, linked lists, stacks, queues, trees, graphs, and hash tables. Examples of algorithms include linear search, binary search, sorting, graph traversal, and dynamic programming.

## 2. Abstract Data Types

An abstract data type (ADT) describes the behavior and operations of a structure without requiring one particular implementation. A stack ADT, for example, supports push, pop, and peek. It can be implemented using an array or a linked list.

Separating the interface from the implementation is useful because a program can depend on the operations it needs rather than the internal storage details.

## 3. Time Complexity

Time complexity describes how the number of operations grows as input size `n` grows. Big-O notation is commonly used to describe an upper bound on growth.

| Complexity | Name | Typical example |
|---|---|---|
| O(1) | Constant | Accessing an array element by index |
| O(log n) | Logarithmic | Binary search on sorted data |
| O(n) | Linear | Scanning every array element once |
| O(n log n) | Linearithmic | Merge sort |
| O(n²) | Quadratic | Comparing every pair in a simple nested loop |
| O(2^n) | Exponential | A basic exhaustive subset search |

When analysing loops, count how the work changes with input size. One loop from 0 to n usually performs O(n) work. Two nested loops that each run n times usually perform O(n²) work. A loop that halves the remaining input each iteration often performs O(log n) work.

Big-O ignores constant factors and lower-order terms for growth-rate comparison. For example, `3n² + 5n + 8` is O(n²).

Best case describes the most favorable input, average case describes expected behavior under an assumed input distribution, and worst case describes the maximum work for inputs of a given size.

## 4. Space Complexity

Space complexity describes memory usage as input size grows. Auxiliary space is the extra memory used by the algorithm, excluding the input itself when that distinction is being made.

An algorithm that uses a fixed number of extra variables has O(1) auxiliary space. Creating another array containing n elements requires O(n) auxiliary space. Recursive calls also use stack memory; recursion depth can therefore affect space complexity.

## 5. Arrays

An array stores a sequence of elements in indexed positions. In a typical array implementation, elements are stored contiguously, allowing direct calculation of an element's address from its index.

Example: `[10, 20, 30, 40]`

Common operations:
- Access by index: O(1).
- Update by index: O(1).
- Linear search: O(n).
- Insert or delete in the middle: O(n), because later elements may need to shift.
- Append to a dynamic array: amortized O(1), although an individual resize can take O(n).

Arrays are useful when fast indexed access and iteration are important. They are less convenient when many insertions or deletions occur near the beginning or middle.

A common array technique is the two-pointer method. Two indices move through the array according to a condition. It is often useful for sorted arrays, pair-sum problems, removing duplicates, and reversing elements.

The sliding-window technique maintains a range of elements and updates the range as it moves. It can reduce repeated work in contiguous-subarray or substring problems.

## 6. Strings

A string is a sequence of characters. Many string problems can be solved using array-like indexing, two pointers, or a frequency table.

Common tasks include reversing a string, checking a palindrome, counting character frequencies, finding repeated characters, and checking whether two strings are anagrams.

A palindrome reads the same forward and backward, such as `level`. A two-pointer palindrome check compares the first and last characters, then moves both pointers toward the center.

An anagram contains the same character frequencies as another string, regardless of order. A frequency-counting approach can solve this in O(n) time when the character set is bounded.

## 7. Linked Lists

A linked list is a sequence of nodes. Each node stores data and one or more references to other nodes.

Types:
- Singly linked list: each node points to the next node.
- Doubly linked list: each node points to both the previous and next nodes.
- Circular linked list: the final node links back to the first node.

Typical singly linked list complexities:
- Access by position: O(n).
- Search: O(n).
- Insert at head: O(1).
- Delete at head: O(1).
- Insert after a known node: O(1).

Linked lists are useful when insertions and deletions at known positions are frequent. They do not provide constant-time indexed access because nodes must be traversed.

The slow-and-fast pointer pattern uses two pointers that move at different speeds. It can detect a cycle and find the middle node of a linked list.

## 8. Stacks

A stack follows LIFO: Last In, First Out. The last element inserted is the first one removed.

Main operations:
- Push: insert an element at the top.
- Pop: remove the top element.
- Peek or top: inspect the top element without removing it.

These operations are generally O(1) when the stack is implemented appropriately.

Applications include function-call management, recursion, undo operations, parentheses matching, expression evaluation, and depth-first search.

For balanced-parentheses checking, push each opening bracket. When a closing bracket appears, compare it with the top opening bracket. The expression is balanced only if every closing bracket matches and the stack is empty at the end.

## 9. Queues

A queue follows FIFO: First In, First Out. The earliest inserted element is removed first.

Main operations:
- Enqueue: insert at the rear.
- Dequeue: remove from the front.
- Front or peek: inspect the first element.

With a suitable circular-array or linked-list implementation, enqueue and dequeue can both be O(1).

Applications include task scheduling, request processing, breadth-first search, and simulations of waiting lines.

A deque (double-ended queue) supports insertion and removal at both ends. It can be useful for sliding-window problems and algorithms that need both stack-like and queue-like behavior.

## 10. Hashing and Hash Tables

Hashing uses a hash function to map a key to a bucket or index. A hash table stores key-value pairs and uses the hash to locate a likely storage position.

Average-case insertion, lookup, and deletion are generally O(1). Worst-case performance can be O(n), for example when many keys collide.

A collision occurs when different keys map to the same bucket. Common collision-resolution strategies include:
- Separate chaining: each bucket stores a collection of entries.
- Open addressing: another slot is searched within the table when a collision occurs.

Hash tables are useful for frequency counting, membership checks, caches, and mapping identifiers to values. Their performance depends on a suitable hash function and collision handling.

## 11. Choosing a Structure

- Need fast indexed access: use an array or dynamic array.
- Need insertion at the head or known-node insertion: consider a linked list.
- Need LIFO behavior: use a stack.
- Need FIFO behavior: use a queue.
- Need fast average key lookup: use a hash table.
- Need hierarchical relationships: use a tree.
- Need relationships between arbitrary entities: use a graph.

The best choice depends on the operations the application performs most often. Always consider both time and space complexity.
