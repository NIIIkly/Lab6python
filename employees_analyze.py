from datetime import date
import os
import pandas as pd
import matplotlib.pyplot as plt

CSV_PATH = "data/employees.csv"
CHARTS_DIR = "charts"

def calc_age(dob):
    today = date.today()
    years = today.year - dob.year
    if (today.month, today.day) < (dob.month, dob.day):
        years -= 1
    return years

def age_category(age):
    if age < 18:
        return "younger_18"
    if age < 45:
        return "18-45"
    if age < 70:
        return "45-70"
    return "older_70"

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

def save_bar(series, title, filename):
    ax = series.plot(kind="bar", rot=0, title=title)
    fig = ax.get_figure()
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, filename))
    plt.close(fig)

def main():
    ensure_dir(CHARTS_DIR)

    try:
        df = pd.read_csv(CSV_PATH, encoding="utf-8")
    except Exception:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
        return

    print("Ok")

    df["Дата народження"] = pd.to_datetime(df["Дата народження"], errors="coerce").dt.date
    df = df.dropna(subset=["Дата народження"]).copy()
    df["Вік"] = df["Дата народження"].apply(calc_age)
    df["Вікова категорія"] = df["Вік"].apply(age_category)

    gender_counts = df["Стать"].value_counts()
    print("\nКількість за статтю:")
    print(gender_counts.to_string())
    save_bar(gender_counts, "Кількість співробітників за статтю", "gender_counts.png")

    category_counts = df["Вікова категорія"].value_counts().reindex(
        ["younger_18", "18-45", "45-70", "older_70"], fill_value=0
    )
    print("\nКількість за віковими категоріями:")
    print(category_counts.to_string())
    save_bar(category_counts, "Кількість співробітників за віковими категоріями", "age_category_counts.png")

    gender_by_cat = (
        df.groupby(["Вікова категорія", "Стать"])
        .size()
        .unstack(fill_value=0)
        .reindex(["younger_18", "18-45", "45-70", "older_70"], fill_value=0)
    )

    print("\nСтать у розрізі вікових категорій:")
    print(gender_by_cat.to_string())

    for cat in gender_by_cat.index:
        series = gender_by_cat.loc[cat]
        save_bar(series, f"Стать у категорії {cat}", f"gender_in_{cat}.png")

if __name__ == "__main__":
    main()
