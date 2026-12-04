from random import randint
def main():
    print ('Привет, сыграем в игру камень ножницы бумага. Играем до трёх очков. Если выбираешь камень напиши число 1, если ножницы то 2, а если бумагу то 3.')
main()
player = 0
comp = 0
a = int(input('пиши свой выбор:'))
def get_computer_choice():
    computer_choice = randint(1,3)
    return computer_choice
def determine_winner():
    if player == 3:
        print ('Поздравляю ты выиграл, счет', player , comp)
    else:
        print ('Я выиграл, счет', player , comp)
while player < 3 and comp < 3:
    if a == 1 and get_computer_choice() == 2:
        print('Ты выиграл, а я выбрал ножницы')
        player = player + 1
        if player == 3 or comp == 3:
            break
        print('счёт:', player , comp)
        a = int(input('пиши свой выбор:'))
    elif a == 1 and get_computer_choice() == 3:
        print('Ты проиграл, а я выбрал бумагу')
        comp = comp + 1
        if player == 3 or comp == 3:
            break
        print('счёт:', player , comp)
        a = int(input('пиши свой выбор:'))
    elif a == 2 and get_computer_choice() == 3:
        print('Ты выиграл, а я выбрал бумагу')
        player = player + 1
        if player == 3 or comp == 3:
            break
        print('счёт:', player , comp)
        a = int(input('пиши свой выбор:'))
    elif a == 2 and get_computer_choice() == 1:
        print('Ты проиграл, а я выбрал камень')
        comp = comp + 1
        if player == 3 or comp == 3:
            break
        print('счёт:', player , comp)
        a = int(input('пиши свой выбор:'))
    elif a == 3 and get_computer_choice() == 1:
        print('Ты выиграл, а я выбрал камень')
        player = player + 1
        if player == 3 or comp == 3:
            break
        print('счёт:', player , comp)
        a = int(input('пиши свой выбор:'))
    elif a == 3 and get_computer_choice() == 2:
        print('Ты проиграл, а я выбрал ножницы')
        comp = comp + 1
        if player == 3 or comp == 3:
            break
        print('счёт:', player , comp)
        a = int(input('пиши свой выбор:'))
    elif a == get_computer_choice():
        print('Одинаковый выбор переиграем')
        a = int(input('пиши свой выбор:'))
determine_winner()