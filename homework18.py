numberLargest = int(input("Enter Largest number : "))
numberSmallest = int(input("Enter Smallest number : "))

original_largest = numberLargest
original_smallest = numberSmallest

# Using Euclidean Algorithm to find HCF
while numberSmallest:
    numberStore = numberSmallest
    numberSmallest = numberLargest % numberSmallest
    numberLargest = numberStore

hcf = numberLargest
lcm = abs(original_largest * original_smallest) // hcf

print("HCF is :", hcf)
print("LCM is :", lcm)
