"""Read one Seedance prompt from stdin and compare its 《@…》 names verbatim."""
from argparse import ArgumentParser
from collections import Counter
import re
import sys

# Check bracketed references everywhere and bare references at the start of
# a line or list item. An @ inside dialogue or an email is not a bare tag.
TAG_START = re.compile(r"《\s*[@＠]|^\s*(?:[-*+•]|\d+[.、])?\s*[@＠]")


def check_names(prompt: str, selected: list[str]) -> list[str]:
    """Compare the intended names for this prompt only, without rewriting text."""
    counts = Counter(selected)
    errors = [f"选用清单重名，需核对版本或用途：{name!r}"
              for name, count in counts.items() if count > 1]
    # A title such as A01《晚风》片头.wav can itself contain book marks.
    tags = sorted((f"《@{name}》" for name in counts if name.strip()), key=len, reverse=True)
    seen = set()
    for number, line in enumerate(prompt.splitlines(), 1):
        end = 0
        for match in TAG_START.finditer(line):
            pos = match.start()
            if pos < end:
                continue
            exact = next((tag for tag in tags if line.startswith(tag, pos)), None)
            if exact:
                seen.add(exact[2:-1])
                end = pos + len(exact)
                continue
            other = re.match(r"《@([^《》]+)》", line[pos:])
            if other and other[1].strip():
                errors.append(f"第 {number} 行与选用清单不符：{other[1]!r}")
            else:
                errors.append(f"第 {number} 行引用格式不完整或符号有误")
    errors.extend(f"本条缺少引用：{name!r}" for name in counts if name not in seen)
    return errors


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="+", help="本条应引用的资产原名，每个名称传一次")
    args = parser.parse_args()
    problems = check_names(sys.stdin.read(), args.names)
    if problems:
        print(*problems, sep="\n")
        sys.exit(1)
    print(f"本条 {len(args.names)} 个资产名称逐字匹配")
