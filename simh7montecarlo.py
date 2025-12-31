import random
def mcarlo(n):
    a=0
    b=0
    for i in range(n):
        x=10*random.random()
        y=10*random.random()
        if x**2+y**2<=1:
            a=a+1
        elif x**2+y**2>1 and x**2+y**2<=3:
            b=b+1
            print("değer=" ,a/b)
mcarlo(100000000000000)