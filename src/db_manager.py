"""
數據庫管理器
使用 DuckDB 管理本地數據
"""
import duckdb
from typing import List, Dict, Any, Optional
import os


class DatabaseManager:
    """DuckDB 數據庫管理器"""
    
    def __init__(self, db_path: str = "data/teaching_compass.db", read_only: bool = False):
        """初始化數據庫連接"""
        self.db_path = db_path
        self.read_only = read_only
        self.conn = None
        if not read_only:
            self._ensure_db_directory()
        self.connect()
    
    def _ensure_db_directory(self):
        """確保數據庫目錄存在"""
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir)
    
    def connect(self):
        """連接數據庫"""
        if self.read_only:
            # 只讀模式：使用 access_mode='READ_ONLY'
            self.conn = duckdb.connect(self.db_path, config={'access_mode': 'READ_ONLY'})
            print(f"✓ 連接到數據庫（只讀模式）: {self.db_path}")
        else:
            self.conn = duckdb.connect(self.db_path)
            print(f"✓ 連接到數據庫: {self.db_path}")
    
    def close(self):
        """關閉連接"""
        if self.conn:
            self.conn.close()
            print("✓ 數據庫連接已關閉")
    
    def create_tables(self):
        """創建所有表格"""
        
        # dialogue_data (session level)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS dialogue_data (
                id VARCHAR PRIMARY KEY,
                org_id VARCHAR NOT NULL,
                class_id VARCHAR NOT NULL,
                user_id VARCHAR NOT NULL,
                user_name VARCHAR NOT NULL,
                timestamp TIMESTAMP NOT NULL,
                duration_seconds INTEGER,
                turn_count INTEGER,
                language VARCHAR,
                topic VARCHAR,
                difficulty_level VARCHAR
            )
        """)
        
        # dialogue_turns (turn level)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS dialogue_turns (
                id VARCHAR PRIMARY KEY,
                session_id VARCHAR NOT NULL,
                org_id VARCHAR NOT NULL,
                turn_index INTEGER NOT NULL,
                speaker VARCHAR NOT NULL,
                utterance TEXT NOT NULL,
                timestamp TIMESTAMP NOT NULL,
                word_count INTEGER
            )
        """)
        
        # grammar_analysis (session-level summary)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS grammar_analysis (
                id VARCHAR PRIMARY KEY,
                session_id VARCHAR NOT NULL,
                org_id VARCHAR NOT NULL,
                user_id VARCHAR NOT NULL,
                analyzed_at TIMESTAMP NOT NULL,
                total_errors INTEGER
            )
        """)
        
        # grammar_errors (error details)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS grammar_errors (
                id VARCHAR PRIMARY KEY,
                session_id VARCHAR NOT NULL,
                org_id VARCHAR NOT NULL,
                user_id VARCHAR NOT NULL,
                turn_index INTEGER NOT NULL,
                error_type VARCHAR NOT NULL,
                original TEXT NOT NULL,
                correction TEXT NOT NULL,
                explanation TEXT
            )
        """)
        
        print("✓ 所有表格創建完成")
    
    def insert_data(self, table_name: str, data: List[Dict[str, Any]]):
        """批量插入數據"""
        if not data:
            return
        
        # 清空舊數據
        self.conn.execute(f"DELETE FROM {table_name}")
        
        # 插入新數據
        columns = list(data[0].keys())
        placeholders = ", ".join(["?" for _ in columns])
        column_names = ", ".join(columns)
        
        insert_sql = f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})"
        
        values = [[row[col] for col in columns] for row in data]
        self.conn.executemany(insert_sql, values)
        
        print(f"✓ 插入 {len(data)} 筆數據到 {table_name}")
    
    def query(self, sql: str, params: Optional[tuple] = None) -> List[Dict[str, Any]]:
        """執行查詢並返回結果"""
        if params:
            result = self.conn.execute(sql, params).fetchall()
        else:
            result = self.conn.execute(sql).fetchall()
        
        # 獲取列名
        columns = [desc[0] for desc in self.conn.description]
        
        # 轉換為字典列表
        return [dict(zip(columns, row)) for row in result]
    
    def get_classes(self, org_id: str = "org_langx_demo") -> List[str]:
        """獲取所有班級"""
        sql = """
            SELECT DISTINCT class_id 
            FROM dialogue_data 
            WHERE org_id = ?
            ORDER BY class_id
        """
        results = self.query(sql, (org_id,))
        return [r["class_id"] for r in results]
    
    def get_students(self, class_id: str, org_id: str = "org_langx_demo") -> List[Dict[str, str]]:
        """獲取班級的所有學生"""
        sql = """
            SELECT DISTINCT user_id, user_name
            FROM dialogue_data
            WHERE org_id = ? AND class_id = ?
            ORDER BY user_id
        """
        return self.query(sql, (org_id, class_id))
    
    def get_agent_questions(self, class_id: str, org_id: str = "org_langx_demo") -> List[str]:
        """獲取 AI Agent 問過的所有問題"""
        sql = """
            SELECT DISTINCT t.utterance
            FROM dialogue_turns t
            JOIN dialogue_data d ON t.session_id = d.id
            WHERE t.speaker = 'agent' 
                AND d.class_id = ?
                AND d.org_id = ?
            ORDER BY t.utterance
        """
        results = self.query(sql, (class_id, org_id))
        return [r["utterance"] for r in results]
    
    def get_table_count(self, table_name: str) -> int:
        """獲取表格記錄數"""
        result = self.conn.execute(f"SELECT COUNT(*) as cnt FROM {table_name}").fetchone()
        return result[0] if result else 0


def initialize_database(db_path: str = "data/teaching_compass.db"):
    """初始化數據庫並載入模擬數據"""
    from data.mock_data import get_all_mock_data
    
    # 刪除舊數據庫（如果存在）
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"✓ 刪除舊數據庫: {db_path}")
    
    # 創建新數據庫
    db = DatabaseManager(db_path)
    
    # 創建表格
    db.create_tables()
    
    # 載入模擬數據
    print("\n載入模擬數據...")
    mock_data = get_all_mock_data()
    
    db.insert_data("dialogue_data", mock_data["dialogue_data"])
    db.insert_data("dialogue_turns", mock_data["dialogue_turns"])
    db.insert_data("grammar_analysis", mock_data["grammar_analysis"])
    db.insert_data("grammar_errors", mock_data["grammar_errors"])
    
    # 驗證數據
    print("\n數據驗證:")
    for table in ["dialogue_data", "dialogue_turns", "grammar_analysis", "grammar_errors"]:
        count = db.get_table_count(table)
        print(f"  {table}: {count} 筆")
    
    db.close()
    print("\n✓ 數據庫初始化完成！")


if __name__ == "__main__":
    initialize_database()
