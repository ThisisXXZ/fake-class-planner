#!/usr/bin/env python3
"""
选课网站启动脚本
运行命令：uv run python run.py
"""

from app import app

if __name__ == '__main__':
    print("=" * 50)
    print("      Starting...")
    print("=" * 50)
    print("address:")
    print("  courses: http://localhost:5000/courses")
    print("  schedule: http://localhost:5000/schedule")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)