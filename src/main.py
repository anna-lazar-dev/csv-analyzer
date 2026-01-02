from pathlib import Path
from src.analyzer import load_csv, filter_rows
from src.stats import column_stats
from src.utils import ask, press_enter

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
REPORT_PATH = Path(__file__).resolve().parents[1] / "report.txt"

current_rows = []
last_report = ""

def main():
    global current_rows
    global last_report

    while True:
        print("\n=== CSV Analyzer ===")
        print("1. Load CSV")
        print("2. Show columns")
        print("3. Column statistics")
        print("4. Filter rows")
        print("5. Save report")
        print("0. Exit")

        choice = ask("> ")

        try:
            if choice == "1":
                name = ask("Имя файла (например sample.csv): ")
                path = DATA_DIR / name
                current_rows = load_csv(path)
                print(f"Загружено строк: {len(current_rows)}")

            elif choice == "2":
                if not current_rows:
                    print("Сначала загрузите CSV.")
                else:
                    print("Колонки:")
                    for k in current_rows[0].keys():
                        print("-", k)


            elif choice == "3":
                if not current_rows:
                    print("Сначала загрузите CSV.")
                else:
                    col = ask("Имя числовой колонки: ")
                    stats = column_stats(current_rows, col)
                    lines = [f"Statistics for column: {col}"]
                    for k, v in stats.items():
                        lines.append(f"{k}: {v}")
                    last_report = "\n".join(lines)
                    print(last_report)

            elif choice == "4":

                if not current_rows:
                    print("Сначала загрузите CSV.")
                else:
                    col = ask("Колонка: ")
                    val = ask("Значение: ")
                    filtered = filter_rows(current_rows, col, val)
                    print(f"Найдено строк: {len(filtered)}")
                    for r in filtered:
                        print(r)

            elif choice == "5":
                if not last_report:
                    print("Сначала сформируйте отчёт через пункт 3.")
                else:
                    REPORT_PATH.write_text(last_report, encoding="utf-8")
                    print(f"✅ Отчёт сохранён в файл: {REPORT_PATH}")

            elif choice == "0":
                print("Пока!")
                break
            else:
                print("Неверный пункт меню.")

        except Exception as e:
            print("Ошибка:", e)

        press_enter()

if __name__ == "__main__":
    main()

