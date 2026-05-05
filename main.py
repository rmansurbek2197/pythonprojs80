class NameGenerator:
    def __init__(self):
        self.first_names = ["John", "Alice", "Bob", "Eve", "Mike", "Emma"]
        self.last_names = ["Smith", "Johnson", "Williams", "Davis", "Miller", "Wilson"]

    def generate_name(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        return f"{first_name} {last_name}"

    def generate_name_with_age(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        age = random.randint(18, 100)
        return f"{first_name} {last_name}, {age} years old"

    def generate_full_profile(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        age = random.randint(18, 100)
        email = f"{first_name.lower()}{last_name.lower()}@example.com"
        phone = f"({random.randint(100, 999)})-{random.randint(100, 999)}-{random.randint(1000, 9999)}"
        return f"Name: {first_name} {last_name}\nAge: {age}\nEmail: {email}\nPhone: {phone}"

def main():
    generator = NameGenerator()
    print(generator.generate_name())
    print(generator.generate_name_with_age())
    print(generator.generate_full_profile())

if __name__ == "__main__":
    main()

class User:
    def __init__(self, name, age, email, phone):
        self.name = name
        self.age = age
        self.email = email
        self.phone = phone

    def __str__(self):
        return f"Name: {self.name}\nAge: {self.age}\nEmail: {self.email}\nPhone: {self.phone}"

class NameGeneratorAdvanced:
    def __init__(self):
        self.first_names = ["John", "Alice", "Bob", "Eve", "Mike", "Emma"]
        self.last_names = ["Smith", "Johnson", "Williams", "Davis", "Miller", "Wilson"]

    def generate_user(self):
        import random
        first_name = random.choice(self.first_names)
        last_name = random.choice(self.last_names)
        age = random.randint(18, 100)
        email = f"{first_name.lower()}{last_name.lower()}@example.com"
        phone = f"({random.randint(100, 999)})-{random.randint(100, 999)}-{random.randint(1000, 9999)}"
        return User(f"{first_name} {last_name}", age, email, phone)

def main_advanced():
    generator = NameGeneratorAdvanced()
    user = generator.generate_user()
    print(user)

if __name__ == "__main__":
    main_advanced()