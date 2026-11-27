# Searching, Sorting and Recursion

## 1. Searching

Searching is the process of locating a target value in a collection. The right search algorithm depends on whether the data is sorted and how the data is stored.

### Linear Search

Linear search checks elements one by one until the target is found or the collection ends.

Steps:
1. Start at the first element.
2. Compare the current element with the target.
3. If they match, return the index.
4. Otherwise, move to the next element.
5. If the end is reached without a match, report not found.

Time complexity:
- Best case: O(1), when the first element matches.
- Worst case: O(n), when the target is last or absent.
- Auxiliary space: O(1) for an iterative implementation.

Linear search works on sorted and unsorted collections. It is simple and can be appropriate for small inputs.

### Binary Search

Binary search repeatedly halves a sorted search interval.

Steps:
1. Set `low` to the first index and `high` to the last index.
2. Calculate `mid = low + (high - low) // 2`.
3. If the middle value equals the target, return its index.
4. If the target is smaller, continue in the left half.
5. If the target is larger, continue in the right half.
6. Stop when the target is found or `low` becomes greater than `high`.

Time complexity is O(log n), because the remaining search interval is approximately halved after each comparison. Iterative binary search uses O(1) auxiliary space. Recursive binary search uses O(log n) call-stack space.

Binary search requires sorted data and efficient access to the middle element. It is therefore naturally suited to arrays, not ordinary linked lists.

## 2. Sorting

Sorting arranges elements in ascending or descending order. Sorting can make searching, grouping, and duplicate detection easier.

### Bubble Sort

Bubble sort repeatedly compares adjacent elements and swaps them when they are in the wrong order. After each pass, a large element moves toward the end.

- Best case with an early-exit check: O(n).
- Average case: O(n²).
- Worst case: O(n²).
- Auxiliary space: O(1).
- Stable: yes, when equal elements are not swapped unnecessarily.

### Selection Sort

Selection sort repeatedly finds the smallest remaining element and places it at the next sorted position.

- Best, average, and worst time: O(n²).
- Auxiliary space: O(1).
- Standard implementation is generally not stable.
- It performs relatively few swaps.

### Insertion Sort

Insertion sort grows a sorted section one element at a time. Each new element is shifted left until it reaches its correct position.

- Best case: O(n), when the input is already sorted.
- Average case: O(n²).
- Worst case: O(n²).
- Auxiliary space: O(1).
- Stable: yes, in the standard implementation.

Insertion sort is useful for small or nearly sorted arrays.

### Merge Sort

Merge sort follows divide and conquer:
1. Divide the array into two halves.
2. Recursively sort each half.
3. Merge the sorted halves.

Its best, average, and worst time complexity is O(n log n). A typical array implementation needs O(n) auxiliary memory for merging. Merge sort is stable when the merge step preserves the order of equal elements.

### Quick Sort

Quick sort chooses a pivot, partitions elements around it, and recursively sorts the partitions.

- Best and average time: O(n log n).
- Worst time: O(n²), often associated with repeatedly very unbalanced partitions.
- Typical recursion stack: O(log n) for balanced partitions; O(n) in the worst case.
- In-place partitioning is common; standard quick sort is not stable.

Pivot selection and partition strategy affect practical performance.

## 3. Sorting Comparison

| Algorithm | Best | Average | Worst | Typical extra space |
|---|---:|---:|---:|---:|
| Bubble Sort (optimized) | O(n) | O(n²) | O(n²) | O(1) |
| Selection Sort | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion Sort | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) average stack |

The table describes common implementations. Exact space usage and stability can vary with implementation details.

## 4. Recursion

Recursion occurs when a function calls itself to solve a smaller version of the same problem.

Every correct recursive solution needs:
- A base case that stops recursion.
- A recursive case that makes progress toward the base case.

Example: factorial

`factorial(n) = n * factorial(n - 1)`

Base case: `factorial(0) = 1`.

Therefore, `factorial(4) = 4 × 3 × 2 × 1 = 24`.

A recursive function creates call-stack frames. If the recursion depth is n, the call stack may require O(n) space. Recursion is expressive for trees, divide-and-conquer algorithms, and backtracking, but deep recursion can cause stack overflow in environments with limited stack depth.

## 5. Divide and Conquer

Divide and conquer solves a problem by splitting it into smaller subproblems, solving those subproblems, and combining their results.

A typical process is:
1. Divide the original problem.
2. Conquer each smaller problem, often recursively.
3. Combine the partial results.

Merge sort is a classic example. Binary search also repeatedly reduces the problem size, though it continues into only one half.

## 6. Backtracking

Backtracking explores a sequence of choices and reverses a choice when it cannot lead to a valid solution.

General approach:
1. Choose an option.
2. Check whether the partial solution is valid.
3. If valid, continue exploring.
4. Undo the choice.
5. Try another option.

Common applications include N-Queens, Sudoku, generating permutations, subsets, and maze solving.

Backtracking can explore an exponential number of possibilities. Pruning invalid partial solutions early can reduce unnecessary exploration.

## 7. Common Problem-Solving Patterns

### Two Pointers

Maintain two indices, often starting at opposite ends or moving at different speeds. Useful for sorted pair-sum problems, palindrome checks, and in-place array transformations.

### Sliding Window

Maintain a contiguous range and update it incrementally as the range moves. Useful for maximum-sum subarrays of fixed size and substring problems.

### Frequency Counting

Use an array or hash map to count occurrences. Useful for anagrams, duplicates, and character-frequency questions.

### Binary Search on an Answer

When a condition is monotonic (once true, it remains true, or once false, it remains false), binary search can sometimes find the smallest or largest feasible answer.

## 8. How to Choose a Search or Sort

- Use linear search when the data is unsorted or small.
- Use binary search when the data is sorted and random access is efficient.
- Use insertion sort for small or nearly sorted collections.
- Use merge sort when predictable O(n log n) time and stability are important.
- Use quick sort when average practical performance and in-place partitioning are useful, while accounting for its O(n²) worst case.

Before choosing, confirm input constraints, whether the input can be modified, stability requirements, and memory limits.
