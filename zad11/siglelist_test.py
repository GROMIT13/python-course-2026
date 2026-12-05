from node import Node
from siglelist import SingleList
import pytest


class TestSingleList:
    def test_remove_tail(self):
        link_list = SingleList()
        link_list.insert_tail(Node(1))
        link_list.insert_tail(Node(2))
        link_list.insert_tail(Node(3))
        assert link_list.remove_tail() == Node(3)
        assert link_list.count() == 2
        assert link_list.remove_tail() == Node(2)
        assert link_list.count() == 1
        assert link_list.remove_tail() == Node(1)
        assert link_list.count() == 0
        pytest.raises(ValueError, lambda: link_list.remove_tail())

    def test_join(self):
        empty_link_list_1 = SingleList()
        empty_link_list_2 = SingleList()
        empty_link_list_1.join(empty_link_list_2)
        assert empty_link_list_1.is_empty()
        assert empty_link_list_2.is_empty()

        empty_link_list = SingleList()
        link_list = SingleList()
        link_list.insert_tail(Node(1))
        link_list.insert_tail(Node(2))
        link_list.join(empty_link_list)
        assert link_list.to_array() == [1, 2]

        empty_link_list = SingleList()
        link_list = SingleList()
        link_list.insert_tail(Node(1))
        link_list.insert_tail(Node(2))
        empty_link_list.join(link_list)
        assert empty_link_list.to_array() == [1, 2]
        assert link_list.is_empty() == True

        link_list_1 = SingleList()
        link_list_1.insert_tail(Node(1))
        link_list_1.insert_tail(Node(2))
        link_list_2 = SingleList()
        link_list_2.insert_tail(Node(3))
        link_list_2.insert_tail(Node(4))
        link_list_1.join(link_list_2)
        assert link_list_1.length == 4
        assert link_list_1.tail.data == 4
        assert link_list_1.head.data == 1
        assert link_list_1.to_array() == [1, 2, 3, 4]
        assert link_list_2.is_empty() == True

        link_list = SingleList()
        link_list.insert_tail(Node(1))
        link_list.insert_tail(Node(2))
        link_list.join(link_list)
        assert link_list.to_array() == [1, 2]

    def test_clear(self):
        link_list = SingleList()
        link_list.insert_tail(Node(1))
        link_list.insert_tail(Node(2))
        link_list.clear()
        assert link_list.is_empty() == True
        assert link_list.head is None
        assert link_list.tail is None
        assert link_list.length == 0
