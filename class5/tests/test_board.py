"""4-1 的配套测试：验证留言板的关键行为。

运行方式（在 class5 目录）：
    python -m unittest discover -s tests -v

测试使用临时目录里的数据库，不会动 data/comments.db。
"""

import csv
import sys
import tempfile
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR / "sources" / "python"))

import board  # noqa: E402  需要先加入路径才能导入


class BoardTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test.db"
        self.conn = board.connect(self.db_path)

    def tearDown(self):
        self.conn.close()
        self.temp_dir.cleanup()

    def test_add_and_list(self):
        board.add_comment(self.conn, "小明", "第一条")
        board.add_comment(self.conn, "小红", "第二条")
        rows = board.list_comments(self.conn)
        # 默认按编号倒序，最新的一条在最前面
        self.assertEqual([row["content"] for row in rows], ["第二条", "第一条"])
        self.assertEqual(rows[0]["author"], "小红")

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            board.add_comment(self.conn, "   ", "有正文没作者")
        with self.assertRaises(ValueError):
            board.add_comment(self.conn, "小明", "")
        self.assertEqual(board.list_comments(self.conn), [])

    def test_length_limit(self):
        with self.assertRaises(ValueError):
            board.add_comment(self.conn, "小" * 21, "作者超长")
        with self.assertRaises(ValueError):
            board.add_comment(self.conn, "小明", "正" * 201)

    def test_delete(self):
        new_id = board.add_comment(self.conn, "小明", "待删除")
        self.assertTrue(board.delete_comment(self.conn, new_id))
        self.assertFalse(board.delete_comment(self.conn, new_id))
        self.assertEqual(board.list_comments(self.conn), [])

    def test_search(self):
        board.add_comment(self.conn, "小明", "我想学数据库")
        board.add_comment(self.conn, "小红", "Python 真方便")
        self.assertEqual(len(board.search_comments(self.conn, "数据库")), 1)
        self.assertEqual(len(board.search_comments(self.conn, "小明")), 1)
        self.assertEqual(len(board.search_comments(self.conn, "不存在")), 0)

    def test_count_by_author(self):
        board.add_comment(self.conn, "小明", "一")
        board.add_comment(self.conn, "小明", "二")
        board.add_comment(self.conn, "小红", "三")
        rows = board.count_by_author(self.conn)
        self.assertEqual(rows[0]["author"], "小明")
        self.assertEqual(rows[0]["total"], 2)

    def test_export_csv(self):
        board.add_comment(self.conn, "小明", "导出我")
        csv_path = Path(self.temp_dir.name) / "out.csv"
        path, total = board.export_csv(self.conn, csv_path)
        self.assertEqual(total, 1)
        with open(path, encoding="utf-8-sig", newline="") as file:
            rows = list(csv.reader(file))
        self.assertEqual(rows[0], ["id", "author", "content", "created_at"])
        self.assertEqual(rows[1][2], "导出我")

    def test_persist_after_reconnect(self):
        board.add_comment(self.conn, "小明", "关掉程序也要在")
        self.conn.close()
        self.conn = board.connect(self.db_path)
        rows = board.list_comments(self.conn)
        self.assertEqual(rows[0]["content"], "关掉程序也要在")


if __name__ == "__main__":
    unittest.main()
