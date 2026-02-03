#you are given an array of integers and you have to reverse the given array.
#input=[1,4,3,2,6,5]
class solution:
    def reverse_array(self, arr):
        start = 0
        end = len(arr) - 1
        
        while start < end:
            # Swap the elements
            arr[start], arr[end] = arr[end], arr[start]
            # Move towards middle
            start += 1
            end -= 1
        return arr
# Example usage:
input_array = [1, 4, 3, 2, 6, 5]
sol = solution()                                                    
reversed_array = sol.reverse_array(input_array)
print(reversed_array)  # Output: [5, 6, 2,
# 3, 4, 1]
#                   

#time complexity=O(n)           
#space complexity=O(1)
# 1]                    