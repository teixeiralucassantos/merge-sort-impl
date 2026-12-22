# merge-sort-impl

Merge sort, built entirely from scratch via divide and conquer:
splits the input in half recursively down to single elements, then
merges adjacent sorted halves back together, for guaranteed
O(n log n) time regardless of input (unlike quicksort's O(n^2)
worst case).

## Decisions worth knowing

- **The merge step is stable by using `<=` rather than `<`** when
  comparing the two halves' current elements: on a tie, the left
  half's element - which always held the earlier-indexed elements
  before the split - is taken first. This preserves equal
  elements' original relative order, which matters whenever a
  caller sorts by one key (score) while implicitly relying on
  order by another (submission time, insertion order).
- **`count_inversions` reuses the merge step itself** rather than
  a separate O(n^2) pass: whenever an element from the right half
  is taken before the left half is exhausted, it is smaller than
  every one of the left half's remaining elements, each
  contributing one inversion - so the count falls out of the
  existing O(n log n) merge for free.
- **`merge_sort` returns a new list and never mutates its input**,
  matching the behavior of Python's own `sorted()` (as opposed to
  `list.sort()`, which sorts in place).

## Usage

```python
from merge_sort_impl import merge_sort, count_inversions

merge_sort([5, 2, 4, 1, 3])                  # [1, 2, 3, 4, 5]
merge_sort(words, key=len)                    # sort by a derived value
count_inversions([2, 4, 1, 3, 5])             # 3
```

## Tests

`pytest` (12 tests) plus an end-to-end demo: a leaderboard-ranking
scenario demonstrating stability (ties broken by submission
order), an inversion-counting scenario, and 300 random lists
matched against Python's built-in `sorted()` and a brute-force
pairwise inversion scan.

- `test_equal_keys_keep_their_original_relative_order` is the
  most distinctive check here - confirming the `<=` comparison
  choice in the merge step actually delivers the stability
  guarantee merge sort is known for.
- `test_inversion_counts_match_a_brute_force_pairwise_scan`
  confirms the merge-step reuse for counting inversions is exact,
  not an approximation.

## Known limitations

- This implementation is not in-place; each recursive call
  allocates new sub-lists via slicing, so it uses O(n) auxiliary
  space (as merge sort generally does) rather than sorting within
  the original list's memory.
