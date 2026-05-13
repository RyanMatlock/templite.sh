"""templite.py
"""

import re


def substitute(
        substitutions: dict,
        target: str,
        delim_begin = r'{%',
        delim_end = r'%}',
) -> str:
    for key in substitutions.keys():
        pattern = str(
            f'{delim_begin}' +
            r'\s*' +
            f'{key}' +
            r'\s*' +
            f'{delim_end}'
        )
        target = re.sub(pattern, substitutions[key], target)
    return target

def main():
    print("Hello from templite!")


if __name__ == "__main__":
    main()
