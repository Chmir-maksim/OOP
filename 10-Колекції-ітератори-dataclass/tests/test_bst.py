"""Тести задачі 10.7."""

from types import GeneratorType

import pytest

from project.task_10_7.bst import BST


def test_insert_search_traverse() -> None:
    """Звичайний випадок."""
    tree = BST([5, 3, 8, 1, 4])
    assert isinstance(iter(tree), GeneratorType)
    assert list(tree) == [1, 3, 4, 5, 8]
    assert 4 in tree and 7 not in tree
    assert (len(tree), tree.height(), tree.min(), tree.max()) == (5, 3, 1, 8)


def test_duplicates_and_degenerate_tree() -> None:
    """Дублікати ігноруються; відсортований ввід дає ланцюжок."""
    tree = BST([1, 2, 3])
    assert tree.insert(2) is False
    assert (len(tree), tree.height()) == (3, 3)


def test_empty_tree() -> None:
    """Порожнє дерево."""
    tree = BST()
    assert (len(tree), tree.height(), list(tree)) == (0, 0, [])
    assert 1 not in tree
    for method in (tree.min, tree.max):
        with pytest.raises(ValueError):
            method()


def test_invalid_values() -> None:
    """Несумісні значення відхиляються."""
    tree = BST([1])
    with pytest.raises(TypeError):
        tree.insert("a")
    with pytest.raises(TypeError):
        BST().insert(None)
    assert "a" not in tree
    assert len(tree) == 1
