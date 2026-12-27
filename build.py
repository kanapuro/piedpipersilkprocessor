"""Build kanapuro_PiedPiper_SilkProcessor_OTG from its DBPF 2.1 resource index."""
import json
from pathlib import Path
from struct import pack, pack_into
from xml.etree import ElementTree
import zlib

ROOT = Path(__file__).resolve().parent


def resource(name):
    path = (ROOT / "resources" / name).resolve()
    if not path.is_relative_to(ROOT / "resources"):
        raise ValueError(f"Invalid path: {name}")
    if name == "strings.json":
        strings = json.loads(path.read_text(encoding="utf-8"))
        records = bytearray()
        size = 0
        for key, text in strings.items():
            encoded = text.encode("utf-8")
            records += pack("<IBH", int(key, 16), 0, len(encoded)) + encoded
            size += len(encoded) + 1
        return pack("<4sHBQHI", b"STBL", 5, 0, len(strings), 0, size) + records
    data = path.read_bytes()
    if path.suffix == ".xml":
        ElementTree.fromstring(data)
    elif path.suffix == ".dds" and not data.startswith(b"DDS "):
        raise ValueError(f"Missing DDS header in {name}")
    return data


def build():
    entries = json.loads((ROOT / "index.json").read_text())
    package = bytearray(96)
    pack_into("<4sII", package, 0, b"DBPF", 2, 1)
    index = bytearray(4)
    keys = set()
    for kind, group, instance, name in entries:
        key = (int(kind, 16), int(group, 16), int(instance[:8], 16), int(instance[8:], 16))
        if key in keys:
            raise ValueError(f"Duplicate resource key for {name}")
        keys.add(key)
        data = resource(name)
        compressed = zlib.compress(data)
        index += pack("<7IHH", *key, len(package), len(compressed) | 0x80000000,
                      len(data), 0x5A42, 1)
        package += compressed
    pack_into("<III", package, 36, len(entries), 0, len(index))
    pack_into("<IQ", package, 60, 3, len(package))
    output = ROOT / "build" / "kanapuro_PiedPiper_SilkProcessor_OTG.package"
    output.parent.mkdir(exist_ok=True)
    output.write_bytes(package + index)
    print(f"Built {output.name} with {len(entries)} resources")


if __name__ == "__main__":
    build()
