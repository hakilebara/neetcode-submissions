class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        
        for (int n : nums) {
            int acc = 0;
            for (int m : nums) {
                if (n == m)
                    ++acc;
            }
            if (acc > 1)
                return true;
        }
        return false;
    }
};