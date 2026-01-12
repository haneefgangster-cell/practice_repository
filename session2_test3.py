def details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
details(name="Alice", age=30)
