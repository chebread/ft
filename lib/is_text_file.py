import codecs
import os
import re


SAMPLE_SIZE = 8192
# Allow common whitespace, but reject NUL and other binary control characters.
_BINARY_CONTROLS = re.compile(r'[\x00-\x08\x0e-\x1f\x7f]')


def text_encoding(filepath, encoding=None):
    """Check the selected or detected encoding, returning None for non-text files."""
    # Opening a FIFO while walking a directory can block indefinitely.
    if not os.path.isfile(filepath):
        return None

    try:
        with open(filepath, 'rb') as stream:
            sample = stream.read(SAMPLE_SIZE + 1)
    except OSError:
        return None

    if encoding is None:
        # A little-endian UTF-32 BOM starts with the UTF-16 BOM.
        if sample.startswith((codecs.BOM_UTF32_LE, codecs.BOM_UTF32_BE)):
            encoding = 'utf-32'
        elif sample.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
            encoding = 'utf-16'
        elif sample.startswith(codecs.BOM_UTF8):
            encoding = 'utf-8-sig'
        else:
            encoding = 'utf-8'

    # A character may straddle the sample boundary, but not the end of the file.
    decoder = codecs.getincrementaldecoder(encoding)()
    try:
        text = decoder.decode(sample[:SAMPLE_SIZE], final=len(sample) <= SAMPLE_SIZE)
    except UnicodeError:
        return None
    return None if _BINARY_CONTROLS.search(text) else encoding


def is_text_file(filepath, encoding=None):
    return text_encoding(filepath, encoding) is not None
