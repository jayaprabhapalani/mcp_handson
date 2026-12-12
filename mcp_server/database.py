import sqlite3
from pathlib import Path

project_root=Path(__file__).parent.parent

data_dir=project_root/"data"
db_path=data_dir/"tasks.db"


def init_db() -> None:
    data_dir.mkdir(parents=True,exist_ok=True)
    
    conn=sqlite3.connect(db_path)
    
    try:
        conn.execute(
        """
            CREATE TABLE IF NOT EXISTS tasks(
                task_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                priority TEXT NOT NULL DEFAULT 'medium'
            )
        """
        )
        conn.commit()
        
    finally:
        conn.close()
    

def save_task(task:dict)->None:
    conn=sqlite3.connect(db_path)
    
    try:
        conn.execute("""
                     INSERT INTO tasks(
                         task_id , title, description, status, priority
                     )
                     VALUES(?,?,?,?,?)
        """,
        (
            task["task_id"],
            task["title"],
            task["description"],
            task["status"],
            task["priority"]
        )
        
        )
        
        conn.commit()
    finally:
        conn.close()
        

def update_task_status(task_id:int,status:str) -> dict:
    conn=sqlite3.connect(db_path)
    
    conn.row_factory=sqlite3.Row
    
    # 1. update the task status
    try:
        conn.execute("""
            UPDATE tasks
            SET status=?
            WHERE task_id=?       
        """,
        (
            status,
            task_id
        )
        
        )
        conn.commit()
        
        # 2. fetch the updated task
        updated_task=conn.execute("""
                    SELECT * FROM tasks
                    WHERE task_id=?                
        """,
        (
            task_id,
        )
        
        ).fetchone()
    
    finally:
        conn.close()
    
    if updated_task is None:
        return {"error":f"The task id doesn't exists"}

    return dict(updated_task)
    
    
def get_all_task()-> list[dict]:
    conn=sqlite3.connect(db_path)
    conn.row_factory=sqlite3.Row
    
    cur=conn.cursor()
    
    try:
        all_task=cur.execute(
            """ 
            SELECT * FROM tasks
            ORDER BY task_id ASC
            """
        ).fetchall()
        
    finally:
        cur.close()
        conn.close()
    
    if all_task is None:
        return {"error":f"No task exists"}
    
    return [dict(task) for task in all_task]
        
        
def get_task(task_id:int)-> dict:
    conn=sqlite3.connect(db_path)
    conn.row_factory=sqlite3.Row
    
    cur=conn.cursor()
    
    try:
        row=cur.execute(
            """ 
            SELECT * FROM tasks
            WHERE task_id=?
            """,
            (
                task_id,
            )
        ).fetchone()
        
    finally:
        cur.close()
        conn.close()
    
    if row is None:
        return{"error":f"Task doesn't exist for task_id{task_id}"}

    return dict(row)



if __name__=="__main__":
    print(update_task_status(1,"completed"))
    