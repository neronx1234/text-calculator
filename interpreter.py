def interpret(tokens):
    todo = []
    for token in tokens:
        if token == "ADD":
            todo.append(1)
        elif token == "SUBTRACT":
            todo.append(2)
        elif token == "MULTIPLY":
            todo.append(3)
        elif token == "DIVIDE":
            todo.append(4)
        elif token == "OR":
            todo.append(5)
        elif token == "AND":
            todo.append(6)
        elif int(token):
            todo.append(int(token))
        else:
            print("Unknown operation type.")
    
    return todo
