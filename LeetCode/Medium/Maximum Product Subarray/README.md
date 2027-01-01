# Maximum Product Subarray

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Medium |
| **Language** | python |
| **Solved On** | January 1, 2027 |
| **Link** | [View Problem](https://leetcode.com/problems/maximum-product-subarray/) |
| **Runtime** | 13 ms |
| **Memory** | 13 MB |

## Approach

in this we are given an integer array nums. Find the subarray with the largest product, and return the product of the elements present in that subarray.
A subarray is a contiguous non-empty sequence of elements within an array
to solve this we should remmeber some key things in mind:
While iterating from left to right, maintain a running prefix product. If the running product becomes 0, reset it to 1, because the product of any subarray including 0 is 0, and a new subarray can start after it and second thing is 
To account for cases where a negative number at the beginning could be part of the maximum product, also iterate from right to left and track the suffix product.
in this Kadane’s algorithm for max sum does not work directly for max product;
Because multiplication behaves differently with negative numbers and zeros, so we must track the min product as well.
and also we track both max and min products, because , A negative number can flip the sign, turning a small negative product into a large positive one.

A FOLLOW UP QUESTION FROM THE INTERVIEWER CAN BE ASKED AS ;
How would you modify this to return the actual subarray instead of just the product?
Track start and end indices whenever max_prod is updated.

## Problem Description

<p>Given an integer array <code>nums</code>, find a <span data-keyword="subarray-nonempty" class=" cursor-pointer relative text-dark-blue-s text-sm"><button type="button" aria-haspopup="dialog" aria-expanded="false" aria-controls="radix-_r_dp_" data-state="closed" class="">subarray</button></span> that has the largest product, and return <em>the product</em>.</p>

<p>The test cases are generated so that the answer will fit in a <strong>32-bit</strong> integer.</p>

<p><strong>Note</strong> that the product of an array with a single element is the value of that element.</p>

<p>&nbsp;</p>
<p><strong class="example">​​​​​​​Example 1:</strong></p>

<pre><strong>Input:</strong><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span> nums = [2,3,-2,4]
<strong>Output:</strong> 6
<strong>Explanation:</strong> [2,3] has the largest product 6.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> nums = [-2,0,-1]
<strong>Output:</strong> 0
<strong>Explanation:</strong> The result cannot be 2, because [-2,-1] is not a subarray.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 2 * 10<sup>4</sup></code></li>
	<li><code>-10 &lt;= nums[i] &lt;= 10</code></li>
	<li>The product of any subarray of <code>nums</code> is <strong>guaranteed</strong> to fit in a <strong>32-bit</strong> integer.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: Unofficial solution intuitive explanations O(n) two different approaches
**Author**: [@kchow23](https://leetcode.com/kchow23/)
**Upvotes**: 129 👍
**Link**: [View Original Post](https://leetcode.com/problems/maximum-product-subarray/solutions/490459/)

---

Let\'s summarize this question into our own words: given an array of integers (negative, zeros, positive inclusive), what is the maximum consecutive subarray? What starting point and ending point within the array has the largest product sum?

Thinking about simplifying the problem is helpful: specifically think about the easier version of the problem, maximum sum subarray that is solved with kadane\'s algorithm.

**Approach #1 Brute Force**
We try every possible starting and ending point pair within the array, done easily with two for loops.

Complexity
Time: O(n^2)
Space: O(1)

There are two approaches to the optimal solution, and they are slightly different. Instead of summing up elements, we multiply. Think about the properties of multiplication - any multiplication with a positive number will increase our max, anything by zero will zero us out, and multiplication by an EVEN amount of negative numbers will increase us also. 

Recall kadane\'s algorithm - in our one pass, we either extend our subarray to end at the nth item, or we start over at n.

**Approach #2 Kadane\'s algorithm** (Dynamic programming) track both max and mins

```
def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        prev_max = nums[0] # max from previous iteration
        prev_min = nums[0] # min from previous iteration
        max_to_n = nums[0] # max this iteration
        min_to_n = nums[0] # min this iteration
        ans = nums[0]
        
        for i in nums[1:]
			# use previous max/min*current i or restart from i. The absolute value of the min could be larger so we store it.
			max_to_n = max(max(prev_max*i, prev_min*i), i)
            min_to_n = min(min(prev_max*i, prev_min*i), i)
            prev_max = max_to_n
            prev_min = min_to_n
            ans = max(ans, max_to_n)
        return ans
```
The key intuition here is that when we can come upon a negative number, our current max can suddenly becomes a min but is still a max by absolute value. Following the next negative number, our min can become a max again. Therefore keeping track of min is useful.



Complexity
Time: O(n)
Space: O(1)

**Approach #3 Ad hoc** Linear algorithm without DP

```
def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        ans = nums[0]
        current = 1
		# left to right pass. Captures all potential subarrays containing first odd n negative numbers
        for i in nums:
            current*=i
            ans = max(ans, current)
			# zero is a delimiter, restart at 1. This is optimal since zero multiplied on is still zero.
            if current == 0:
                current = 1
        current = 1
		# right to left pass capturing all potential subarrays containing last odd n negative numbers
        for i in reversed(nums):
            current*=i
            ans = max(ans, current)
            if current == 0:
                current = 1
        return ans
```

As we described above, positive numbers don\'t matter, we always \'take\' them and continue on and don\'t consider starting on them. Any array of positive, zero, and negative numbers can be thought of as zeros and negative numbers. Our answer will include an even number of negatives.

For example, [-3 -1, -10]. We can either take [-3, -1] or [-1, -10]. The former gives us 10 which is the maximum.

The positives don\'t exactly matter. [-3, 5, -3, 5, -10]. The max answer is different, but we could compress this array with positives into [-3, -1, -10] and assume we take/include positive numbers in between and skip onto the next negative number.

The zeros matter because they act like delimiters. Zero times anything = zero. You can think of this algorithm as splitting one array into subarrays delimited by zero, and picking the best even number of negatives. When you reach a zero, you need to restart. Imagine now you have an array with no zeros. If you have 3 negative numbers, pick the first two or the last two. If you have 5 negative numbers, the first four or the last four.

The elegant way to implement this is two passes - one from the left and one from the right. On the left pass, your cumulative multiply and check against your running max. This guarantees checking the first 3 or 5 or first n odd number of negative numbers. But the better answer could be [-1, -10] rather than [-3, -1]. If we pass from right to left, or traverse our array in reverse, we guarantee we also consider the last n odd number of negative numbers.

How do we deal with the zeros? When we hit a zero, we set our current local max back to 1. 

Complexity
Time: O(n)
Space: O(1)


Any feedback on these explanations is welcome.






</details>
