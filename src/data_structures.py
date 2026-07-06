"""Custom data structure implementations."""

from typing import Any, Optional, List


class Stack:
    """A stack (LIFO) data structure."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> Any:
        """Pop the top item from the stack."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)


class Queue:
    """A queue (FIFO) data structure."""

    def __init__(self) -> None:
        self._items: List[Any] = []

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)


class LinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, value: Any, next_node: Optional["LinkedListNode"] = None):
        self.value = value
        self.next = next_node


class LinkedList:
    """A singly linked list."""

    def __init__(self) -> None:
        self._head: Optional[LinkedListNode] = None
        self._size: int = 0

    def prepend(self, value: Any) -> None:
        """Add a value to the front of the list."""
        self._head = LinkedListNode(value, self._head)
        self._size += 1

    def append(self, value: Any) -> None:
        """Add a value to the end of the list."""
        new_node = LinkedListNode(value)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def remove(self, value: Any) -> bool:
        """Remove the first occurrence of value. Returns True if found."""
        if self._head is None:
            return False
        if self._head.value == value:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, value: Any) -> bool:
        """Check if a value exists in the list."""
        current = self._head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def to_list(self) -> List[Any]:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def size(self) -> int:
        """Return the number of elements in the list."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0
