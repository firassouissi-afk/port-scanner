"""Check TCP ports on the local loopback host only."""

from __future__ import annotations

import argparse
import socket
from concurrent.futures import ThreadPoolExecutor


def parse_ports(specification: str) -> list[int]:
    """Parse a single port or inclusive range."""
    try:
        parts = specification.split("-", maxsplit=1)
        start = int(parts[0])
        end = int(parts[-1])
    except ValueError as error:
        raise ValueError("Ports must be a number or range such as 8000-8010.") from error
    if not 1 <= start <= end <= 65535 or end - start > 10000:
        raise ValueError("Port range must be within 1..65535 and at most 10001 ports.")
    return list(range(start, end + 1))


def check_port(port: int, banner: bool = False) -> tuple[int, str] | None:
    """Connect to a local TCP port and optionally read a bounded banner."""
    try:
        with socket.create_connection(("127.0.0.1", port), timeout=0.25) as connection:
            response = ""
            if banner:
                connection.settimeout(0.25)
                try:
                    response = connection.recv(256).decode("utf-8", errors="replace").strip()
                except TimeoutError:
                    pass
            return port, response
    except OSError:
        return None


def scan_local(ports: list[int], banner: bool = False) -> list[tuple[int, str]]:
    """Scan only loopback using a bounded thread pool."""
    with ThreadPoolExecutor(max_workers=min(64, max(1, len(ports)))) as pool:
        results = pool.map(lambda port: check_port(port, banner), ports)
    return [result for result in results if result is not None]


def main() -> None:
    """Run the loopback scanner."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ports", help="port or range, e.g. 8000-8010")
    parser.add_argument("--banner", action="store_true")
    args = parser.parse_args()
    try:
        for port, banner in scan_local(parse_ports(args.ports), args.banner):
            print(f"{port}/tcp open" + (f" - {banner}" if banner else ""))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
