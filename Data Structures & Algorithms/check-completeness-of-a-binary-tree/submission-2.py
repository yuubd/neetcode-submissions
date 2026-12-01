# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: Optional[TreeNode]) -> bool:
        seenNone = False
        curlv = deque([root])
        while curlv:
            nextlv = deque()
            while curlv:
                curNode = curlv.popleft()
                if curNode:
                    if seenNone: # if this is true there is a none in between nodes
                        return False 
                    nextlv.append(curNode.left)
                    nextlv.append(curNode.right)
                else:
                    seenNone = True
                    
            curlv = nextlv
    
        return True




        '''
        do bfs
        if at each lv, fill the next level if the nextlv is not filled 
        '''
        if root == None: return True

        inorder = []
        curlv = deque([root])
        while curlv:
            nextlv = deque()
            while curlv:
                curNode = curlv.popleft()
                inorder.append(curNode)

                if curNode == None:
                    continue

                nextlv.append(curNode.left)
                nextlv.append(curNode.right)
            
            curlv = nextlv
        
        for i in range(len(inorder)-1, -1, -1):
            if inorder[i] == None:
                inorder.pop()
            else:
                break

        for n in inorder:
            if n == None:
                return False
        
        return True