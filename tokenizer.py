def tokenize(action: str, print_tokenizer: bool):
    tokens = action.split()
    if print_tokenizer:
        print(tokens)
    return tokens