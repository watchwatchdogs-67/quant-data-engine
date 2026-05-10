import csv
import random
import time

def generate_data(filename="trades.csv", num_rows=5_000_000):
    print(f"Генеруємо {num_rows} рядків у файл {filename} (це займе декілька секунд)...")
    start_time = time.time()
    
    symbols = ["BTCUSDT", "ETHUSDT", "SOLUSDT", "ADAUSDT", "DOGEUSDT"]
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "symbol", "price", "volume"])
        
        base_price = 60000.0
        
        batch = []
        for i in range(num_rows):
            ts = 1677628800 + i
            symbol = random.choice(symbols)
            # Симулюємо зміну ціни
            base_price += random.uniform(-10, 10) 
            price = round(base_price, 2)
            volume = round(random.uniform(0.001, 5.0), 4)
            
            batch.append([ts, symbol, price, volume])
            
            # Пишемо пачками для швидкості
            if len(batch) == 500_000:
                writer.writerows(batch)
                batch = []
                print(f"Згенеровано {i+1} рядків...")
                
        if batch:
            writer.writerows(batch)
            
    print(f"✅ Файл {filename} успішно згенеровано за {time.time() - start_time:.2f} секунд!")

if __name__ == "__main__":
    generate_data()
