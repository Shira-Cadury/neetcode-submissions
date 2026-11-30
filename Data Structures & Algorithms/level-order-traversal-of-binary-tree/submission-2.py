# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = deque([root])
        res = []  

        while queue:
            level_size = len(queue)
            level_vals = []
            for _ in range(level_size):
                prev = queue.popleft()
                level_vals.append(prev.val) 
                if prev.left:
                    queue.append(prev.left)
                if prev.right:
                    queue.append(prev.right)   
            res.append(level_vals)
        return res             
        