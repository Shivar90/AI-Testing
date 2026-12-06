# Python Variable Scope: Global, Local, Enclosing, and Built-in (LEGB)

## 1. What is variable scope?

Variable scope means **where a variable can be accessed in a Python program**.

Python has four main scope levels, remembered by the acronym **LEGB**:

1. **L – Local:** Defined inside the current function.
2. **E – Enclosing:** Defined in an outer function that contains the current nested function.
3. **G – Global:** Defined at the module level.
4. **B – Built-in:** Names provided by Python, such as `print`, `len`, and `sum`.

Python searches for a name in this order: Local → Enclosing → Global → Built-in.

## 2. Global and local variables

Consider this example:

```python
public_toilet = "PB"  # Global variable


def home():
    private_toilet = "PT"  # Local variable
    print(public_toilet)
    print(private_toilet)


def stranger():
    print(public_toilet)
    # print(private_toilet)  # This would raise NameError


home()
```

Output:

```text
PB
PT
```

### ELI5 analogy

- `public_toilet` is like a public toilet: functions in the module can access the global name.
- `private_toilet` is like a toilet inside one home: it is local to `home()` and cannot be accessed directly from `stranger()`.

A local variable is available only while its function is executing. It is not automatically shared with other functions.

## 3. What if another function accesses the local variable?

```python
public_toilet = "PB"


def home():
    private_toilet = "PT"
    print(public_toilet)
    print(private_toilet)


def stranger():
    print(public_toilet)
    print(private_toilet)


home()
stranger()
```

The first function prints:

```text
PB
PT
```

Then `stranger()` prints `PB` and raises:

```text
NameError: name 'private_toilet' is not defined
```

Why? `private_toilet` was created inside `home()`. It is not defined in the global scope or inside `stranger()`.

## 4. Local variable versus global variable with the same name

```python
x = 100  # Global


def test():
    x = 50  # Local variable
    print(x)


test()
print(x)
```

Output:

```text
50
100
```

The assignment `x = 50` creates a local variable inside `test()`. It does not change the global `x`.

## 5. Changing a global variable with `global`

If a function needs to reassign a global variable, it can use the `global` keyword:

```python
count = 0


def increment():
    global count
    count += 1


increment()
print(count)  # 1
```

Use `global` deliberately. Often, returning a new value is easier to test and maintain:

```python
def increment(count):
    return count + 1


count = 0
count = increment(count)
print(count)  # 1
```

## 6. The four LEGB scopes

| Scope | Meaning | Example |
|---|---|---|
| Local | Inside the current function | A variable assigned inside `test()` |
| Enclosing | In a containing function | A variable in `outer()` used by `inner()` |
| Global | At module level | `public_toilet = "PB"` |
| Built-in | Supplied by Python | `print()`, `len()`, `sum()` |

### Enclosing-scope example

```python
def outer():
    message = "Hello from outer"

    def inner():
        print(message)  # Found in the enclosing scope

    inner()


outer()
```

Output:

```text
Hello from outer
```

The `nonlocal` keyword can reassign a variable in an enclosing function:

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1

    inner()
    print(count)


outer()  # 1
```

## 7. Quick knowledge check

### Question 1

What does this code print?

```python
x = 100

def test():
    x = 50
    print(x)

test()
print(x)
```

**Answer:** `50` and then `100`. The function's `x` is local; the module-level `x` remains unchanged.

### Question 2

Can `stranger()` directly access `private_toilet`, which was created inside `home()`?

**Answer:** No. A local variable belongs to the function in which it is defined.

### Question 3

What does LEGB stand for?

**Answer:** Local, Enclosing, Global, Built-in.

## 8. Key takeaways

- **Local:** A variable created inside a function is local to that function.
- **Global:** A module-level name can be read from functions in that module, unless shadowed by a local or enclosing name.
- **Enclosing:** Nested functions can read names from their containing functions.
- **Built-in:** Python provides names such as `print()` and `len()`.
- **`global`:** Declares that assignments in a function refer to a module-level name.
- **`nonlocal`:** Declares that assignments in a nested function refer to a name in an enclosing function.

**Interview memory trick:** LEGB = Local → Enclosing → Global → Built-in.
