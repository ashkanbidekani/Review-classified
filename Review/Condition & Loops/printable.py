import builtins

original_print = print

colors = {
    "red": "\033[91m",
    "green": "\033[92m",
    "yellow": "\033[93m",
    "blue": "\033[94m",
    "reset": "\033[0m"
}

def color_print(*args, color="reset", **kwargs):
    prefix = colors.get(color, colors["reset"])
    suffix = colors["reset"]
    new_args = [f"{prefix}{arg}{suffix}" for arg in args]
    original_print(*new_args, **kwargs)

# جایگزینی پرینت
builtins.print = color_print

# تست
print("سلام دنیا", color="red")
print("این متن سبز است", color="green")
print("این متن آبی است", color="blue")