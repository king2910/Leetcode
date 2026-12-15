class Solution {
    public int[] twoSum(int[] nums, int target) {
        int x;
        for (int i=0; i<nums.length; i++){
            x=target-nums[i];
            for(int j=i+1; j<nums.length;j++){
                if (nums[j]==x){
                    return new int[] {i,j};
                }
            }
        }
        return new int[] {};
    }
}