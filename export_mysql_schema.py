import mysql.connector
import json
from pathlib import Path

# ==== 1. 配置数据库连接 ====
config = {
    "host": "10.192.71.171",
    "user": "mr_rc",
    "password": "aUoKCLBf5zBfXl3n",
    "database": "mr_rc",
    "port": 3306
}

# ==== 2. 创建输出目录 ====
output_dir = Path("./mysql_schema_export")
output_dir.mkdir(parents=True, exist_ok=True)

# ==== 3. 连接数据库 ====
conn = mysql.connector.connect(**config)
cursor = conn.cursor(dictionary=True)

# ==== 4. 获取所有表名 ====
cursor.execute("SHOW TABLES")
tables = [list(row.values())[0] for row in cursor.fetchall()]

# ==== 5. 遍历表并导出字段结构 ====
export_data = {}

for table in tables:
    cursor.execute(f"SHOW FULL COLUMNS FROM `{table}`")
    columns = cursor.fetchall()
    export_data[table] = [
        {
            "Field": col["Field"],
            "Type": col["Type"],
            "Collation": col.get("Collation"),
            "Null": col["Null"],
            "Key": col["Key"],
            "Default": col["Default"],
            "Extra": col["Extra"],
            "Comment": col["Comment"]
        }
        for col in columns
    ]

# ==== 6. 写入 JSON 文件 ====
json_path = output_dir / "mysql_schema.json"
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(export_data, f, indent=2, ensure_ascii=False)

print(f"✅ 导出完成：{json_path}")
