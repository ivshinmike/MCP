"""
Скрипт для создания таблицы coinflips в локальной базе данных PostgreSQL
"""
import psycopg2
from psycopg2 import sql

# Параметры подключения
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'db_test',
    'user': 'postgres',
    'password': 'tn4S023O!'
}

# SQL для создания таблицы
CREATE_TABLE_SQL = """
-- Создание таблицы coinflips
CREATE TABLE IF NOT EXISTS coinflips (
    id SERIAL PRIMARY KEY,
    result VARCHAR(50) NOT NULL,
    timestamp TIMESTAMP NOT NULL,
    flip_number INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Индекс для быстрого поиска по flip_number
CREATE INDEX IF NOT EXISTS idx_coinflips_flip_number ON coinflips(flip_number);

-- Индекс для поиска по timestamp
CREATE INDEX IF NOT EXISTS idx_coinflips_timestamp ON coinflips(timestamp);
"""


def create_table():
    """Создает таблицу coinflips в базе данных"""
    try:
        print("Подключение к PostgreSQL...")
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()
        
        print("Создание таблицы coinflips...")
        cur.execute(CREATE_TABLE_SQL)
        conn.commit()
        
        print("[OK] Таблица coinflips успешно создана!")
        
        # Проверка создания таблицы
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_name = 'coinflips';
        """)
        
        if cur.fetchone():
            print("[OK] Таблица подтверждена в базе данных")
            
            # Показываем структуру
            cur.execute("""
                SELECT column_name, data_type, is_nullable, column_default
                FROM information_schema.columns
                WHERE table_name = 'coinflips'
                ORDER BY ordinal_position;
            """)
            columns = cur.fetchall()
            
            print("\nСтруктура таблицы:")
            print("-" * 70)
            for col in columns:
                nullable = "NULL" if col[2] == 'YES' else "NOT NULL"
                default = f" DEFAULT {col[3]}" if col[3] else ""
                print(f"  {col[0]:<15} {col[1]:<20} {nullable}{default}")
        else:
            print("[ERROR] Ошибка: таблица не найдена после создания")
        
        cur.close()
        conn.close()
        return True
        
    except psycopg2.Error as e:
        print(f"[ERROR] Ошибка: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] Неожиданная ошибка: {e}")
        return False


if __name__ == "__main__":
    print("=" * 70)
    print("Создание таблицы coinflips в локальной базе данных")
    print("=" * 70)
    success = create_table()
    print("=" * 70)
    exit(0 if success else 1)
