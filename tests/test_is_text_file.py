import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from lib.is_text_file import SAMPLE_SIZE, is_text_file


class TextFileTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def write(self, name, data):
        path = self.root / name
        path.write_bytes(data)
        return path

    def test_text_does_not_need_a_known_extension(self):
        for name in ('Makefile', '.env', 'notes.unknown', 'text.bin'):
            with self.subTest(name=name):
                self.assertTrue(is_text_file(self.write(name, '안녕하세요\n'.encode())))

    def test_empty_file_is_text(self):
        self.assertTrue(is_text_file(self.write('empty', b'')))

    def test_binary_with_text_extension(self):
        for data in (b'abc\x00def', b'\x01\x02\x03', b'\x89PNG\r\n\x1a\n', b'abc\xe2'):
            with self.subTest(data=data):
                self.assertFalse(is_text_file(self.write('fake.txt', data)))

    def test_multibyte_character_crosses_sample_boundary(self):
        data = b'a' * (SAMPLE_SIZE - 1) + '한글'.encode()
        self.assertTrue(is_text_file(self.write('sample', data)))

    def test_incomplete_character_at_end_of_file(self):
        data = b'a' * (SAMPLE_SIZE - 1) + b'\xe2'
        self.assertFalse(is_text_file(self.write('partial.txt', data)))

    def test_missing_and_non_regular_files(self):
        self.assertFalse(is_text_file(self.root / 'missing.txt'))
        self.assertFalse(is_text_file(self.root))
        if hasattr(os, 'mkfifo'):
            pipe = self.root / 'pipe.txt'
            os.mkfifo(pipe)
            self.assertEqual(self.ft(), [])

    def ft(self, *args):
        main = Path(__file__).resolve().parents[1] / 'main.py'
        output = subprocess.check_output(
            [sys.executable, str(main), *args], cwd=self.root, text=True, timeout=5
        )
        return output.splitlines()

    def test_cli_lists_and_searches_by_content(self):
        self.write('Makefile', b'target:\n\techo hello\n')
        self.write('fake.txt', b'hello\x00world')
        self.write('empty', b'')
        self.assertCountEqual(self.ft(), ['Makefile', 'empty'])
        self.assertEqual(self.ft('hello'), ['Makefile'])
        self.assertEqual(self.ft('hello', 'fake.txt'), [])
        self.assertEqual(self.ft('hello', 'Makefile'), ['Makefile'])

    def test_invalid_data_after_sample_does_not_stop_directory_search(self):
        self.write('bad.txt', b'a' * SAMPLE_SIZE + b'\xff')
        self.write('good.txt', b'hello')
        self.assertEqual(self.ft('hello'), ['good.txt'])

    def test_cli_searches_unicode_text_with_a_byte_order_mark(self):
        for encoding in ('utf-8-sig', 'utf-16', 'utf-32'):
            with self.subTest(encoding=encoding):
                self.write('notes', '첫 줄\n찾기\n'.encode(encoding))
                self.assertEqual(self.ft('찾기', 'notes'), ['notes'])
                self.assertEqual(self.ft('찾기'), ['notes'])
