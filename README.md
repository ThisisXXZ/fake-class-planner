# 选课网站（本地简化版）

基于 Flask 的选课管理系统，支持课程浏览、搜索、选课和日程管理。仅保留本地运行说明。

## 本地运行（最简）
1. 安装 Python 3.11（`.python-version` 已指定）。可选：安装 [uv](https://github.com/astral-sh/uv) 以简化依赖管理。
2. 克隆仓库并进入项目根目录，确保 `data/2025-26_class_timetable_20250806.xlsx` 位于 `data/`。
3. 安装依赖并启动：
   - 用 uv：`uv sync && uv run python run.py`
   - 用 venv：`python -m venv .venv && source .venv/bin/activate && pip install "flask>=3.1.1" "pandas>=2.3.1" "openpyxl>=3.1.5" && python run.py`
   - 直接装到全局：`bash run_local.sh`（脚本会在 base 环境 pip 安装后直接启动）
4. 打开浏览器：
   - 课程浏览: `http://localhost:5000/courses`
   - 我的日程: `http://localhost:5000/schedule`

## 主要功能
- 学期切换：第一学期、第二学期、暑期学期
- 课程搜索与院系筛选
- Subclass 自动标记（A/B/C...）
- 课程详情展示与选课
- 日程表：30 分钟粒度、跨时间格布局、冲突提示、课程块交互管理

## 数据说明
- COURSE CODE: 课程代码（同代码可有多个条目）
- CLASS SECTION: `1X`=Sem1，`2X`=Sem2，`SX`=Summer
- Entry = Subclass: 每行代表一个 subclass
- 时间字段: MON-SUN + START TIME + END TIME
- 其他: 课程名称、院系、授课教师、场地等

## 技术栈
- 后端: Flask
- 前端: Bootstrap 5, jQuery
- 数据处理: Pandas, openpyxl
- 包管理: uv（可选）
