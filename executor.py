def execute(todo):
    from random import randint
    count=0
    for i in range(len(todo)):
        count += 1
    if count == 4:
        if todo[0] == 1:
            if todo[2] == 6:
                result = todo[1] + todo[3]
                print(result)
        elif todo[0] == 2:
            if todo[2] == 6:
                result = todo[1] - todo[3]
                print(result)
        elif todo[0] == 3:
            if todo[2] == 6:
                result = todo[1] * todo[3]
                print(result)
        elif todo[0] == 4:
            if todo[2] == 6:
                result = todo[1] / todo[3]
                print(result)
            else:
                print("Invalid operation")
        else:
            print("Invalid operation")
    elif count == 6:
        if todo[0] == 1 and todo[4] == 5:
            random = randint(1,2)
            if random == 1:
                result = todo[1] + todo[3]
                print(result)
            elif random == 2:
                result = todo[1] + todo[5]
                print(result)
        elif todo[0] == 2 and todo[4] == 5:
            random = randint(1,2)
            if random == 1:
                result = todo[1] - todo[3]
                print(result)
            elif random == 2:
                result = todo[1] - todo[5]
                print(result)
        elif todo[0] == 3 and todo[4] == 5:
            random = randint(1,2)
            if random == 1:
                result = todo[1] * todo[3]
                print(result)
            elif random == 2:
                result = todo[1] * todo[5]
                print(result)
        elif todo[0] == 4 and todo[4] == 5:
            random = randint(1,2)
            if random == 1:
                result = todo[1] / todo[3]
                print(result)
            elif random == 2:
                result = todo[1] / todo[5]
                print(result)
        else:
            print("Invalid operation")
    else:
        print("Invalid operation")