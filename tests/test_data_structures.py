"""Comprehensive tests for data_structures module."""

import pytest

from src.data_structures import Stack, Queue, LinkedList


class TestStack:
    def test_push_and_pop(self):
        s = Stack()
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1

    def test_peek(self):
        s = Stack()
        s.push("a")
        s.push("b")
        assert s.peek() == "b"
        assert s.size() == 2

    def test_is_empty(self):
        s = Stack()
        assert s.is_empty() is True
        s.push(1)
        assert s.is_empty() is False
        s.pop()
        assert s.is_empty() is True

    def test_size(self):
        s = Stack()
        assert s.size() == 0
        s.push(1)
        s.push(2)
        assert s.size() == 2

    def test_pop_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Pop from empty stack"):
            s.pop()

    def test_peek_empty_raises(self):
        s = Stack()
        with pytest.raises(IndexError, match="Peek at empty stack"):
            s.peek()


class TestQueue:
    def test_enqueue_and_dequeue(self):
        q = Queue()
        q.enqueue(1)
        q.enqueue(2)
        q.enqueue(3)
        assert q.dequeue() == 1
        assert q.dequeue() == 2
        assert q.dequeue() == 3

    def test_front(self):
        q = Queue()
        q.enqueue("x")
        q.enqueue("y")
        assert q.front() == "x"
        assert q.size() == 2

    def test_is_empty(self):
        q = Queue()
        assert q.is_empty() is True
        q.enqueue(1)
        assert q.is_empty() is False
        q.dequeue()
        assert q.is_empty() is True

    def test_size(self):
        q = Queue()
        assert q.size() == 0
        q.enqueue("a")
        q.enqueue("b")
        q.enqueue("c")
        assert q.size() == 3

    def test_dequeue_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Dequeue from empty queue"):
            q.dequeue()

    def test_front_empty_raises(self):
        q = Queue()
        with pytest.raises(IndexError, match="Front of empty queue"):
            q.front()


class TestLinkedList:
    def test_prepend(self):
        ll = LinkedList()
        ll.prepend(3)
        ll.prepend(2)
        ll.prepend(1)
        assert ll.to_list() == [1, 2, 3]

    def test_append(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.to_list() == [1, 2, 3]

    def test_append_to_empty(self):
        ll = LinkedList()
        ll.append(42)
        assert ll.to_list() == [42]

    def test_remove_head(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(1) is True
        assert ll.to_list() == [2, 3]

    def test_remove_middle(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(2) is True
        assert ll.to_list() == [1, 3]

    def test_remove_tail(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        ll.append(3)
        assert ll.remove(3) is True
        assert ll.to_list() == [1, 2]

    def test_remove_nonexistent(self):
        ll = LinkedList()
        ll.append(1)
        ll.append(2)
        assert ll.remove(99) is False
        assert ll.to_list() == [1, 2]

    def test_remove_from_empty(self):
        ll = LinkedList()
        assert ll.remove(1) is False

    def test_find(self):
        ll = LinkedList()
        ll.append(10)
        ll.append(20)
        ll.append(30)
        assert ll.find(20) is True
        assert ll.find(99) is False

    def test_find_empty(self):
        ll = LinkedList()
        assert ll.find(1) is False

    def test_size(self):
        ll = LinkedList()
        assert ll.size() == 0
        ll.append(1)
        ll.append(2)
        assert ll.size() == 2
        ll.remove(1)
        assert ll.size() == 1

    def test_is_empty(self):
        ll = LinkedList()
        assert ll.is_empty() is True
        ll.append(1)
        assert ll.is_empty() is False

    def test_to_list_empty(self):
        ll = LinkedList()
        assert ll.to_list() == []
