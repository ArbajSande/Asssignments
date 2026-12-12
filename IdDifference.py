#Answer should be False because a and b are two different objects in memory even though they have the same value
#id function shows the memory address of a and b which is diiferent for both variables

a = 10
b = 20
print(id(a)==id(b))

