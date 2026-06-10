d = 3

def my_func(a: str, b: str, c: list[int]) -> str:
    """Demo my function

    Args:
        a (str): Argument a
        b (str): Argument b
        c (list[int]): _description_

    Returns:
        str: _description_
    """    
    
    global d
    d = d + 10
    print(f"{a.upper()} - {b.upper()} - {d}")
    
    return a + b

my_func("Hello", "My Friend", [3, 4, 5])