import random

def winnerResPrinter(winner:str):
    first_4_digits = winner[:4]
    last_3_numbers = int(winner[-3:])
    stars = '***'
    print('The winner is: ', first_4_digits, stars, last_3_numbers, sep='')
def winnersResPrinter(winners:list):
    # print("Number of winner:", len(winners))
    for i in range(len(winners)):
        winnerResPrinter(winners[i])
def phoneNumbers_generator(num:int):
    phone_numbers = []
    pre = "09"
    for i in range(num):
        numbers = random.randint(100_000_000, 999_999_999)
        phone_number = f'{pre}{numbers}'
        print(phone_number)
        phone_numbers.append(phone_number)
    return phone_numbers

cntOfNumbers = int(input("Enter count of number to generate: "))
phone_numbers = phoneNumbers_generator(cntOfNumbers)
    
k_choice = int(input("Enter count of number to choice: "))
# winner = random.choice(phone_numbers)
# winnerResPrinter(winner)
winners = random.choices(phone_numbers, k=k_choice)
winnersResPrinter(winners)
