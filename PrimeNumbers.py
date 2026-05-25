user_input = input("Input a bunch of numbers - \n\n")
list_of_str = user_input.split()
#print(list_of_str)
list_of_num = []
for string in list_of_str:
    number = int(string)
    list_of_num.append(number)
#print(list_of_num)
def prime_number_checker(n):
    #print(n)
    if n == 1:
        return False
    if n == 2:
        return True
    for i in range(2,n):
        check = n % i
        #print(check)
        if check == 0:
            return False
    return True
    print("No control statements Triggered")
filtered = list(filter(prime_number_checker, list_of_num))
print("\n")
print(filtered)
print("\nThese are all the prime numbers you entered")
