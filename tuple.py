"""# create tuple
t=(1,2,3,4,5,)
print(t)

#different data types
t1=("dbhc",553,738.8329)
print(t1)

#creating single elements
t11=(50,)
print(t11)

#assessing tuples
t=(34,87,37,820)
print(t[3])

#using negative values
print(t[-1])

#concatenation of tuple
t1=(10,26,467,3278)
t2=(838,37,3298)
t3=t1+t2
print(t3)

#silicing 

t4=(8737,32983,2791,327,238,29,28,28,2398)
print(t4[1:6])

#deleting
t5=(12,4,13,426,36,36,6)
del t5"""

#1write a program to create a tuple with 5 number
t1=(12,23,45,67,89)
print(t1)

#2
t2=(10,20,30,40,50,60,70,80)
print(t2[0],t2[2],t2[-1])

#3
t=(25,)
print(t)

#4
t1=(10,26,467,3278)
t2=(838,37,3298)
t3=t1+t2
print(t3)

#5
t4=(8737,32983,2791,327,238,29,28,28,2398)
print(t4[0:4])

#6
t1=(1,2,3,4,5,6)
del t1
print(t1)