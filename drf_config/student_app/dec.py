# write a programm to print even and odd num bers of list

def findeven(func):
    def wrapper():
        numbers=func()
        print("even")
        for i in numbers:
            if i%2==0:
                print(i)
        return numbers
    return wrapper
def findodd(func):
    def wrapper():
        numbers=func()
        print("odd")
        for i in numbers:
            if i%2!=0:
                print(i)
        return numbers
    return wrapper


@findodd
@findeven
def main():
    numbers=list(map(int,input().split()))
    return numbers

#write the program to find the occurenvce of a number in a given list create one decorater to count the sum of occured number ?

def find_numbers(func):
    def wrapper():
        numbers,t=func()
        c=0
        for i in numbers:
            if i==t:
                c+=1
        print(c)
        return numbers
    return wrapper

@find_numbers
def o():
    numbers=list(map(int,input().split()))
    t=int(input())
    return numbers,t
if __name__ == '__main__':
    o()