from stack import Stack
import pytest

class TestStack:
    def test_is_empty(self):
        s = Stack(size=3)
        assert s.is_empty() == True
        
        s.push(2)
        assert s.is_empty() == False

        s.pop()
        assert s.is_empty() == True

    def test_is_full(self):
        s = Stack(size=3)
        assert s.is_full() == False
        s.push(1)
        assert s.is_full() == False
        s.push(2)
        assert s.is_full() == False
        s.push(3)
        assert s.is_full() == True
        s.pop()
        assert s.is_full() == False

    def test_pop_raise_err(self):
        s = Stack(size=4)
        pytest.raises(IndexError, lambda: s.pop())
       
    def test_push_raise_err(self):
        s = Stack(size=4)
        s.push(1)
        s.push(2)
        s.push(3)
        s.push(4)
        pytest.raises(ValueError, lambda: s.push(5))

    def test_init_raise_err(self):
        pytest.raises(ValueError, lambda: Stack(size=0))

    def test_push(self):
        s = Stack(size=3)
        assert s.items == [ None, None, None ]
        s.push(1)
        assert s.items == [ 1, None, None ]
        s.push(2)
        assert s.items == [ 1, 2, None ]
        s.push(3)
        assert s.items == [ 1, 2, 3 ]
        s.pop()
        assert s.items == [ 1, 2, None ]
        s.pop()
        assert s.items == [ 1, None, None ]
        s.pop()
        assert s.items == [ None, None, None ]

    def test_pop(self):
        s = Stack(size=3)
        s.push(1)
        s.push(2)
        s.push(3)
        assert s.pop() == 3
        assert s.pop() == 2
        assert s.pop() == 1
        s.push(4)
        assert s.pop() == 4
        
