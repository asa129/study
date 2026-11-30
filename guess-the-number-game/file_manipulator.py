import sys

cmd = sys.argv[1]


def do_reverse(inputpath, outputpath):
    with open(inputpath) as f:
        contents = f.read()
    with open(outputpath, "w") as f:
        f.write(contents[::-1])


def do_copy(inputpath, outputpath):
    with open(inputpath) as f:
        contents = f.read()
    with open(outputpath, "w") as f:
        f.write(contents)


def do_duplicate_contents(inputpath, n):
    with open(inputpath) as f:
        contents = f.read()
    with open(inputpath, "w") as f:
        f.write(contents * n)


def do_replace_string(inputpath, needle, newstring):
    with open(inputpath) as f:
        contents = f.read()
    with open(inputpath, "w") as f:
        f.write(contents.replace(needle, newstring))


if cmd == "reverse":
    do_reverse(sys.argv[2], sys.argv[3])
elif cmd == "copy":
    do_copy(sys.argv[2], sys.argv[3])
elif cmd == "duplicate-contents":
    do_duplicate_contents(sys.argv[2], int(sys.argv[3]))
elif cmd == "replace-string":
    do_replace_string(sys.argv[2], sys.argv[3], sys.argv[4])
