# Maximum Subarray

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Medium |
| **Language** | python |
| **Solved On** | January 1, 2027 |
| **Link** | [View Problem](https://leetcode.com/problems/maximum-subarray/) |
| **Runtime** | 25 ms |
| **Memory** | 21.9 MB |

## Approach

so in this i started with two keywords , global max and current max where global max stores the maximum sum seen so for and cmax tracks the current maximum , one thing to make sure that current max would always be smaller or equal to global max . second key thing to remmember , if adding a value ,makes the current sum negative then the new current max will be started from the next element , whereas the global max will not be changed. THIS IS KNOWN AS KADANE'S ALGORITHM

FUN FACT 1 :
Kadane’s algorithm is used to detect the strongest contiguous gain or loss streak in financial time series and other sequential measurements.

FUN FACT 2 :
The maximum-subarray problem also appears in image processing, where contiguous pixel regions can reveal areas with unusually strong signals.


A MODIFIED QUESTION TO THIS CAN BE GENERATED AS ;
1. HOW WOULD YOU GENERALISE THIS TO FIND THE LARGEST SUBARRAY SUM FOR 2D ARRAYS(MATRICES).
2.HOW WOULD THIS APPROACH BE MODIFIED SUCH THAT TO RETURN THE ACTUAL SUBARRAY 

## Problem Description

<p>Given an integer array <code>nums</code>, find the <span data-keyword="subarray-nonempty" class=" cursor-pointer relative text-dark-blue-s text-sm"><button type="button" aria-haspopup="dialog" aria-expanded="false" aria-controls="radix-_r_10_" data-state="closed" class="">subarray</button></span> with the largest sum, and return <em>its sum</em>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> nums = [-2,1,-3,4,-1,2,1,-5,4]
<strong>Output:</strong> 6
<strong>Explanation:</strong> The subarray [4,-1,2,1] has the largest sum 6.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> nums = [1]
<strong>Output:</strong> 1
<strong>Explanation:</strong> The subarray [1] has the largest sum 1.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre><strong>Input:</strong> nums = [5,4,-1,7,8]
<strong>Output:</strong> 23
<strong>Explanation:</strong> The subarray [5,4,-1,7,8] has the largest sum 23.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>4</sup> &lt;= nums[i] &lt;= 10<sup>4</sup></code></li>
</ul>

<p>&nbsp;</p>
<p><strong>Follow up:</strong> If you have figured out the <code>O(n)</code> solution, try coding another solution using the <strong>divide and conquer</strong> approach, which is more subtle.</p>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: A Python solution
**Author**: [@Google](https://leetcode.com/Google/)
**Upvotes**: 388 👍
**Link**: [View Original Post](https://leetcode.com/problems/maximum-subarray/solutions/20194/)

---

    class Solution:
        # @param A, a list of integers
        # @return an integer
        # 6:57
        def maxSubArray(self, A):
            if not A:
                return 0
    
            curSum = maxSum = A[0]
            for num in A[1:]:
                curSum = max(num, curSum + num)
                maxSum = max(maxSum, curSum)
    
            return maxSum

</details>
