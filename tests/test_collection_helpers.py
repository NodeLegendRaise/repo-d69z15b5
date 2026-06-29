"""Tests for collection_helpers module."""

from src.utils.collection_helpers import (
    chunk,
    deep_merge,
    find,
    flatten,
    group_by,
    invert_dict,
    partition,
    unique,
)

import pytest


class TestFlatten:
    def test_already_flat(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_nested(self):
        assert flatten([1, [2, 3], [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]

    def test_deeply_nested(self):
        assert flatten([[[1]], [[2]], [[3]]]) == [1, 2, 3]

    def test_empty(self):
        assert flatten([]) == []

    def test_mixed_types(self):
        assert flatten([1, ["a", "b"], [True]]) == [1, "a", "b", True]


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert chunk([1, 2], 5) == [[1, 2]]

    def test_single_element_chunks(self):
        assert chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk([], 3) == []

    def test_invalid_size(self):
        with pytest.raises(ValueError):
            chunk([1, 2], 0)

    def test_negative_size(self):
        with pytest.raises(ValueError):
            chunk([1, 2], -1)


class TestUnique:
    def test_with_duplicates(self):
        assert unique([1, 2, 2, 3, 3, 3]) == [1, 2, 3]

    def test_no_duplicates(self):
        assert unique([1, 2, 3]) == [1, 2, 3]

    def test_preserves_order(self):
        assert unique([3, 1, 2, 1, 3]) == [3, 1, 2]

    def test_empty(self):
        assert unique([]) == []

    def test_strings(self):
        assert unique(["a", "b", "a", "c"]) == ["a", "b", "c"]


class TestGroupBy:
    def test_by_length(self):
        result = group_by(["hi", "hey", "hello", "yo"], len)
        assert result == {2: ["hi", "yo"], 3: ["hey"], 5: ["hello"]}

    def test_by_even_odd(self):
        result = group_by([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert result == {False: [1, 3, 5], True: [2, 4]}

    def test_empty(self):
        assert group_by([], len) == {}

    def test_single_group(self):
        result = group_by([2, 4, 6], lambda x: "even")
        assert result == {"even": [2, 4, 6]}


class TestFind:
    def test_found(self):
        assert find([1, 2, 3, 4], lambda x: x > 2) == 3

    def test_not_found(self):
        assert find([1, 2, 3], lambda x: x > 10) is None

    def test_empty_list(self):
        assert find([], lambda x: True) is None

    def test_first_match(self):
        assert find([5, 10, 15], lambda x: x >= 10) == 10


class TestPartition:
    def test_basic(self):
        evens, odds = partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self):
        trues, falses = partition([2, 4, 6], lambda x: x % 2 == 0)
        assert trues == [2, 4, 6]
        assert falses == []

    def test_all_false(self):
        trues, falses = partition([1, 3, 5], lambda x: x % 2 == 0)
        assert trues == []
        assert falses == [1, 3, 5]

    def test_empty(self):
        trues, falses = partition([], lambda x: True)
        assert trues == []
        assert falses == []


class TestDeepMerge:
    def test_flat_dicts(self):
        assert deep_merge({"a": 1}, {"b": 2}) == {"a": 1, "b": 2}

    def test_override(self):
        assert deep_merge({"a": 1}, {"a": 2}) == {"a": 2}

    def test_nested(self):
        d1 = {"a": {"b": 1, "c": 2}}
        d2 = {"a": {"c": 3, "d": 4}}
        result = deep_merge(d1, d2)
        assert result == {"a": {"b": 1, "c": 3, "d": 4}}

    def test_deep_nesting(self):
        d1 = {"a": {"b": {"c": 1}}}
        d2 = {"a": {"b": {"d": 2}}}
        result = deep_merge(d1, d2)
        assert result == {"a": {"b": {"c": 1, "d": 2}}}

    def test_non_dict_override(self):
        d1 = {"a": {"b": 1}}
        d2 = {"a": "string"}
        result = deep_merge(d1, d2)
        assert result == {"a": "string"}


class TestInvertDict:
    def test_basic(self):
        assert invert_dict({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self):
        assert invert_dict({}) == {}

    def test_string_values(self):
        assert invert_dict({"key": "val"}) == {"val": "key"}
