"""What the lab's servers received: their own count of every page load, to compare with the developer tools.

    docker compose exec browser received
"""
import json
import urllib.request

SERVERS = ("recipes", "trails", "filenook", "tallowick", "larkspan", "bidwick", "printmoss")


def ask(address: str, method: str = "GET") -> bytes:
    return urllib.request.urlopen(urllib.request.Request(address, method=method), timeout=5).read()


def reset() -> None:
    """Empty every server's log and start its counters over."""
    for server in SERVERS:
        ask(f"http://{server}/reset", "POST")


def log() -> list[dict]:
    """Every request to a site or company of the lab since the last reset, oldest first."""
    requests = [r for server in SERVERS for r in json.loads(ask(f"http://{server}/log"))]
    return sorted((r for r in requests if "." in r["host"]), key=lambda r: r["t"])


def registered(host: str) -> str:
    """The part of a name that is registered: in this lab always the last two parts."""
    return ".".join(host.split(".")[-2:])


def tally() -> list[str]:
    """One line for each page load. It counts by registered name, so it does not see through an alias either."""
    loads = []
    for request in log():
        if request["path"] == "/":
            loads.append((request["host"], []))
        if loads:
            loads[-1][1].append(registered(request["host"]))
    lines = []
    for site, hosts in loads:
        others = [h for h in hosts if h != site]
        lines.append(f"{site}: {len(hosts)} requests received, {len(others)} by other domains: "
                     + (", ".join(f"{d} {others.count(d)}" for d in sorted(set(others))) or "none"))
    return lines


if __name__ == "__main__":
    print("\n".join(tally()) or "nothing yet: open a site in the lab's browser first")
