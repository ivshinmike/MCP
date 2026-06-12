"""
Тестовый скрипт для подключения к PostgreSQL
"""
import psycopg2
from psycopg2 import sql
import sys

# Параметры подключения
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'db_test',
    'user': 'postgres',
    'password': 'tn4S023O!'
}


def test_connection():
    """Тестирует подключение к базе данных"""
    try:
        print("Попытка подключения к PostgreSQL...")
        print(f"Host: {DB_CONFIG['host']}:{DB_CONFIG['port']}")
        print(f"Database: {DB_CONFIG['database']}")
        print(f"User: {DB_CONFIG['user']}")
        
        # Подключение к базе данных
        conn = psycopg2.connect(**DB_CONFIG)
        print("[OK] Подключение успешно!")
        
        # Создание курсора
        cur = conn.cursor()
        
        # Проверка версии PostgreSQL
        cur.execute("SELECT version();")
        version = cur.fetchone()
        print(f"\nВерсия PostgreSQL: {version[0]}")
        
        # Проверка текущей базы данных
        cur.execute("SELECT current_database(), current_user;")
        db_info = cur.fetchone()
        print(f"Текущая база: {db_info[0]}")
        print(f"Текущий пользователь: {db_info[1]}")
        
        # Проверка существования таблицы coinflips
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_name = 'coinflips';
        """)
        table_exists = cur.fetchone()
        
        if table_exists:
            print("\n[OK] Таблица 'coinflips' найдена!")
            
            # Получение структуры таблицы
            cur.execute("""
                SELECT column_name, data_type, is_nullable, column_default
                FROM information_schema.columns
                WHERE table_name = 'coinflips'
                ORDER BY ordinal_position;
            """)
            columns = cur.fetchall()
            
            print("\nСтруктура таблицы coinflips:")
            print("-" * 70)
            for col in columns:
                nullable = "NULL" if col[2] == 'YES' else "NOT NULL"
                default = f" DEFAULT {col[3]}" if col[3] else ""
                print(f"  {col[0]:<15} {col[1]:<20} {nullable}{default}")
            
            # Подсчет записей
            cur.execute("SELECT COUNT(*) FROM coinflips;")
            count = cur.fetchone()[0]
            print(f"\nКоличество записей в таблице: {count}")
        else:
            print("\n[ERROR] Таблица 'coinflips' не найдена!")
        
        # Список всех таблиц
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        tables = cur.fetchall()
        
        print(f"\nВсе таблицы в базе данных ({len(tables)}):")
        for table in tables:
            print(f"  - {table[0]}")
        
        # Закрытие курсора и соединения
        cur.close()
        conn.close()
        print("\n[OK] Соединение закрыто.")
        return True
        
    except psycopg2.OperationalError as e:
        print(f"\n[ERROR] Ошибка подключения: {e}")
        print("\nПроверьте:")
        print("  1. Запущен ли контейнер PostgreSQL: docker ps | grep mcp-postgres")
        print("  2. Правильность параметров подключения в скрипте")
        print("  3. Доступность порта 5432")
        return False
        
    except psycopg2.Error as e:
        print(f"\n[ERROR] Ошибка базы данных: {e}")
        return False
        
    except Exception as e:
        print(f"\n[ERROR] Неожиданная ошибка: {e}")
        return False


if __name__ == "__main__":
    print("=" * 70)
    print("Тест подключения к PostgreSQL")
    print("=" * 70)
    success = test_connection()
    print("=" * 70)
    sys.exit(0 if success else 1)
