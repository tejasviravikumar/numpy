import numpy as np

# consider 1 in binary it will be represented as 01 but in int64: there will be 8 boxes that hold 8 values [] [] [] [] [] [] [] []
# therefore any int[num] divide it by 8 that will be the size
a = np.array([1,2,3] ,dtype='int32')
print(a)

b = np.array([[9,0,5],[5,6,6],[3,4,5]])
print(b)

# get dimension
print(a.ndim)  # it returns the dimension of the array
print(b.ndim)

#get shape
print(a.shape)  # it returns the dimensions(size) of the array
print(b.shape) # (rows , column)

# get type
print(a.dtype) # we can change the data type in the np.array by passing it as a parameter
print(b.dtype) # int64 is the default integer type numpy uses by default 

#get size
print(a.itemsize)
print(b.itemsize)

#get the total size

print(a.nbytes)  # number of elements * itemsize
print(b.nbytes)

# to get a specific element

arr = np.array([[1,2,3],[8,9,10]])
print(arr[1, 2])

# to get a specific row
print(arr[0, :])

# to get a specific column
print(arr[:,0])

# getting a little more fancy [startindex:endindex:stepsize]

print(arr[0, 1:2:2])

# update a element 
arr[1,2] = 20
print(arr)
 
# updates the column
arr[:, 2] = 5

#updates the row
arr[1,:] = 5

print(arr)

barr = np.array([[[1,2],[3,4]],[[5,6],[7,8]]]) # 3d array
print(barr.shape)
print(barr[0,1,1])

#replace
barr[:,1,:] = [[9,9],[8,8]]
print(barr)

# initializing different types of arrays , here we mention the shape of the matrix and then it initializes all the elements as 0
print(np.zeros((2,3,4)))

# same as the above but 1
print(np.ones((2,3,5)))

# any other number
print(np.full((2,2),99))


# any other number (full_like)
print(np.full_like(arr,4))

#random decimal numbers
print(np.random.rand(4,2,3))
print()
print(np.random.random_sample(a.shape))

# random integer values
print(np.random.randint(7,size=(3,3)))

#identity matrix , u can pass only one value since these type of matrix exist in square matrix
print(np.identity(5))


# repeat an array
Arr = np.array([[1,2,3]]) # its a two dimensional array
r1 = np.repeat(Arr,3,axis = 0)  # pass the arr and number of time you want to repeat
# without axis the above will be represented as [1 1 1 2 2 2 3 3 3]
print(r1)

new_arr = np.ones((5,5))
z = np.zeros((3,3))
z[1,1] = 9
new_arr[1:4,1:4] = z
print(new_arr)

# Be careful when copying arrays

a = np.array([1,2,3])
b = a
# now if i change the value in b it will be reflected in 'a' , because both a and b points to the same data in the memory
b[1] = 100

# so instead of the above we use the built-in method copy()
a = [1,2,3]
b = a.copy()
b[1] = 100
print(a)
print(b)

# mathematics
a = np.array([1,2,3,4])
print(a + 2)
print(a - 2)
print(a * 2)
print(a / 2)

# adding two arrays 
b = np.array([1,0,1,4])
print(a+b)

# take the sine or cosine 
print(np.sin(a))

# For a Lot more (https://docs.scipy.org/doc/numpy/reference/routines.math.html)

# Linear Algebra

a = np.ones((2,3))
b = np.full((3,2),2)

print(np.matmul(a,b)) # to perform matrix multiplication
 
c = np.identity(3)  # creating an identity matrix
print(np.linalg.det(c)) # then taking determinants

# you can also identify eigen values and inverse of a matrix

# statistics : like min , mean , max

stats = np.array([1,2,3,4])
print(np.min(stats)) # returns minimum

print(np.max(stats)) # returns maximum

print(np.sum(stats,axis=0))

# reorganizing arrays

before = np.array([[1,2,3,4],[5,6,7,8]])
print(before)

after = before.reshape((8,1))
print(after)

# vertically stacking vectors
v1 = np.array([1,2,3,4])
v2 = np.array([5,6,7,8])

print(np.vstack([v1,v2,v1,v2,v2]))

# horizontally stack vectors

h1 = np.ones((2,4))
h2 = np.zeros((2,2))

print(np.hstack((v1,v2)))

# Miscellaneous : Load Data from file
filedata = np.genfromtxt('data.txt',delimiter=',')
filedata= filedata.astype('int32')
print(filedata)

# advanced indexing  and boolean masking
print(filedata > 50)

filedata[filedata > 50]

# you can index a list in numpy

a = np.array([1,2,3,4,5,6,7,8,9])
print(a[[1,2,8]])

c = np.any(filedata > 50 , axis = 0) # or you can use all()
print(c)

print(((filedata > 50) & (filedata < 100)))

# To create a sequence of numbers from 0 to 49, use np.arange(50)
range_array = np.arange(50) 


# They call a 1 D array as a vector


# to find the indicies of nonzer0
mz = np.nonzero([1,2,3,0,0])

# x1 = np.linspace(0,10,500,endpoint = True)
# np.argsort()
# train_test_split(X,y)

# what is extrapolate

# Error Evaluation : cost function
#           n
# MSE = 1/n ∑ (yi - y^i)^2  (y^i -> y cap)
#           i=1

# Model fitness:

# R-squared = R2=1 −  ∑i​(yˉ​−yi​)^2
#                   -----------------
#                     ∑i​(y^​i​−yi​)^2

# if our model is as good as the mean value ybar then r-squared = 0
# if out model is perfect r-squared = 1
# it can be negative (r-squared) this can happen when we evaluate the model in the validation set

print("Coefficients:", model.coef_)
print("Intercept:", model.intercept_)
