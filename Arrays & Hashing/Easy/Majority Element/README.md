# Majority Element

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | January 1, 2027 |
| **Link** | [View Problem](https://leetcode.com/problems/majority-element/) |
| **Runtime** | 22 ms |
| **Memory** | 14.7 MB |

## Approach

so in this we have to find the element which is repeated for MORE THAN n/2 times . so in this i used boyer - moree algo , in which we basically keep a count variable while iterating, Increase count when encountering the same candidate. Decrease count when encountering a different number. If count == 0, change candidate. The final candidate will be the majority element. other than this we have a decent approach that is optimal with time but takes extra space then brute force , which is using a hashmap , in that the time complexity can be maximum of order of nlogn in addition to order of n . 

FUN FACT 1:
Strict-majority rules are used in elections and organizational voting: receiving more than half the votes distinguishes a winner from a mere plurality leader.

FUN FACT 2:
Distributed systems often use majority quorums so a decision is supported by more than half of participating replicas, allowing overlapping quorums to share agreement.

A MODIFIED VERSION OF THIS COULD BE APPEAR AS :
How would you modify this to find all elements appearing more than n/3 times?
Boyer-Moore extended approach: Use two candidates instead of one. Each valid candidate must appear more than n/3 times.
Can this problem be solved using bitwise operations?
Yes, count each bit position and reconstruct the majority element.

## Problem Description

<p>Given an array <code>nums</code> of size <code>n</code>, return <em>the majority element</em>.</p>

<p>The majority element is the element that appears more than <code>⌊n / 2⌋</code> times. You may assume that the majority element always exists in the array.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>
<pre><strong>Input:</strong> nums = [3,2,3]
<strong>Output:</strong> 3
</pre><p><strong class="example">Example 2:</strong></p>
<pre><strong>Input:</strong> nums = [2,2,1,1,1,2,2]
<strong>Output:</strong> 2
</pre>
<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>n == nums.length</code></li>
	<li><code>1 &lt;= n &lt;= 5 * 10<sup>4</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code></li>
	<li>The input is generated such that a majority element will exist in the array.</li>
</ul>

<p>&nbsp;</p>
<strong>Follow-up:</strong> Could you solve the problem in linear time and in <code>O(1)</code> space?

##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: Python different solutions
**Author**: [@OldCodingFarmer](https://leetcode.com/OldCodingFarmer/)
**Upvotes**: 273 👍
**Link**: [View Original Post](https://leetcode.com/problems/majority-element/solutions/51712/)

---

```
class Solution(object):
    def majorityElement1(self, nums):
        nums.sort()
        return nums[len(nums)//2]
    
    def majorityElement2(self, nums):
        m = {}
        for n in nums:
            m[n] = m.get(n, 0) + 1
            if m[n] > len(nums)//2:
                return n
            
    def majorityElement(self, nums):
        candidate, count = nums[0], 0
        for num in nums:
            if num == candidate:
                count += 1
            elif count == 0:
                candidate, count = num, 1
            else:
                count -= 1
        return candidate
```

</details>
