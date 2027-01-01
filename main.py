import argparse
import io
import os
from colorama import init as colorama_init # pip install colorama

from lib.is_text_file import is_text_file, text_encoding
from lib.print_path import print_path


def text_codec(name):
    """Validate the requested encoding once, before walking the directory."""
    try:
        with io.TextIOWrapper(io.BytesIO(), encoding=name) as stream:
            return stream.encoding
    except (LookupError, ValueError) as error:
        raise argparse.ArgumentTypeError(f"invalid text encoding: {name}") from error


def matches(path, query, encoding=None):
    if not query:
        return is_text_file(path, encoding)

    encoding = text_encoding(path, encoding)
    if encoding is None:
        return False

    try:
        with open(path, encoding=encoding) as stream:
            return any(query in line for line in stream)
    except (OSError, UnicodeError):
        # The file may have changed or contain invalid data beyond the sample.
        return False


colorama_init()
parser = argparse.ArgumentParser(prog='ft', description='ft is a program to find for text in files.')
parser.usage = "ft [OPTIONS] [text] [path]"

parser.add_argument('search_string', nargs='?', type=str, default='', help="string to search") # 코드 작성한 순서대로 '위치 인수'의 위치가 됨
parser.add_argument('search_path', nargs='?', type=str, default='.', help='path to search')
parser.add_argument(
    '--encoding', type=text_codec,
    help='read files using a specific encoding (e.g. cp949 or euc-kr)',
)
parser.add_argument('-V', '--version', action='version', version='%(prog)s 9.1')


args = parser.parse_args()
search_string_arg, search_path_arg = str(args.search_string), str(args.search_path) # tuple unpacking

current_path = os.getcwd()
search_path = current_path if search_path_arg == '.' else\
    (search_path_arg if os.path.exists(f"{search_path_arg}") else current_path)
# 찾는 디렉토리/파일이 존재하지 않으면 현재 디렉토리 기준으로 검색
# search_path는 파일/디렉토리임
if os.path.isfile(search_path):
    if matches(search_path, search_string_arg, args.encoding):
        print_path(current_path, search_path)
else:
    for root, directories, files in os.walk(search_path):
        if '.git' in directories:
            directories.remove('.git')
        for name in files:
            path = os.path.join(root, name)
            if matches(path, search_string_arg, args.encoding):
                print_path(current_path, path)
