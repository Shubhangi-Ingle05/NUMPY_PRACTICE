
import numpy as np

# NUMPY FUNDAMENTALS
sss = np.array([10, 20, 30, 40])
print(sss)

marks = np.array([85, 90, 76, 88, 95])
print(np.max(marks))
print(np.min(marks))
print(np.mean(marks))

price = np.array([100, 250, 150, 300, 200])
print(np.sum(price))

hhh = np.zeros((6, 3))
print(hhh)
print(hhh.dtype)
print(hhh.shape)
print(hhh.size)
print(hhh.ndim)

arr = np.ones((3, 4))
print(arr)

asd = np.ones((5, 2))
ff = asd.astype(int)
print(ff)
print(asd.dtype)

a = np.array([10.5, 20.5, 30.5], dtype='int')
print(a)


# MODULE 6: STATISTICAL AND MATHEMATICAL FUNCTIONS

sales = np.array([1200, 1500, 1800, 2000, 2500, 3000, 3500])

print(np.median(sales))

sss = np.array([10, 20, 30, 40, 50, 60])
print(np.median(sss))

salary = np.array([1000, 2000, 3000, 4567, 9000, 7888, 3456, 12345, 7890])
print(np.median(salary))

print(np.std(sales))

of = np.array([10, 10, 10, 10, 10])
print(np.std(of))

Marks = np.array([45, 25, 35, 65, 20])
print(np.std(Marks))

print(np.var(sales))

The = np.array([5, 10, 15, 20, 25])
print(np.var(The))

price = np.array([100, 245, 345, 222, 342, 678])
print(np.var(price))

root = np.array([16, 25, 36, 49, 64])
print(np.sqrt(root))

j = np.array([100, 121, 144, 169])
print(np.sqrt(j))

num = np.array([34, 23, 45, 54, 21])
print(np.sqrt(num))

R = np.array([12.456, 15.678, 19.234])
print(np.round(R, 2))

p = np.array([45.678, 67.891, 89.456])
print(np.round(p, 1))

p = np.array([45.678, 67.891, 89.456, 33.222, 22.444])
print(np.round(p, 0))


# MODULE 4: INDEXING AND SLICING

arr = np.array([10, 20, 30, 40, 50, 60, 70])

print(arr[0])
print(arr[3])
print(arr[5])

arr = np.array([15, 25, 35, 45, 55, 65, 75])

print(arr[-1])
print(arr[-2])
print(arr[-4])

numbers = np.array([100, 200, 300, 400, 500, 600])

print(numbers[2])
print(numbers[4])

numbers[1] = 250
print(numbers)

data = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(data[0, 1])
print(data[1, 2])
print(data[2, 1])

arr = np.array([10, 20, 30, 40, 50, 60, 70, 80])

print(arr[1:5])
print(arr[:5])
print(arr[::2])

marks = np.array([35, 80, 45, 90, 60, 25, 75, 50])

print(marks[marks > 50])
print(marks[marks < 40])
print(marks[marks >= 60])

sales = np.array([1000, 2000, 3000, 4000, 5000, 6000])

print(sales[[0, 2, 4]])
print(sales[[1, 3, 5]])
print(sales[[2, 3, 5]])


# MODULE 5: NUMPY ARRAY OPERATIONS

arr = np.array([10, 20, 30, 40, 50])

print(arr + 5)
print(arr - 10)
print(arr * 3)
print(arr / 5)
print(arr ** 2)
print(arr % 3)

arr = np.array([15, 25, 35, 45])

print(arr + 10)
print(arr * 2)
print(arr / 5)
print(arr - 5)

a = np.array([10, 20, 30, 40])
b = np.array([2, 4, 5, 8])

print(a + b)
print(a - b)
print(a * b)
print(a / b)

arr = np.array([10, 25, 35, 45, 50, 60])

print(arr[arr > 30])
print(arr[arr < 40])
print(arr[arr == 50])
print(arr[arr != 25])
print(arr[arr >= 45])

arr = np.array([10, 20, 30, 40, 50, 60])

print(np.logical_and(arr > 20, arr < 50))
print(np.logical_or(arr < 20, arr > 50))
print(np.logical_not(arr > 30))

marks = np.array([75, 80, 65, 90, 85])

print(np.sum(marks))
print(np.max(marks))
print(np.min(marks))
print(np.average(marks))

sales = np.array([
    [100, 200, 300],
    [400, 500, 600],
    [150, 250, 350]
])

print(np.sum(sales, axis=0))
print(np.sum(sales, axis=1))
print(np.max(sales, axis=0))
print(np.mean(sales, axis=1))

a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b = np.array([1, 2, 3])

print(a + b)
print(a * b)
print(a - b)
import numpy as np

# =====================================
# MODULE 7: NUMPY RANDOM MODULE
# =====================================

# 1. randint()
# Q1. Generate 10 random integers between 1 and 100.
print(np.random.randint(1,100,10))
# Q2. Generate 5 random integers between 50 and 200.
print(np.random.randint(50,200,5))
# 2. rand()
# Q3. Generate 5 random decimal numbers between 0 and 1.
print(np.random.rand(5))
# Q4. Generate a 3x3 array of random decimal numbers.
arr = np.random.rand(3, 3)
print(arr)
# 3. randn()
# Q5. Generate 5 random numbers using standard normal distribution.
print(np.random.randn(5))
# Q6. Generate a 3x3 array using randn().
sss=np.random.randn(3,3)
print(sss)
# 4. choice()
arr = np.array([10, 20, 30, 40, 50, 60,20])

# Q7. Select 3 random elements from the array.
print(np.random.choice(arr,size=3))
# Q8. Select 4 random elements without repetition.
print(np.random.choice(arr, 4, replace=False))

# Q9. Select 5 random elements with repetition.
print(np.random.choice(arr,5,replace=True))

# 5. seed()
# Q10. Set seed to 42 and generate 5 random integers between 1 and 100.
import numpy as np

np.random.seed(42)

arr = np.random.randint(1, 100, size=5)

print(arr)
# Q11. Set seed to 10 and generate 5 random integers between 1 and 50.
np.random.seed(10)
asd=np.random.randint(1,50,size=5)
print(asd)
# Q12. Run the same seed twice and check whether outputs are identical.
# First output
np.random.seed(42)
arr1 = np.random.randint(1, 100, size=5)

# Second output
np.random.seed(42)
arr2 = np.random.randint(1, 100, size=5)

print(arr1)
print(arr2)

# =====================================
# END OF MODULE 7
# =====================================
sales = np.array([100, 200, 300, 400, 500, 600])

monthly_sales = sales.reshape(2, 3)