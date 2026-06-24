# 1. Create a tuple that contains an integer, a string, and a float.
t1 = (10, "Hello", 3.14)
print(t1)

# 2. Access the second element of the tuple (5, 10, 15, 20).
t2 = (5, 10, 15, 20)
print(t2[1])

# 3. Slice the tuple (1, 2, 3, 4, 5) to get the last two elements.
t3 = (1, 2, 3, 4, 5)
print(t3[3:])

# 4. Concatenate the tuples (1, 2) and (3, 4).
t4 = ((1, 2) + (3, 4))
print(t4)

# 5. Repeat the tuple (7, 8) three times.
t5 = (7, 8) * 3
print(t5)

# 6. Check if 15 is present in the tuple (10, 20, 15, 25).
t6 = (10, 20, 15, 25)
print(15 in t6)

# 7. Find the length of the tuple (3, 6, 9, 12).
t7 = (3, 6, 9, 12)
print(len(t7))

# 8. Find the maximum and minimum values in the tuple (4, 1, 8, 3).
t8 = (4, 1, 8, 3)
print("Maximum:", max(t8))
print("Minimum:", min(t8))

# 9. Convert the list [1, 2, 3, 4] into a tuple.
lst = [1, 2, 3, 4]
print(tuple(lst))

# 10. Convert the tuple (10, 20, 30) into a list.
t10 = (10, 20, 30)
print(list(t10))

# 11. Find the index of the element 30 in the tuple (10, 20, 30, 40).
t11 = (10, 20, 30, 40)
print(t11.index(30))

# 12. Count how many times 2 appears in the tuple (2, 3, 2, 4, 2).
t12 = (2, 3, 2, 4, 2)
print(t12.count(2))

# 13. Unpack the tuple (100, 200, 300) into three separate variables.
a, b, c = (100, 200, 300)
print(a, b, c)

# 14. Swap the values of two tuples (1, 2) and (3, 4).
tup1 = (1, 2)
tup2 = (3, 4)
tup1, tup2 = tup2, tup1
print(tup1, tup2)

# 15. Create a tuple that contains two other tuples (1, 2) and (3, 4).
t15 = ((1, 2), (3, 4))
print(t15)

# 16. Access the number 4 from the nested tuple ((1, 2), (3, 4)).
t16 = ((1, 2), (3, 4))
print(t16[1][1])

# 17. Find the sum of all numbers in the tuple (5, 10, 15).
t17 = (5, 10, 15)
print(sum(t17))

# 18. Sort the elements of the tuple (40, 10, 30, 20) in ascending order.
t18 = (40, 10, 30, 20)
print(tuple(sorted(t18)))

# 19. Reverse the elements of the tuple (1, 2, 3, 4, 5).
t19 = (1, 2, 3, 4, 5)
print(t19[::-1])

# 20. Check if all elements in the tuple (5, 5, 5, 5) are identical.
t20 = (5, 5, 5, 5)
print(all(x == t20[0] for x in t20))