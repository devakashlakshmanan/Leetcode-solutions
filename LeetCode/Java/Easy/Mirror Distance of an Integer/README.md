# 📝 Mirror Distance of an Integer (LeetCode)

🔗 [Problem Link](https://leetcode.com/problems/mirror-distance-of-an-integer/?__cf_chl_rt_tk=CgnJIvhIJknLc7OJ6RxS0TRHbBhASRi3Cn2k9kf9oRDgl0gvB9xmfuTkxz2JVpN3NZkPjqUAcqrVi_t0N3MczzyWjUCWYYiznWxCjsgKvhYq-pe-G5zHEquCEwSgm9xpU082l92IoQAdzgljP13I-4dTiFzvzGI)

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-brightgreen) ![Language](https://img.shields.io/badge/Language-Java-blue)

### 💡 Tags
No tags found

### 🚀 Performance
- **Runtime:** N/A
- **Memory:** N/A

---

### 📜 Problem Description

You are given an integer  `n` .

Define its  **mirror distance**  as:  `abs(n - reverse(n))` ​​​​​​​ where  `reverse(n)`  is the integer formed by reversing the digits of  `n` .

Return an integer denoting the mirror distance of  `n` ​​​​​​​.

`abs(x)`  denotes the absolute value of  `x` .

OriginalJava **Example 1:**

**Input:**  n = 25

**Output:**  27

**Explanation:**

	
- `reverse(25) = 52` .
	
- Thus, the answer is  `abs(25 - 52) = 27` .

**Example 2:**

**Input:**  n = 10

**Output:**  9

**Explanation:**

	
- `reverse(10) = 01`  which is 1.
	
- Thus, the answer is  `abs(10 - 1) = 9` .

**Example 3:**

**Input:**  n = 7

**Output:**  0

**Explanation:**

	
- `reverse(7) = 7` .
	
- Thus, the answer is  `abs(7 - 7) = 0` .

**Constraints:**

	
- `1 <= n <= 109`