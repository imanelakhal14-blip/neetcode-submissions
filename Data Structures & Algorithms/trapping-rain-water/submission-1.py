class Solution:
    def trap(self, height: List[int]) -> int:
        if not height : 
            return 0
        count = 0 
        right_max = [0]*len(height)
        left_max = [0]*len(height)
        l = 1
        r = len(height)-2
        left_max[0]=height[0]
        while l<len(height)-1 : 
            if height[l]>left_max[l-1] :
                left_max[l]=height[l]
            else : 
                left_max[l]=left_max[l-1]
            l+=1
        right_max[len(height)-1]=height[len(height)-1]
        while r>0 : 
            if height[r]>right_max[r+1] :
                right_max[r]=height[r]
            else : 
                right_max[r]=right_max[r+1]
            r-=1
        for i in range(len(height)) : 
            if min(right_max[i],left_max[i])>height[i] :
                count += min(right_max[i],left_max[i]) - height[i]

        return count 