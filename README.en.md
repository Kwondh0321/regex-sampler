# regex-sampler

[한국어](README.md)

Run a regular expression across text and report representative matches.

A small, dependency-free Python command-line tool that does one job well:
**sample regex matches**.

## Highlights

- Focused CLI with predictable text output
- Python standard library only at runtime
- Importable core functions for reuse in scripts
- Unit tests and GitHub Actions CI

## Requirements

Python 3.11 or newer.

## Install

~~~bash
git clone https://github.com/Kwondh0321/regex-sampler.git
cd regex-sampler
python -m pip install .
~~~

For an isolated command-line installation, pipx install . also works.

## Quick start

~~~bash
regex-sampler '\\b[A-Z]{2,}\\b' sample.txt --limit 5
~~~

Run regex-sampler --help for every option.

## Development

~~~bash
python -m unittest discover -s tests -v
python regex_sampler.py --help
~~~

## Scope

This repository intentionally stays small. It favors transparent behavior,
standard formats, and composability with shell pipelines over a large
dependency tree or an interactive interface.

## License

MIT
