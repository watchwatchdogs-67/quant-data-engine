use pyo3::prelude::*;
use pyo3::exceptions::PyRuntimeError;
use serde::Deserialize;
use std::fs::File;

// Серіалізуємо рядки CSV у цю структуру (Rust робить це надшвидко завдяки макросам)
#[derive(Debug, Deserialize)]
struct TradeRecord {
    timestamp: u64,
    symbol: String,
    price: f64,
    volume: f64,
}

#[pyfunction]
fn calculate_vwap(file_path: &str) -> PyResult<f64> {
    // Відкриваємо файл напряму (уникаємо завантаження всього файлу в оперативну пам'ять)
    let file = File::open(file_path)?;
    let mut rdr = csv::ReaderBuilder::new().has_headers(true).from_reader(file);
    
    let mut total_value = 0.0;
    let mut total_volume = 0.0;

    // Парсимо рядок за рядком (Stream processing)
    for result in rdr.deserialize() {
        // Конвертуємо помилку парсингу у зрозумілу помилку для Python
        let record: TradeRecord = result.map_err(|e| PyRuntimeError::new_err(e.to_string()))?;
        
        total_value += record.price * record.volume;
        total_volume += record.volume;
    }

    if total_volume == 0.0 {
        return Ok(0.0);
    }

    Ok(total_value / total_volume)
}

#[pymodule]
fn fast_finance(_py: Python, m: &PyModule) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(calculate_vwap, m)?)?;
    Ok(())
}
