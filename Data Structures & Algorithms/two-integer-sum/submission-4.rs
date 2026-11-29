impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        if nums.len() == 2 {
            return [0,1].to_vec();
        }
        
        for (i, val1) in nums.iter().enumerate() {
            for (j, val2) in nums.iter().enumerate() {
                if i == j {
                    continue;
                }
                if val1 + val2 == target {
                    return vec![i as i32, j as i32];
                }
            }
        }
        return vec![1, 2];

    }
}
