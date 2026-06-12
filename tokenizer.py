def tokenize(islem: str, print_tokenizer: bool):
    tokens = islem.split()
    if print_tokenizer:
        print(tokens)
    return tokens