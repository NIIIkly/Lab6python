import csv
import random
from datetime import date, timedelta
from faker import Faker

CSV_PATH = "data/employees.csv"
TOTAL = 500  # не менш ніж 500

fake = Faker(locale="uk_UA")

MALE_PATRONYMICS = [
    "Олександрович", "Іванович", "Петрович", "Миколайович", "Сергійович",
    "Андрійович", "Володимирович", "Дмитрович", "Юрійович", "Євгенович",
    "Богданович", "Романович", "Тарасович", "Степанович", "Олегович",
    "Васильович", "Григорович", "Федорович", "Максимович", "Павлович",
    "Русланович", "Віталійович"
]

FEMALE_PATRONYMICS = [
    "Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Сергіївна",
    "Андріївна", "Володимирівна", "Дмитрівна", "Юріївна", "Євгенівна",
    "Богданівна", "Романівна", "Тарасівна", "Степанівна", "Олегівна",
    "Василівна", "Григорівна", "Федорівна", "Максимівна", "Павлівна",
    "Русланівна", "Віталіївна"
]

POSITIONS = [
    "Менеджер", "Аналітик", "Інженер", "Бухгалтер", "Маркетолог",
    "HR-менеджер", "Проєкт-менеджер", "Адміністратор", "Юрист",
    "Економіст", "Системний адміністратор", "Оператор", "Логіст",
    "Тестувальник", "Розробник", "Дизайнер", "Фахівець підтримки"
]

HEADER = [
    "Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження",
    "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"
]

def safe_call(method_name, fallback):
    fn = getattr(fake, method_name, None)
    return fn() if callable(fn) else fallback()

def random_birthdate(start_year=1938, end_year=2008):
    start = date(start_year, 1, 1)
    end = date(end_year, 12, 31)
    delta_days = (end - start).days
    return start + timedelta(days=random.randint(0, delta_days))

def generate_record(gender_label):
    if gender_label == "Жіноча":
        first_name = safe_call("first_name_female", fake.first_name)
        last_name = safe_call("last_name_female", fake.last_name)
        patronymic = random.choice(FEMALE_PATRONYMICS)
    else:
        first_name = safe_call("first_name_male", fake.first_name)
        last_name = safe_call("last_name_male", fake.last_name)
        patronymic = random.choice(MALE_PATRONYMICS)

    dob = random_birthdate()
    position = random.choice(POSITIONS)
    city = fake.city()
    address = fake.address().replace("\n", ", ")
    phone = fake.phone_number()
    email = fake.email()

    return [
        last_name, first_name, patronymic, gender_label,
        dob.strftime("%Y-%m-%d"), position, city, address, phone, email
    ]

def main():
    female_count = int(TOTAL * 0.4)
    male_count = TOTAL - female_count

    genders = (["Жіноча"] * female_count) + (["Чоловіча"] * male_count)
    random.shuffle(genders)

    rows = [generate_record(g) for g in genders]

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)

    print("Ok")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"Помилка створення CSV: {e}")
