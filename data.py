import pandas as pd, numpy as np # For data analysis
from faker import Faker # DB seeding and testing.
import mysql.connector

#Function to generate random data.
def data_function():
    records = []
    for _ in range(100):
        data = {
            'Id': Faker().uuid4(),
            'Names': Faker().name,
            'Age': np.random.randint(13, 21),
            'Scores': np.random.randint(44, 77)
        }
        records.append(data)
    data_product = pd.DataFrame(records)
    return data_product
    
#print(data_function().head())

def push_to_sql_server():
    #try-except in Python = try-catch in JS/Java
    try:
        conn = mysql.connector.connect(
            host="localhost",  # Or the IP address/hostname of your MySQL server
            user="py_etl",
            password="etlsg60",
        )
        
        cur = conn.cursor()
        sql_query = "INSERT INTO generated_faker_records (id, names, age, scores) VALUES (?, ?, ?, ?)"
        generated_records = data_function()
        
        for index, row in generated_records.iterrows():
            cur.execute(sql_query)
            
        print(f"Operation was successful.")
    except print(0):
        pass