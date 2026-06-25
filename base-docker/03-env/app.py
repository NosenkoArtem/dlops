import os

# значение берётся из переменной окружения, иначе — дефолт
name = os.getenv("USERNAME", "аноним")
print(f"Привет, {name}!")
