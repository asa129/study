import sys

import markdown


def convert_markdown_to_html(inputpath, outputpath):
    with open(inputpath, encoding="utf-8") as f:
        contents = f.read()

    html = markdown.markdown(contents)

    with open(outputpath, "w", encoding="utf-8") as f:
        f.write(html)


if len(sys.argv) != 3:
    print("使い方: python3 md_to_html.py <input.md> <output.html>")
    sys.exit(1)

convert_markdown_to_html(sys.argv[1], sys.argv[2])
