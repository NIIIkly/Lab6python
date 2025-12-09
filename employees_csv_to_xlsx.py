from datetime import date
import pandas as pd

CSV_PATH = "data/employees.csv"
XLSX_PATH = "data/employees.xlsx"

def calc_age(dob):
    today = date.today()
    years = today.year - dob.year
    if (today.month, today.day) < (dob.month, dob.day):
        years -= 1
    return years

def add_age_and_category(df):
    df["Дата народження"] = pd.to_datetime(df["Дата народження"], errors="coerce").dt.date
    df = df.dropna(subset=["Дата народження"]).copy()

    df["Вік"] = df["Дата народження"].apply(calc_age)

    def cat(age):
        if age < 18:
            return "younger_18"
        if age < 45:
            return "18-45"
        if age < 70:
            return "45-70"
        return "older_70"

    df["Категорія"] = df["Вік"].apply(cat)
    return df

def sheet_view(df):
    view = df[["Прізвище", "Ім'я", "По батькові", "Дата народження", "Вік"]].copy()
    view.insert(0, "№", range(1, len(view) + 1))
    return view

def main():
    try:
        df = pd.read_csv(CSV_PATH, encoding="utf-8")
    except Exception:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
        return

    df = add_age_and_category(df)

    try:
        with pd.ExcelWriter(XLSX_PATH, engine="openpyxl") as writer:
            df.drop(columns=["Категорія"]).to_excel(writer, sheet_name="all", index=False)

            for sheet in ["younger_18", "18-45", "45-70", "older_70"]:
                part = df[df["Категорія"] == sheet]
                sheet_view(part).to_excel(writer, sheet_name=sheet, index=False)

        print("Ok")
    except Exception:
        print("Повідомлення про неможливість створення XLSX файлу.")

if __name__ == "__main__":
    main()
