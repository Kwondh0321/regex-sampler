"""정규식을 텍스트에 적용하고 대표 일치 결과와 위치를 보고. / Run a regular expression across text and report representative matches."""

import argparse
import json
import re

def sample(pattern, text, limit=10, ignore_case=False):
    flags = re.IGNORECASE if ignore_case else 0
    matches = []
    for match in re.finditer(pattern, text, flags):
        matches.append({"match": match.group(0), "start": match.start(), "end": match.end(),
                        "groups": list(match.groups())})
        if len(matches) >= limit:
            break
    return matches

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("pattern")
    parser.add_argument("file")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--ignore-case", action="store_true")
    args = parser.parse_args(argv)
    text = open(args.file, encoding="utf-8").read()
    print(json.dumps(sample(args.pattern, text, args.limit, args.ignore_case), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
