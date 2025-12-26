# plot_results.py
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

def load_and_prepare_data():
    """Загрузка и подготовка данных для визуализации."""
    if not os.path.exists("sorting_benchmark_results.csv"):
        print("Файл с результатами не найден. Сначала запустите performance_test.py")
        return None
    
    df = pd.read_csv("sorting_benchmark_results.csv", encoding='utf-8-sig')  # O(r)
    
    # Фильтрация корректных результатов и удаление бесконечно больших времен
    df = df[(df["Корректность"] == True) & (df["Время (с)"] < float('inf'))]  # O(r)
    
    return df

def plot_time_vs_size_random(df):
    """
    График зависимости времени выполнения от размера массива
    для случайных данных.
    """
    if df is None:
        return
    
    random_data = df[df["Тип данных"] == "random"]                         # O(r)
    
    # Подготовка данных для графика
    algorithms = random_data["Алгоритм"].unique()                          # O(r)
    sizes = sorted(random_data["Размер"].unique())                         # O(r log r)
    
    plt.figure(figsize=(14, 8))
    
    # Цвета для алгоритмов
    colors = {
        "Bubble Sort": "red",
        "Selection Sort": "blue",
        "Insertion Sort": "green",
        "Merge Sort": "orange",
        "Quick Sort": "purple"
    }
    
    # Стили линий
    line_styles = {
        "Bubble Sort": "--",
        "Selection Sort": ":",
        "Insertion Sort": "-.",
        "Merge Sort": "-",
        "Quick Sort": "-"
    }
    
    for algo in algorithms:
        algo_data = random_data[random_data["Алгоритм"] == algo]          # O(r)
        
        # Сортировка по размеру
        algo_data = algo_data.sort_values("Размер")                       # O(r log r)
        
        # Извлечение размеров и времен
        x = algo_data["Размер"].values                                    # O(r)
        y = algo_data["Время (с)"].values                                 # O(r)
        
        # Построение графика
        plt.plot(x, y, 
                 color=colors.get(algo, "black"),
                 linestyle=line_styles.get(algo, "-"),
                 linewidth=2,
                 marker='o',
                 markersize=5,
                 label=f"{algo}")
    
    plt.xlabel('Размер массива (элементов)', fontsize=12)
    plt.ylabel('Время выполнения (секунды)', fontsize=12)
    plt.title('Зависимость времени сортировки от размера массива\n(случайные данные)', 
              fontsize=14, weight='bold')
    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', linewidth=0.5, alpha=0.7)
    plt.xscale('log')
    plt.yscale('log')
    plt.xticks(sizes, labels=[str(s) for s in sizes])
    
    plt.tight_layout()
    plt.savefig('sorting_time_vs_size_random.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_time_vs_data_type(df, size=5000):
    """
    График зависимости времени выполнения от типа данных
    для фиксированного размера массива.
    """
    if df is None:
        return
    
    # Фильтрация по размеру
    size_data = df[df["Размер"] == size]                                 # O(r)
    
    # Порядок типов данных для графика
    data_types_order = ["sorted", "almost_sorted", "random", "reversed"]
    
    # Подготовка данных
    algorithms = size_data["Алгоритм"].unique()                          # O(r)
    
    fig, axes = plt.subplots(2, 3, figsize=(16, 10))
    axes = axes.flatten()
    
    for idx, algo in enumerate(algorithms[:6]):  # Ограничиваем 6 алгоритмами
        ax = axes[idx]
        algo_data = size_data[size_data["Алгоритм"] == algo]            # O(r)
        
        # Подготовка значений для каждого типа данных
        times = []
        for data_type in data_types_order:
            time_val = algo_data[algo_data["Тип данных"] == data_type]  # O(r)
            if not time_val.empty:
                times.append(time_val.iloc[0]["Время (с)"])
            else:
                times.append(0)
        
        # Построение столбчатой диаграммы
        bars = ax.bar(data_types_order, times, 
                      color=['lightgreen', 'lightblue', 'lightcoral', 'lightyellow'])
        
        ax.set_title(algo, fontsize=11, weight='bold')
        ax.set_xlabel('Тип данных', fontsize=9)
        ax.set_ylabel('Время (с)', fontsize=9)
        ax.tick_params(axis='x', rotation=15)
        ax.grid(True, axis='y', linestyle='--', linewidth=0.5, alpha=0.7)
        
        # Добавление значений на столбцы
        for bar, time_val in zip(bars, times):
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height,
                        f'{time_val:.4f}', ha='center', va='bottom', fontsize=8)
    
    # Удаление лишних subplot'ов
    for idx in range(len(algorithms), len(axes)):
        fig.delaxes(axes[idx])
    
    plt.suptitle(f'Влияние типа данных на производительность алгоритмов сортировки\n(Размер массива: {size} элементов)', 
                 fontsize=14, weight='bold')
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(f'sorting_time_vs_data_type_n{size}.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_comparative_analysis(df):
    """
    Сравнительный анализ всех алгоритмов на всех типах данных
    для среднего размера массива.
    """
    if df is None:
        return
    
    # Выбираем средний размер (5000 элементов)
    size = 5000
    size_data = df[df["Размер"] == size]                                 # O(r)
    
    # Подготовка матрицы для тепловой карты
    algorithms = sorted(size_data["Алгоритм"].unique())                  # O(r)
    data_types = ["sorted", "almost_sorted", "random", "reversed"]
    
    # Создание матрицы времени
    time_matrix = np.zeros((len(algorithms), len(data_types)))           # O(p*m)
    
    for i, algo in enumerate(algorithms):
        for j, data_type in enumerate(data_types):
            time_val = size_data[(size_data["Алгоритм"] == algo) & 
                                 (size_data["Тип данных"] == data_type)]  # O(r)
            if not time_val.empty:
                time_matrix[i, j] = time_val.iloc[0]["Время (с)"]
            else:
                time_matrix[i, j] = np.nan
    
    # Создание тепловой карты
    plt.figure(figsize=(12, 8))
    im = plt.imshow(time_matrix, cmap='YlOrRd', aspect='auto')
    
    # Настройка осей
    plt.xticks(np.arange(len(data_types)), data_types, rotation=15)
    plt.yticks(np.arange(len(algorithms)), algorithms)
    
    # Добавление значений в ячейки
    for i in range(len(algorithms)):
        for j in range(len(data_types)):
            if not np.isnan(time_matrix[i, j]):
                text = plt.text(j, i, f'{time_matrix[i, j]:.4f}',
                               ha="center", va="center", 
                               color="black" if time_matrix[i, j] < np.nanmax(time_matrix)/2 else "white",
                               fontsize=9)
    
    plt.colorbar(im, label='Время выполнения (секунды)')
    plt.title(f'Сравнительный анализ алгоритмов сортировки\n(Размер массива: {size} элементов)', 
              fontsize=14, weight='bold')
    plt.xlabel('Тип данных', fontsize=12)
    plt.ylabel('Алгоритм сортировки', fontsize=12)
    
    plt.tight_layout()
    plt.savefig('sorting_comparative_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def plot_summary_table(df):
    """
    Создание сводной таблицы с лучшими алгоритмами для каждого случая.
    """
    if df is None:
        return
    
    # Фильтрация корректных результатов
    valid_df = df[df["Корректность"] == True]                           # O(r)
    
    # Создание сводной таблицы
    summary_data = []
    
    # Для каждого размера и типа данных находим лучший алгоритм
    sizes = sorted(valid_df["Размер"].unique())                         # O(r log r)
    data_types = valid_df["Тип данных"].unique()                        # O(r)
    
    for size in sizes:
        for data_type in data_types:
            # Фильтрация по размеру и типу данных
            filtered = valid_df[(valid_df["Размер"] == size) & 
                               (valid_df["Тип данных"] == data_type)]   # O(r)
            
            if not filtered.empty:
                # Находим алгоритм с минимальным временем
                best_idx = filtered["Время (с)"].idxmin()               # O(r)
                best_row = filtered.loc[best_idx]                       # O(1)
                
                summary_data.append({
                    "Размер": size,
                    "Тип данных": data_type,
                    "Лучший алгоритм": best_row["Алгоритм"],
                    "Время (с)": best_row["Время (с)"]
                })
    
    # Создание DataFrame для сводной таблицы
    summary_df = pd.DataFrame(summary_data)                             # O(s*m)
    
    # Вывод таблицы
    print("\n" + "=" * 80)
    print("СВОДНАЯ ТАБЛИЦА: ЛУЧШИЕ АЛГОРИТМЫ ДЛЯ РАЗНЫХ СЦЕНАРИЕВ")
    print("=" * 80)
    print(summary_df.to_string(index=False))
    print("=" * 80)
    
    # Сохранение в CSV
    summary_df.to_csv("sorting_summary_table.csv", index=False, encoding='utf-8-sig')
    print("Сводная таблица сохранена в файл: sorting_summary_table.csv")

if __name__ == "__main__":
    print("ВИЗУАЛИЗАЦИЯ РЕЗУЛЬТАТОВ ТЕСТИРОВАНИЯ АЛГОРИТМОВ СОРТИРОВКИ")
    print("=" * 80)
    
    # Загрузка данных
    data_df = load_and_prepare_data()
    
    if data_df is not None:
        # Построение графиков
        print("\n1. Построение графика зависимости времени от размера (случайные данные)...")
        plot_time_vs_size_random(data_df)
        
        print("\n2. Построение графика зависимости времени от типа данных (n=5000)...")
        plot_time_vs_data_type(data_df, size=5000)
        
        print("\n3. Построение сравнительного анализа всех алгоритмов...")
        plot_comparative_analysis(data_df)
        
        print("\n4. Генерация сводной таблицы...")
        plot_summary_table(data_df)
        
        print("\n" + "=" * 80)
        print("ВИЗУАЛИЗАЦИЯ ЗАВЕРШЕНА")
        print("=" * 80)
    else:
        print("Не удалось загрузить данные для визуализации.")