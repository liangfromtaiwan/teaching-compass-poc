"""
數據初始化腳本
執行此腳本來創建和填充數據庫
"""
import sys
import os

# 添加專案根目錄到 Python 路徑
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.db_manager import initialize_database


if __name__ == "__main__":
    print("=" * 60)
    print("Teaching Compass - 數據庫初始化")
    print("=" * 60)
    print()
    
    initialize_database()
    
    print()
    print("=" * 60)
    print("初始化完成！現在可以運行: streamlit run app.py")
    print("=" * 60)
