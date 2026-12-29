# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        def merge_two_lists(list1, list2):
            
            dummy = ListNode()
            current = dummy

            while list1 and list2:

                if list1.val < list2.val:
                    current.next = list1
                    list1 = list1.next
                else:
                    current.next = list2
                    list2 = list2.next

                current = current.next
            
            if list1:
                current.next = list1
            else:
                current.next = list2
            
            return dummy.next

        while len(lists) > 1:

            i = 0
            j = len(lists) - 1
            new_list = []

            while i < j:

                merged_list_head = merge_two_lists(lists[i], lists[j])
                new_list.append(merged_list_head)

                i += 1
                j -= 1
            
            if i == j:
                new_list.append(lists[i])
            
            lists = new_list
        
        if not lists:
            return None
        
        return lists[0]