import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv('MYSQL_HOST', 'localhost'),
        user=os.getenv('MYSQL_USER', 'root'),
        password=os.getenv('MYSQL_PASSWORD', ''),
        database=os.getenv('MYSQL_DATABASE', 'prepare_lessons')
    )

def save_lesson(prompt, results):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO lessons (prompt, outline, courseware, teaching_guide, handout, homework)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            prompt,
            results.get('outline', ''),
            results.get('courseware', ''),
            results.get('teaching_guide', ''),
            results.get('handout', ''),
            results.get('homework', '')
        ))
        
        lesson_id = cursor.lastrowid
        conn.commit()
        cursor.close()
        conn.close()
        
        return lesson_id
    except Exception as e:
        print(f"数据库保存失败: {e}")
        return None
