#day 6. print 1 through 10 with a for loop. then count down from 10 with a while loop and print `liftoff` at the end.

# Create a count and countdown varible
count = 1
countdown = 10
# build a for loop with a range of 1 to 11 as it will stop n-1
for i in range(1, 11):
    print(count)
    count += 1

while countdown >= 1:
    print(countdown)
    countdown -= 1
    if countdown == 0:
        print('liftoff')