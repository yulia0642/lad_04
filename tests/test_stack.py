import pytest

from algorithms.stack import Stack


def test_empty_stack():	# Длина равна 0, логическое значение — False
    stack = Stack()
    assert len(stack) == 0
    assert bool(stack) == False


def test_stack_push():	# После добавления двух элементов длина равна 2, вершина содержит последний элемент
    stack = Stack()
    stack.push([1, 2])
    stack.push(3)
    assert len(stack) == 2
    assert stack.peek() == 3


def test_stack_lifo():	# Добавляем 10, 20, 30; извлекаем 30, 20, 10
    stack = Stack()
    stack.push([10, 20])
    stack.push(30)
    stack.push("40")
    assert stack.pop() == "40"
    assert stack.pop() == 30
    assert stack.pop() == [10, 20]


def test_peek_no_mutation():	# Просмотр вершины не изменяет длину стека
    stack = Stack()
    stack.push([10, 30])
    stack.push([20, 40])
    len_before_peek = len(stack)
    assert stack.peek() == [20, 40]
    len_after_peek = len(stack)
    assert len_before_peek == len_after_peek


def test_pop_empty():	# Возникает IndexError
    stack = Stack()
    with pytest.raises(IndexError):
        stack.pop()


def test_peek_empty():	# Возникает IndexError
    stack = Stack()
    with pytest.raises(IndexError):
        stack.peek()


def test_independent_stacks():	# Два объекта стека хранят независимые данные
    stack1 = Stack()
    stack2 = Stack()
    stack1.push(50)
    assert len(stack1) == 1
    assert len(stack2) == 0


def test_stack_bool():	# После добавления даже числа 0 стек становится логически истинным, после извлечения — ложным
    stack = Stack()
    stack.push([])
    assert bool(stack) 
    stack.pop() 
    assert not bool(stack) 


def test_stack_size_invariant():
    stack = Stack()
    expected_size = 0

    assert len(stack) == expected_size

    for item in [10, 20, 30, 40, 50]:
        stack.push(item)
        expected_size += 1
        assert len(stack) == expected_size

    for _ in range(5):
        stack.pop()
        expected_size -= 1
        assert len(stack) == expected_size

    assert len(stack) == 0