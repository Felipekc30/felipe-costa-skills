"""Cliente DNS mínimo via UDP (A, AAAA, MX, TXT, NS, CNAME) — só stdlib."""
import ipaddress
import secrets
import socket
import struct

QTYPE = {"A": 1, "NS": 2, "CNAME": 5, "MX": 15, "TXT": 16, "AAAA": 28}
RTYPE = {v: k for k, v in QTYPE.items()}


def build_query(name: str, qtype: str, qid: int | None = None) -> bytes:
    qid = secrets.randbits(16) if qid is None else qid
    header = struct.pack(">HHHHHH", qid, 0x0100, 1, 0, 0, 0)
    qname = b"".join(bytes([len(p)]) + p.encode() for p in name.rstrip(".").split(".")) + b"\x00"
    return header + qname + struct.pack(">HH", QTYPE[qtype], 1)


def _read_name(data: bytes, offset: int) -> tuple[str, int]:
    labels, jumped, next_off = [], False, offset
    while True:
        if offset >= len(data):
            break
        length = data[offset]
        if length == 0:
            offset += 1
            if not jumped:
                next_off = offset
            break
        if length & 0xC0 == 0xC0:
            pointer = struct.unpack(">H", data[offset:offset + 2])[0] & 0x3FFF
            if not jumped:
                next_off = offset + 2
            offset, jumped = pointer, True
            continue
        labels.append(data[offset + 1:offset + 1 + length].decode("utf-8", "replace"))
        offset += 1 + length
    return ".".join(labels), next_off


def parse_response(data: bytes) -> list[dict]:
    if len(data) < 12:
        return []
    _qid, _flags, qd, an, _ns, _ar = struct.unpack(">HHHHHH", data[:12])
    offset = 12
    for _ in range(qd):
        _, offset = _read_name(data, offset)
        offset += 4
    records = []
    for _ in range(an):
        if offset >= len(data):
            break
        name, offset = _read_name(data, offset)
        if offset + 10 > len(data):
            break
        rtype, _rclass, ttl, rdlen = struct.unpack(">HHIH", data[offset:offset + 10])
        offset += 10
        rdata_off, rdata = offset, data[offset:offset + rdlen]
        offset += rdlen
        tname = RTYPE.get(rtype, str(rtype))
        value = None
        try:
            if tname == "A" and rdlen == 4:
                value = str(ipaddress.IPv4Address(rdata))
            elif tname == "AAAA" and rdlen == 16:
                value = str(ipaddress.IPv6Address(rdata))
            elif tname in ("CNAME", "NS"):
                value, _ = _read_name(data, rdata_off)
            elif tname == "MX" and rdlen > 2:
                pref = struct.unpack(">H", rdata[:2])[0]
                host, _ = _read_name(data, rdata_off + 2)
                value = f"{pref} {host}"
            elif tname == "TXT":
                parts, i = [], 0
                while i < len(rdata):
                    ln = rdata[i]
                    parts.append(rdata[i + 1:i + 1 + ln].decode("utf-8", "replace"))
                    i += 1 + ln
                value = "".join(parts)
        except Exception:
            value = None
        if value is not None:
            records.append({"name": name, "type": tname, "ttl": ttl, "value": value})
    return records


def query(name: str, qtype: str, server: str = "8.8.8.8", timeout: float = 4.0) -> list[dict]:
    packet = build_query(name, qtype)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(timeout)
        sock.sendto(packet, (server, 53))
        data, _ = sock.recvfrom(4096)
    return [r for r in parse_response(data) if r["type"] == qtype]


def query_all(name: str, server: str = "8.8.8.8", timeout: float = 4.0) -> dict:
    out = {}
    for qtype in ("A", "AAAA", "MX", "TXT", "NS", "CNAME"):
        try:
            out[qtype] = query(name, qtype, server=server, timeout=timeout)
        except OSError as exc:
            out[qtype] = []
            out.setdefault("_errors", {})[qtype] = str(exc)
    return out
