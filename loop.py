for i in range(1,6):
    print(i)



for i in range(10,1,-3):
    print(i)

# collection of character
for i in "Ananda Sankar Panda":
    print(i)

#break leaves loop prematurely
#continue skips current iteration and goes to next iteration

for i in range(2,101):
    if i%2==0:
        print(i," is even")
    else:
        isPrime=True
        for j in range(2,i,):
            if i%j==0:
                isPrime=False
                break

        if isPrime:
            print(i," is prime")
        else:
            print(i," is odd")
  