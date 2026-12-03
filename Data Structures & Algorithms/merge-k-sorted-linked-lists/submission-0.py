import heapq

class Solution:
    def mergeKLists(self, lists):
        min_heap = []

        # Add the first node of each linked list
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(min_heap, (node.val, i, node))

        dummy = ListNode(0)
        current = dummy

        while min_heap:

            # Get the smallest node
            value, i, node = heapq.heappop(min_heap)

            # Add it to the merged list
            current.next = node
            current = current.next

            # Add the next node from the same list
            if node.next:
                heapq.heappush(
                    min_heap,
                    (node.next.val, i, node.next)
                )

        return dummy.next
        