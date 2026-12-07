available_eggs = 1
available_flour = 2
available_sugar = 3

def check_kitchen_stock():
    total_items = available_eggs + available_flour + available_sugar
    print(f'The kitchen has {total_items} total items:')
    print(f'- {available_eggs} eggs')
    print(f'- {available_flour} flour')
    print(f'- {available_sugar} sugar')

check_kitchen_stock()


def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use <= 0:
        print('Please enter a quantity greater than 0.')
        return available_eggs

    if eggs_to_use > available_eggs:
        print('The kitchen does not have enough eggs.')
        return available_eggs

    print(f'{eggs_to_use} egg(s) used out of {available_eggs} available.')
    return available_eggs - eggs_to_use


def use_flour(available_flour, flour_to_use):
    if flour_to_use > available_flour:
        print('The kitchen does not have enough flour.')
        return available_flour

    print(f'{flour_to_use} flour(s) used out of {available_flour} available.')
    return available_flour - flour_to_use

available_flour = use_flour(available_flour, 1)

def use_sugar(available_sugar, sugar_to_use):
    if sugar_to_use > available_sugar:
        print('The kitchen does not have enough sugar.')
        return available_sugar

    print(f'{sugar_to_use} sugar(s) used out of {available_sugar} available.')
    return available_sugar - sugar_to_use

available_sugar = use_sugar(available_sugar, 1)
print(available_sugar)

def make_fried_egg(available_eggs):
    has_enough_eggs = available_eggs >= 1

    if has_enough_eggs:
        available_eggs = use_eggs(available_eggs, 1)
        print('Made a fried egg. Yummy!')
    else:
        print('Could not make a fried egg. Not enough eggs!')

    return available_eggs

available_eggs = make_fried_egg(available_eggs)

check_kitchen_stock()

