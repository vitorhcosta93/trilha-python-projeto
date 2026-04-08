import duckdb
import time

# Declaração de variável com type hint
file: str = "data/measurements.txt" 

# Criação de função com try-except para caso o arquivo não exista
def create_duckdb(file_path: str) -> None:
    try:
        duckdb.sql(f"""
            SELECT 
                station,
                MIN(temperature) AS min_temperature,
                CAST(AVG(temperature) AS DECIMAL(3,1)) AS mean_temperature,
                MAX(temperature) AS max_temperature
            FROM read_csv(
                '{file_path}',
                AUTO_DETECT=FALSE,
                sep=';',
                columns={{'station': VARCHAR, 'temperature': 'DECIMAL(3,1)'}}
            )
            GROUP BY station
            ORDER BY station
        """).execute()
        
    except duckdb.IOException as e:
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}") from e


if __name__ == "__main__":
    start_time: float = time.time()

    create_duckdb(file)

    took: float = time.time() - start_time
    print(f"DuckDB Took: {took:.2f} sec")
