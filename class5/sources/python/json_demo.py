"""1-3 的示例：把留言列表存成 JSON 文件，再读回来。

运行方式（在 class5 目录）：
    python sources/python/json_demo.py
"""

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = BASE_DIR / "data"
JSON_PATH = DATA_DIR / "comments.json"

comments = [
    {"author": "小明", "text": "我学会了JSON"},
    {"author": "小红", "text": "明天练习SQL"},
]


def save(comments, path=JSON_PATH):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(comments, ensure_ascii=False, indent=2)
    path.write_text(text, encoding="utf-8")
    return path


def load(path=JSON_PATH):
    return json.loads(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    path = save(comments)
    restored = load()

    print(f"已写入：{path}")
    print(f"读回 {len(restored)} 条留言")
    for index, item in enumerate(restored, start=1):
        print(f"{index}. {item['author']}：{item['text']}")

    # 文件里的内容长这样，中文没有被转义成 \uXXXX
    print("\n文件片段：")
    print(path.read_text(encoding="utf-8")[:120])
