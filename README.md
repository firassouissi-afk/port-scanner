# Port Scanner

A multithreaded TCP port checker with optional banner collection, restricted to the local machine.

## Features

- Concurrent TCP connect checks
- Optional short service-banner read
- Hard restriction to `127.0.0.1` or `localhost`

## Tech stack

Python 3.10+ standard library (`socket`, `concurrent.futures`).

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py 8000-8010 --banner
```

There is no target-host option: every connection is made to `127.0.0.1`. Omit `--banner` for a connect-only check.

## How it works

Worker threads attempt a short TCP connection to each selected port on loopback. Open connections are listed; banner reads are capped and time out quickly.

## Project structure

```text
14-port-scanner/
├── main.py
└── tests/
    └── test_scanner.py
```

## Running the tests

```console
python -m pytest
```

## Safety

**Use scanning tools only on systems and networks you own or have explicit permission to test.** This implementation deliberately restricts scanning to the local loopback host.

## Possible improvements

- Add service-name lookup and structured output
- Add configurable timeouts

## License (MIT)

See [LICENSE](LICENSE).
