import pandas as pd
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.engine import CheckerEngine

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_path = os.path.join(base_dir, "data", "input", "Process_list.csv")
    output_path = os.path.join(base_dir, "data", "output", "Processed_Result.csv")

    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return

    df = pd.read_csv(input_path, sep=None, engine='python', encoding='utf-8-sig')
    df.columns = [str(c).strip().lower() for c in df.columns]

    engine = CheckerEngine()
    print("Processing all rows without AI (Rule-based)...")
    result_df = engine.run(df)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    result_df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"Done! Results saved to {output_path}")

if __name__ == "__main__":
    main()

# import pandas as pd
# import os
# import sys
#
# # Додаємо шлях до папки src у систему, щоб імпорти працювали стабільно
# sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
#
# from src.engine import CheckerEngine
#
#
# def main():
#     # 1. Динамічне визначення кореневої папки проєкту
#     # __file__ - це шлях до цього файлу (main.py)
#     # Побудуємо шлях так, щоб він завжди вказував на корінь проєкту
#     base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
#
#     input_path = os.path.join(base_dir, "data", "input", "Process_list.csv")
#     output_dir = os.path.join(base_dir, "data", "output")
#     output_path = os.path.join(output_dir, "Processed_Result.csv")
#
#     print(f"--- Діагностика шляхів ---")
#     print(f"Шукаю файл за адресою: {input_path}")
#
#     # 2. Створення папок, якщо вони відсутні
#     os.makedirs(os.path.join(base_dir, "data", "input"), exist_ok=True)
#     os.makedirs(output_dir, exist_ok=True)
#
#     # 3. Перевірка наявності файлу з підказкою
#     if not os.path.exists(input_path):
#         print(f"\n[ПОМИЛКА] Файл не знайдено!")
#         print(f"Переконайтеся, що файл лежить тут: {input_path}")
#
#         # Додаткова перевірка: що взагалі є в цій папці?
#         folder_content = os.listdir(os.path.dirname(input_path))
#         if folder_content:
#             print(f"У папці 'data/input' зараз знаходяться такі файли: {folder_content}")
#             print(f"Порада: Перейменуйте потрібний файл на 'Process_list.csv'")
#         else:
#             print("Папка 'data/input' порожня.")
#         return
#
#     try:
#         # 4. Зчитування даних
#         print("\nЗчитування даних...")
#         # engine='python' та sep=None автоматично розпізнають , або ;
#         df = pd.read_csv(input_path, sep=None, engine='python', encoding='utf-8-sig').head(2)
#
#         if df.empty:
#             print("Файл порожній.")
#             return
#
#         # 5. Нормалізація стовпців (Пункт 3 ТЗ: Case insensitive)
#         df.columns = [str(col).strip().lower() for col in df.columns]
#
#         # Виправлення можливих назв з '#' або пробілами
#         cols_to_rename = {
#             '#sub status': 'sub status',
#             'sub_status': 'sub status',
#             'status': 'sub status' if 'sub status' not in df.columns else 'status'
#         }
#         df.rename(columns=cols_to_rename, inplace=True)
#
#         # 6. Запуск обробки
#         engine = CheckerEngine()
#         print(f"Початок обробки {len(df)} рядків...")
#
#         processed_df = engine.run(df)
#
#         # 7. Збереження
#         processed_df.to_csv(output_path, index=False, encoding='utf-8-sig')
#         print(f"\nУспіх! Результат збережено: {output_path}")
#
#     except Exception as e:
#         print(f"\n[КРИТИЧНА ПОМИЛКА]: {e}")
#
#
# if __name__ == "__main__":
#     main()