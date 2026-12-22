import random

from merge_sort_impl import count_inversions, merge_sort


def _brute_force_inversions(items):
    n = len(items)
    return sum(1 for i in range(n) for j in range(i + 1, n) if items[i] > items[j])


class TestMergeSortBasics:
    def test_a_simple_unsorted_list(self):
        assert merge_sort([5, 2, 4, 1, 3]) == [1, 2, 3, 4, 5]

    def test_an_empty_list(self):
        assert merge_sort([]) == []

    def test_a_single_element(self):
        assert merge_sort([1]) == [1]

    def test_an_already_sorted_list(self):
        assert merge_sort([1, 2, 3]) == [1, 2, 3]

    def test_it_does_not_mutate_the_input(self):
        original = [3, 1, 2]
        merge_sort(original)
        assert original == [3, 1, 2]

    def test_a_key_function_sorts_by_a_derived_value(self):
        words = ["banana", "fig", "kiwi"]
        assert merge_sort(words, key=len) == ["fig", "kiwi", "banana"]


class TestStability:
    def test_equal_keys_keep_their_original_relative_order(self):
        data = [(1, "a"), (0, "b"), (1, "c"), (0, "d")]
        result = merge_sort(data, key=lambda pair: pair[0])
        assert result == [(0, "b"), (0, "d"), (1, "a"), (1, "c")]


class TestCountInversions:
    def test_a_known_inversion_count(self):
        assert count_inversions([2, 4, 1, 3, 5]) == 3

    def test_a_sorted_list_has_no_inversions(self):
        assert count_inversions([1, 2, 3]) == 0

    def test_a_fully_reversed_list_has_the_maximum_possible_inversions(self):
        assert count_inversions([3, 2, 1]) == 3


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_sort_correctly(self):
        rng = random.Random(1)
        for _ in range(200):
            arr = [rng.randint(-10, 10) for _ in range(rng.randint(0, 20))]
            assert merge_sort(arr) == sorted(arr)

    def test_inversion_counts_match_a_brute_force_pairwise_scan(self):
        """count_inversions reuses the merge step itself (counting
        how many left-half elements a right-half element jumps
        ahead of) rather than a separate pass - this confirms that
        reuse is exact, checked against literally examining every
        pair."""
        rng = random.Random(2)
        for _ in range(200):
            arr = [rng.randint(-10, 10) for _ in range(rng.randint(0, 20))]
            assert count_inversions(arr) == _brute_force_inversions(arr)
