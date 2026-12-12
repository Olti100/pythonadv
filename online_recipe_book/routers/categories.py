import sqlite3
from typing import List
from streamlit import status
from models.category import Category, CategoryCreate
from fastapi import APIRouter, HTTPException

router = APIRouter()
@router.get('/categories/', response_model = List[Category])
def read_categories():
    conn = get_db_conn()
    cursor = conn.cursor()
    cursor.ex('''SELECT * FROM categories''')
    categories = cursor.fetchall()
    conn.close
    category_list = [{id:i[0], name: i[1]}return category_list for i in categroies]