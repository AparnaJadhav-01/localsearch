# Python Quick Reference Cheatsheet

## Data Types
- int, float, str, bool, list, tuple, dict, set

## String Operations
```python
s = "hello world"
s.upper()         # HELLO WORLD
s.split(" ")      # ['hello', 'world']
s.replace("hello", "hi")  # hi world
f"Name: {name}"  # f-string formatting
```

## List Operations
```python
nums = [1, 2, 3, 4, 5]
nums.append(6)
nums.pop()
nums.sort()
nums.reverse()
[x*2 for x in nums]          # list comprehension
[x for x in nums if x > 2]   # filtered comprehension
```

## Dictionary
```python
d = {"name": "Alice", "age": 30}
d.keys()
d.values()
d.items()
d.get("name", "default")
{k: v for k, v in d.items()}  # dict comprehension
```

## File Handling
```python
with open("file.txt", "r") as f:
    content = f.read()

with open("file.txt", "w") as f:
    f.write("Hello")
```

## Error Handling
```python
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Unexpected: {e}")
finally:
    print("Always runs")
```

## OOP Basics
```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} barks"
```

## Useful Built-ins
- `len()`, `range()`, `enumerate()`, `zip()`, `map()`, `filter()`
- `sorted()`, `min()`, `max()`, `sum()`, `abs()`
- `isinstance()`, `type()`, `dir()`, `help()`

## Virtual Environment
```bash
python -m venv venv
source venv/bin/activate      # Mac/Linux
venv\Scripts\activate         # Windows
pip install -r requirements.txt
pip freeze > requirements.txt
```

## Common Libraries
- `os`, `sys`, `re`, `json`, `datetime`, `collections`
- `requests` - HTTP calls
- `pandas` - data manipulation
- `numpy` - numerical computing
- `flask` - web framework
- `sqlalchemy` - database ORM
