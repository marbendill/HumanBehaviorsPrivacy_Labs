"""Checks that the lab works and that it is cut off. The browser on the lab's screen makes the visits by itself, dumpcap
records them, and each capture is compared with what the guide says you will find.

    docker compose exec desk check

It closes both windows of the lab's screen while it runs. They come back as new when it is done.
"""
import json
import socket
import ssl
import subprocess
import sys
import time
import urllib.request

from desk import BROWSER, PAUSED, START, browser, close_all, stop

CAPTURE, PORT = "/tmp/check.pcapng", 9222
SECRETS = ("cannot+sleep+at+night", "Ada+Sample", "5550142", "User-Agent", "reader=r-2048")
failed = 0


def report(what: str, good, got: object = "") -> None:
    global failed
    print(f"{'PASS' if good else 'FAIL'}  {what}")
    if not good:
        failed += 1
        print("      got: " + str(got).replace("\n", "\n           "))


def output(*command: str) -> str:
    done = subprocess.run(command, capture_output=True, text=True)
    return (done.stdout + done.stderr).strip()


def rows(shown: str, *fields: str) -> list[list[str]]:
    """The packets a display filter shows: these fields of each."""
    done = subprocess.run(["tshark", "-2", "-r", CAPTURE, "-Y", shown, "-T", "fields", *[w for f in fields for w in ("-e", f)]],
                          capture_output=True, text=True, check=True)
    return [line.split("\t") for line in done.stdout.splitlines()]


def names() -> set[str]:
    """Every name that was looked up in the clear."""
    return {name for (name,) in rows("dns.flags.response == 0 and !icmp", "dns.qry.name")}


def hellos() -> list[str]:
    return [name for (name,) in rows("tls.handshake.type == 1", "tls.handshake.extensions_server_name")]


def readable() -> list[str]:
    """Which of the visit's secrets stand readable in the captured bytes, whatever the protocol."""
    data = open(CAPTURE, "rb").read()
    return [word for word in SECRETS if word.encode() in data]


class Capture:
    """Record eth0 while the visits inside the `with` block are made."""

    def __enter__(self):
        self.tool = subprocess.Popen(["dumpcap", "-q", "-p", "-i", "eth0", "-w", CAPTURE], stdout=subprocess.DEVNULL,
                                     stderr=subprocess.PIPE, text=True)
        for line in self.tool.stderr:
            if line.startswith("File:"):  # printed as soon as it records
                break
        time.sleep(1)

    def __exit__(self, *error):
        time.sleep(2)
        self.tool.terminate()
        self.tool.wait()


def press(key: str) -> None:
    subprocess.run(["xdotool", "key", key], check=True)


def write(text: str) -> None:
    subprocess.run(["xdotool", "type", "--delay", "40", text], check=True)


def arrive(address: str) -> None:
    """Wait until the browser shows this page."""
    pages = []
    for _ in range(100):
        try:
            pages = [p["url"] for p in json.load(urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json", timeout=5)) if p["type"] == "page"]
        except OSError:
            pass  # the browser is still starting
        if address in pages:
            time.sleep(1.5)
            return
        time.sleep(0.3)
    raise SystemExit(f"FAIL  the lab's browser did not open {address}. It shows: {pages}")


def fresh(dns_server: str = "") -> None:
    stop(BROWSER)
    browser(dns_server, PORT)
    arrive(START)


def go(address: str) -> None:
    press("ctrl+l")
    write(address)
    press("Return")
    arrive(address)


def visit(scheme: str) -> None:
    """The guide's visit: the home page, the search, the form."""
    site = f"{scheme}://library.example"
    go(f"{site}/")
    press("Tab")
    write("cannot sleep at night")
    press("Return")
    arrive(f"{site}/search?q=cannot+sleep+at+night")
    press("Tab")
    write("Ada Sample")
    press("Tab")
    write("5550142")
    press("Return")
    arrive(f"{site}/hold")


def works() -> None:
    trust = ssl.create_default_context(cafile="/certs/ca.pem")
    pages = [urllib.request.urlopen(f"{scheme}://library.example/", context=trust if scheme == "https" else None).read()
             for scheme in ("http", "https")]
    report("the library gives the same page over HTTP and HTTPS", pages[0] == pages[1], f"{len(pages[0])} and {len(pages[1])} bytes")

    fresh()
    with Capture():
        visit("http")
    report("plain HTTP: the search, the name and the card number can be read", len(readable()) == len(SECRETS), readable())

    fresh()
    with Capture():
        visit("https")
    got = f"readable: {readable()}, looked up: {names()}, Client Hellos: {hellos()}"
    report("HTTPS: none of that can be read", not readable() and len(hellos()) == 3, got)
    report("HTTPS: the lookup and the site's name can still be read",
           names() == {"library.example"} and set(hellos()) == {"library.example"}, got)

    with Capture():
        go("https://library.example/books/naps")
    report("another page in the same browser: no new lookup", not names() and hellos() == ["library.example"], f"{names()} {hellos()}")

    with Capture():
        for book in ("stars", "naps", "stars", "naps"):
            go(f"https://library.example/books/{book}")
    total: dict[str, int] = {}
    for stream, size in rows("tcp", "tcp.stream", "frame.len"):
        total[stream] = total.get(stream, 0) + int(size)
    size = [round(size / 1000) for size in total.values()]
    report("two encrypted pages can be told apart by their sizes",
           len(size) == 4 and max(size[1], size[3]) < 10 and min(size[0], size[2]) > 30, f"kB: {size}")

    fresh("https://dns.example/dns-query")
    with Capture():
        visit("https")
    report("encrypted DNS: the library's lookup is gone, its name in the Client Hello is not",
           names() == {"dns.example"} and hellos().count("library.example") == 3 and "dns.example" in hellos(),
           f"looked up: {names()}, Client Hellos: {hellos()}")


def cut_off() -> None:
    for what, address in (("the internet", "1.1.1.1"), ("the computer that runs Docker", "10.20.15.1")):
        try:
            socket.create_connection((address, 80), timeout=5).close()
            got = "connected"
        except ConnectionRefusedError:
            got = "an answer"
        except OSError:
            got = ""
        report(f"the lab cannot reach {what}", not got, got)
    for name in ("example.com", "host.docker.internal"):
        try:
            got = str(socket.gethostbyname(name))
        except OSError:
            got = ""
        report(f"the name {name} does not exist in the lab", not got, got)
    routes = [line.split() for line in open("/proc/net/route").readlines()[1:]]
    report("the lab has no route out", all(r[1] != "00000000" for r in routes), routes)


print("== the lab is ready")
version = output("wireshark", "--version").splitlines()[0]
report("Wireshark is version 5.0.1", version.startswith("Wireshark 5.0.1"), version)
got = output("/usr/sbin/getcap", "-r", "/opt/wireshark", "/usr/bin")
report("only Wireshark's helper dumpcap may capture", got == "/opt/wireshark/bin/dumpcap cap_net_raw=ep", got)
PAUSED.touch()
try:
    close_all()
    print("== the lab works (watch the lab's screen: the browser drives itself)")
    works()
finally:
    close_all()
    PAUSED.unlink(missing_ok=True)
print("== the lab is cut off")
cut_off()
print(f"{failed} check(s) failed" if failed else "all checks passed")
sys.exit(1 if failed else 0)
