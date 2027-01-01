# ft
`ft` is a program to find for text in files. It a little bit like [`ripgrep`](https://github.com/BurntSushi/ripgrep), [`fd`](https://github.com/sharkdp/fd).

## How to use

### Installation
1. **Enter** `git clone https://github.com/developerHaneum/ft.git`

2. **Enter** `pip install colorama`

3. **Add** `alias ft="python3 (Cloned directory path)/main.py"`

## Basics to use

### USAGE

#### `ft [OPTIONS] [text] [path]`
This basics form is **find** a string in a file and a string in among the files in the directory.

### OPTIONS

#### `ft -h` or `ft --help`
It prints **help** information.

#### `ft -V` or `ft --version`
It prints the information **version** of `ft`.

#### `ft --encoding ENCODING`
Use a specific Python text encoding when listing or searching files. For
example, to search legacy Korean files or list the files readable as EUC-KR:

```sh
ft --encoding cp949 "찾기" notes.txt
ft --encoding euc-kr "찾기" ./archive
ft --encoding euc-kr '' ./archive
```

The option overrides automatic detection for this invocation. Without it,
`ft` does not try legacy encodings as a fallback.

### ARGS

#### `[text]`
The `[text]` argument is the text you want to find. If your `[text]` argument contains spaces, be sure to include the `'` or `"`  quotes.

#### `[path]`
The `[path]` argument is the file or directory you want to find. If the `[path]` argument contains spaces, be sure to include the `'` or `"` quotes.

If you enter `.` or leave it empty for the `[path]` argument, it will search for the string in files in the current directory.

If you want to leave the `[text]` argument blank and enter only the `[path]` argument, you must enter a space character, such as '', in the `[text]` argument.

If you omit the `[text]` argument and enter only the `[path]` argument, `ft` considers it to be a positional argument, and treats the argument you entered as the [path] argument as the [text] argument.

### Which files does `ft` search?

`ft` skips `.git` directories during recursive searches. It checks the first
8 KiB of each regular file, regardless of its extension. This includes files
such as `Makefile` and `.env`. By default, it reads UTF-8 and recognizes UTF-16
and UTF-32 when a byte order mark is present. Empty files count as text.

Files with invalid encoding or binary control characters in the sample are
skipped. A binary file with a text-only prefix can still look like text.

### Return value of `ft`
#### blank
The file you are looking for is not found.

#### not blank
The file you are looking for is found.

### Return color of `ft`
#### Blue
It mean is **directories** 

#### White
It mean is **files**

## Awards
- 2021 Student Division / Special Prize OSS Development Competition Organizing Committee Chairman's Award
    - View details: https://www.oss.kr/dev_competition_activities/show/d47d0b01-f1f9-4b64-a8f6-aa780f86577b
    - Award Interview Video: https://youtu.be/Y0oLDKCUn4U?si=JdQr68DT0NOAbs-O&t=2158

## Commit Attribution Policy
Every new commit in this repository explicitly declares its authorship using Git trailers:

| Commit Trailer | Meaning |
| :--- | :--- |
| `Written-by: Human` | Purely human-authored code |
| `Assisted-by: <model>` | Primarily human-authored code containing AI-generated snippets |
| `Generated-by: <model> with human modifications` | Primarily AI-generated code modified by human |
| `Generated-by: <model>` | Logic generated entirely by AI |

## Version
Now version: **9.1** (27/01/01)

## License
Copyright &copy; 2021-2027 Cha Haneum

This project is licensed under the MIT License.
