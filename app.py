from rich import print
from rich.prompt import Prompt
from tokenizer import tokenize
from interpreter import interpret
from executor import execute

print_tokenizer=False

print("[bold green] CALCULATOR [/bold green]")
try: 
    while True:
        action = Prompt.ask("\n[yellow]Enter Command -->[/yellow]")
        action = action.upper()
        tokens = tokenize(action, print_tokenizer)
        todo = interpret(tokens)
        execute(todo)
except KeyboardInterrupt as e:
    print("\n[red]Calculator closed.[/red]")
except Exception as e:
    print(f"\n[red]Error: {e}[/red]")