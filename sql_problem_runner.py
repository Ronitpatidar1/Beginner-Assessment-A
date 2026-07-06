import mysql.connector
from pathlib import Path

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "ronit",
    "database": "startappss"
}

BASE_DIR = Path(__file__).resolve().parent / "SQL-Challenge"

def read_sql_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def execute_schema(cursor, sql_script):
    statements = sql_script.split(";")

    for stmt in statements:
        stmt = stmt.strip()
        if stmt:  
            cursor.execute(stmt)


def execute_solution(cursor, sql_query):
    cursor.execute(sql_query)
    rows = cursor.fetchall()
    columns = cursor.column_names
    return columns, rows


def run_problem(problem_number):
    problem_folder = BASE_DIR / f"Problem{problem_number}"
    schema_file = problem_folder / f"schema{problem_number}.sql"
    solution_file = problem_folder / f"solution{problem_number}.sql"

    print(f"\n{'-'*60}")
    print(f"Running Problem {problem_number}")
    print(f"{'-'*60}")

    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    try:
        try:
            schema_sql = read_sql_file(schema_file)
            execute_schema(cursor, schema_sql)
            conn.commit()
            print(f"Schema executed successfully for Problem {problem_number}")

        except mysql.connector.Error as schema_err:
            conn.rollback()

            if schema_err.errno == 1050:
                print(f"Schema skipped for Problem {problem_number} "
                      f"(tables already exist). Running solution only...")
            else:
                print(f"Schema error in Problem {problem_number}: {schema_err}")
                print("Skipping solution because schema execution failed for another reason.")
                return

        solution_sql = read_sql_file(solution_file)
        columns, rows = execute_solution(cursor, solution_sql)

        print("\nOutput:")
        print(columns)
        for row in rows:
            print(row)

    except Exception as e:
        print(f"Error in Problem {problem_number}: {e}")

    finally:
        cursor.close()
        conn.close()


if __name__ == "__main__":
    for i in range(1, 6):
        run_problem(i)