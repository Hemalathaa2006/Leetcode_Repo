class Solution {
    public int maxCoins(int[] nums) {
        int n = nums.length;
        if (n == 0) return 0;
        
        int[][] dp = new int[n][n];

        for (int l = 1; l <= n; l++) {
            for (int i = 0; i <= n - l; i++) {
                int j = i + l - 1;
                for (int k = i; k <= j; k++) {
                    int left = (i == k) ? 0 : dp[i][k - 1];
                    int right = (j == k) ? 0 : dp[k + 1][j];
                    
                    int leftBoundary = (i == 0) ? 1 : nums[i - 1];
                    int rightBoundary = (j == n - 1) ? 1 : nums[j + 1];
                    
                    int val = leftBoundary * nums[k] * rightBoundary;
                    
                    dp[i][j] = Math.max(dp[i][j], val + left + right);
                }
            }
        }
        
        return dp[0][n - 1];
    }
}
