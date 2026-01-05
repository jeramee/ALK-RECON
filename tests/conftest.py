import textwrap

def write_text(path, s: str):
    path.write_text(textwrap.dedent(s).lstrip(), encoding="utf-8")
    return path
