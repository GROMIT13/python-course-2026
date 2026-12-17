from randomqueue import RandomQueue
import pytest

class TestRandomQueue:
    def test_is_empty(self):
        rq = RandomQueue(size=3)
        assert rq.is_empty() == True
        
        rq.insert(2)
        assert rq.is_empty() == False

        rq.remove()
        assert rq.is_empty() == True

    def test_is_full(self):
        rq = RandomQueue(size=3)
        assert rq.is_full() == False
        rq.insert(1)
        assert rq.is_full() == False
        rq.insert(2)
        assert rq.is_full() == False
        rq.insert(3)
        assert rq.is_full() == True
        rq.remove()
        assert rq.is_full() == False

    def clear_test(self):
        rq = RandomQueue(size=5)
        rq.insert(1)
        rq.insert(2)
        rq.insert(3)
        rq.clear()
        assert rq.size == 0
        assert rq.items == [ None, None, None, None, None ]

    def test_remove_raise_err(self):
        rq = RandomQueue(size=4)
        pytest.raises(IndexError, lambda: rq.remove())
       
    def test_insert_raise_err(self):
        rq = RandomQueue(size=4)
        rq.insert(1)
        rq.insert(2)
        rq.insert(3)
        rq.insert(4)
        pytest.raises(ValueError, lambda: rq.insert(5))

    def test_init_raise_err(self):
        pytest.raises(ValueError, lambda: RandomQueue(size=0))

    def test_insert(self):
        rq = RandomQueue(size=3)
        assert rq.items == [ None, None, None ]
        rq.insert(1)
        assert rq.items == [ 1, None, None ]
        rq.insert(2)
        assert rq.items == [ 1, 2, None ]
        rq.insert(3)
        assert rq.items == [ 1, 2, 3 ]

    def test_remove(self):
        rq = RandomQueue(size=3)
        rq.insert(1)
        rq.insert(2)
        rq.insert(3)
        removed_list = []
        removed = rq.remove()
        removed_list.append(removed)
        assert removed in [1,2,3]
        assert removed not in rq.items
        removed_list.append(rq.remove())
        removed_list.append(rq.remove())
        assert sorted(removed_list) == [1,2,3]
        assert rq.is_empty() == True

