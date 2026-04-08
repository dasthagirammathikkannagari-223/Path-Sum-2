class Solution:
    def pathSum(self, root, targetSum):
        result = []
        
        def dfs(node, path, remaining_sum):
            if not node:
                return
            
            # Add current node to path
            path.append(node.val)
            
            # Check if it's a leaf node and sum matches
            if not node.left and not node.right and node.val == remaining_sum:
                result.append(list(path))  # copy path
            
            # Traverse left and right
            dfs(node.left, path, remaining_sum - node.val)
            dfs(node.right, path, remaining_sum - node.val)
            
            # Backtrack
            path.pop()
        
        dfs(root, [], targetSum)
        return result