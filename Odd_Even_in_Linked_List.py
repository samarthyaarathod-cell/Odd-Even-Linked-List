# Complete Python Program for Odd-Even Linked List

# Definition for singly-linked list node
class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None


class Solution:
    def oddEvenList(self, head):

        # If list is empty
        if not head:
            return head

        # Initialize odd and even pointers
        odd = head
        even = head.next
        evenHead = even

        # Rearrange nodes
        while even and even.next:
            odd.next = even.next
            odd = odd.next

            even.next = odd.next
            even = even.next

        # Connect odd list with even list
        odd.next = evenHead

        return head


# Function to create linked list
def createLinkedList(arr):
    if not arr:
        return None

    head = ListNode(arr[0])
    current = head

    for value in arr[1:]:
        current.next = ListNode(value)
        current = current.next

    return head


# Function to print linked list
def printLinkedList(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    print(result)


# ---------------- MAIN PROGRAM ----------------

# Example 1
arr1 = [1, 2, 3, 4, 5]

head1 = createLinkedList(arr1)

solution = Solution()
newHead1 = solution.oddEvenList(head1)

print("Output for Example 1:")
printLinkedList(newHead1)


# Example 2
arr2 = [2, 1, 3, 5, 6, 4, 7]

head2 = createLinkedList(arr2)

newHead2 = solution.oddEvenList(head2)

print("Output for Example 2:")
printLinkedList(newHead2)