import os
import sqlite3
import pandas as pd

def setup_database(cleaned_filepath="titanic_cleaned.csv", db_name="titanic.db"):
    if not os.path.exists(cleaned_filepath):
        raise FileNotFoundError(f"Cleaned dataset not found at {cleaned_filepath}")
        
    df = pd.read_csv(cleaned_filepath)
    
    if os.path.exists(db_name):
        os.remove(db_name)
        
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute("""
    CREATE TABLE passengers (
        passenger_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        sex TEXT NOT NULL,
        age REAL,
        sibsp INTEGER,
        parch INTEGER
    );
    """)
    
    cursor.execute("""
    CREATE TABLE tickets (
        ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
        passenger_id INTEGER NOT NULL,
        pclass INTEGER NOT NULL,
        ticket_number TEXT,
        fare REAL,
        survived INTEGER NOT NULL,
        embarked TEXT NOT NULL,
        cabin TEXT,
        FOREIGN KEY (passenger_id) REFERENCES passengers (passenger_id)
    );
    """)
    conn.commit()
    
    # Populate passengers
    passengers_data = df[['PassengerId', 'Name', 'Sex', 'Age', 'SibSp', 'Parch']].values.tolist()
    cursor.executemany("""
    INSERT INTO passengers (passenger_id, name, sex, age, sibsp, parch)
    VALUES (?, ?, ?, ?, ?, ?);
    """, passengers_data)
    
    # Populate tickets
    tickets_data = df[['PassengerId', 'Pclass', 'Ticket', 'Fare_Capped', 'Survived', 'Embarked', 'Cabin']].values.tolist()
    cursor.executemany("""
    INSERT INTO tickets (passenger_id, pclass, ticket_number, fare, survived, embarked, cabin)
    VALUES (?, ?, ?, ?, ?, ?, ?);
    """, tickets_data)
    conn.commit()
    
    # Execute and print SQL queries
    q1 = """
    SELECT p.name, p.sex, p.age, t.pclass
    FROM passengers p
    JOIN tickets t ON p.passenger_id = t.passenger_id
    WHERE t.survived = 1 AND p.sex = 'female' AND t.pclass = 1
    LIMIT 5;
    """
    
    q2 = """
    SELECT t.pclass, COUNT(*) as passenger_count, ROUND(AVG(t.fare), 2) as average_fare
    FROM tickets t
    GROUP BY t.pclass;
    """
    
    q3 = """
    SELECT p.name, p.sex, p.age, t.pclass, ROUND(t.fare, 2) as fare, t.survived
    FROM passengers p
    INNER JOIN tickets t ON p.passenger_id = t.passenger_id
    LIMIT 5;
    """
    
    print("\nQuery 1 (SELECT & WHERE):")
    cursor.execute(q1)
    df1 = pd.DataFrame(cursor.fetchall(), columns=['Name', 'Sex', 'Age', 'Class'])
    print(df1.to_string(index=False))
    
    print("\nQuery 2 (GROUP BY):")
    cursor.execute(q2)
    df2 = pd.DataFrame(cursor.fetchall(), columns=['Class', 'Passenger Count', 'Average Fare'])
    print(df2.to_string(index=False))
    
    print("\nQuery 3 (Relational JOIN):")
    cursor.execute(q3)
    df3 = pd.DataFrame(cursor.fetchall(), columns=['Name', 'Sex', 'Age', 'Class', 'Fare', 'Survived'])
    print(df3.to_string(index=False))
    
    conn.close()
    return df1, df2, df3

if __name__ == "__main__":
    setup_database()
