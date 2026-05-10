import time
import csv
import fast_finance

def calculate_vwap_python(file_path: str) -> float:
    total_value = 0.0
    total_volume = 0.0
    
    with open(file_path, 'r') as f:
        reader = csv.reader(f)
        next(reader) # Пропускаємо заголовок (header)
        for row in reader:
            try:
                price = float(row[2])
                volume = float(row[3])
                total_value += price * volume
                total_volume += volume
            except (ValueError, IndexError):
                continue
                
    if total_volume == 0:
        return 0.0
    return total_value / total_volume

if __name__ == "__main__":
    file_path = "trades.csv"
    print(f"\n📊 Запуск бенчмарку для файлу: {file_path}")
    
    # 1. Запуск Python
    print("⏳ Обробка через стандартний Python (модуль csv)...")
    start = time.time()
    py_vwap = calculate_vwap_python(file_path)
    py_time = time.time() - start
    print(f"👉 [Python] VWAP: {py_vwap:.2f}, Час: {py_time:.2f} секунд\n")
    
    # 2. Запуск Rust
    print("🚀 Обробка через Rust (csv + serde)...")
    start = time.time()
    rs_vwap = fast_finance.calculate_vwap(file_path)
    rs_time = time.time() - start
    print(f"👉 [Rust]   VWAP: {rs_vwap:.2f}, Час: {rs_time:.2f} секунд\n")
    
    speedup = py_time / rs_time if rs_time > 0 else float('inf')
    print(f"🔥 РЕЗУЛЬТАТ: Rust швидший у {speedup:.1f} разів!")
