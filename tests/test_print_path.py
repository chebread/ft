import ntpath
import posixpath
import unittest
from unittest.mock import patch

from colorama import Fore, Style

from lib.print_path import print_path


class PrintPathTests(unittest.TestCase):
    def test_uses_native_separators_and_colors_only_the_directory(self):
        for paths, root in [(posixpath, '/work'), (ntpath, r'C:\work')]:
            with self.subTest(root=root), patch('lib.print_path.path', paths):
                with patch('builtins.print') as output:
                    print_path(root, paths.join(root, 'notes'))
                    output.assert_called_once_with('notes')
                    print_path(root, paths.join(root, 'src', 'notes'))
                    directory = paths.join('src', '')
                    output.assert_called_with(
                        f'{Style.BRIGHT}{Fore.CYAN}{directory}{Style.RESET_ALL}notes'
                    )

    def test_windows_path_on_another_drive(self):
        with patch('lib.print_path.path', ntpath), patch('builtins.print') as output:
            print_path(r'C:\work', r'D:\docs\notes')
            output.assert_called_once_with(
                f'{Style.BRIGHT}{Fore.CYAN}D:\\docs\\{Style.RESET_ALL}notes'
            )
