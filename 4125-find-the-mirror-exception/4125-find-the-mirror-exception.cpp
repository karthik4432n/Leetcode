class Solution {
public:
    int findMirrorException(vector<int>& nums) {
        unordered_map<int,int>m;
        for(int i:nums){
            m[i]++;
        }
        for(int i = 0;i<nums.size();i++){
            int ans= 0;
            int val = nums[i];
            while(nums[i]){
                int rem = nums[i]%10;
                ans = ans*10 + rem;
                nums[i]/= 10;
                cout << ans << endl;
            }
            if(m.find(ans) == m.end()) return val;
        }
        return -1;
    }
};