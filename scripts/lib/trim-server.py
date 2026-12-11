import argparse
import re
import zlib
from contextlib import ExitStack
from dataclasses import dataclass, replace
from hashlib import sha256
from itertools import groupby
from pathlib import Path
from struct import Struct
from tempfile import TemporaryDirectory

PACKAGES = ("left4dead2", "left4dead2_dlc1", "left4dead2_dlc2", "left4dead2_dlc3", "update")
VIDEOS = {
    "left4dead2/media": (
        "l4d2_intro.bik", "l4d2_intro.mov", "l4d2_intro_lv.mov", "l4d2_upsell.bik",
        "valve.bik", "valve.mov", "valve_xbox_legals.bik",
        *(f"l4d2_background{number:02}.{extension}"
          for number in range(1, 6) for extension in ("bik", "mov")),
        *(f"valve_l4d2_rating_{region}.mov"
          for region in ("bbfc", "bbfcpegi", "cero", "esrb", "oflc", "pegi", "usk")),
    ),
    "left4dead2_lv/media": ("l4d2_intro_lv.bik",),
}
VPK_SIGNATURE = 0x55AA1234
INLINE_ARCHIVE = 0x7FFF
HEADER = Struct("<III")
ENTRY = Struct("<IHHIIH")
CHUNK_NAME = re.compile(r"pak01_[0-9]{3}\.vpk")


# noinspection class-has-no-init
@dataclass(frozen=True)
class Entry:
    # VPK path components can contain bytes outside UTF-8.
    extension: bytes
    directory: bytes
    name: bytes
    crc: int
    archive: int
    offset: int
    size: int
    preload: bytes


def read_index(index: Path) -> tuple[int, list[Entry]]:
    with index.open("rb") as stream:
        signature, version, tree_size = HEADER.unpack(stream.read(HEADER.size))
        if (signature, version) != (VPK_SIGNATURE, 1):
            raise ValueError(f"{index}: expected a VPK v1 directory")
        tree = stream.read(tree_size)

    position = 0

    def read_string() -> bytes:
        nonlocal position
        end = tree.index(b"\0", position)
        value = tree[position:end]
        position = end + 1
        return value

    entries = []
    while extension := read_string():
        while directory := read_string():
            while name := read_string():
                crc, preload_size, archive, offset, size, marker = ENTRY.unpack_from(tree, position)
                position += ENTRY.size
                if marker != 0xFFFF:
                    raise ValueError(f"{index}: invalid VPK entry {name!r}")
                preload = tree[position:position + preload_size]
                entries.append(Entry(extension, directory, name, crc, archive, offset, size, preload))
                position += preload_size

    if position != tree_size:
        raise ValueError(f"{index}: invalid VPK directory length")
    return HEADER.size + tree_size, entries


def write_index(index: Path, entries: list[Entry], inline_data: bytearray) -> None:
    tree = bytearray()
    for extension, matching_extension in groupby(entries, key=lambda item: item.extension):
        tree.extend(extension + b"\0")
        for directory, matching_directory in groupby(matching_extension, key=lambda item: item.directory):
            tree.extend(directory + b"\0")
            for entry in matching_directory:
                tree.extend(entry.name + b"\0")
                tree.extend(ENTRY.pack(
                    entry.crc, len(entry.preload), entry.archive, entry.offset, entry.size, 0xFFFF,
                ))
                tree.extend(entry.preload)
            tree.append(0)
        tree.append(0)
    tree.append(0)
    with index.open("xb") as stream:
        stream.write(HEADER.pack(VPK_SIGNATURE, 1, len(tree)))
        stream.write(tree)
        stream.write(inline_data)


def chunk_path(index: Path, archive: int) -> Path:
    return index.with_name(f"pak01_{archive:03d}.vpk")


def read_payloads(index: Path, tree_end: int, entries: list[Entry]):
    with ExitStack() as stack:
        streams = {}
        for entry in entries:
            data = b""
            if entry.size:
                if entry.archive not in streams:
                    path = index if entry.archive == INLINE_ARCHIVE else chunk_path(index, entry.archive)
                    streams[entry.archive] = stack.enter_context(path.open("rb"))
                stream = streams[entry.archive]
                base = tree_end if entry.archive == INLINE_ARCHIVE else 0
                stream.seek(base + entry.offset)
                data = stream.read(entry.size)
            if len(data) != entry.size or zlib.crc32(data, zlib.crc32(entry.preload)) != entry.crc:
                raise ValueError(f"{index}: invalid payload for {entry.directory!r}/{entry.name!r}")
            yield entry, data


def repack(source: Path, destination: Path) -> bool:
    tree_end, entries = read_index(source)
    retained = [entry for entry in entries if entry.extension.lower() != b"vtf"]
    if len(retained) == len(entries):
        return False

    destination.parent.mkdir()
    rebuilt = []
    fingerprints = []
    new_offsets = {}
    inline_data = bytearray()
    with ExitStack() as stack:
        chunks = {}
        for entry, data in read_payloads(source, tree_end, retained):
            fingerprints.append(sha256(data).digest())
            region = (entry.archive, entry.offset, entry.size)
            if not data:
                offset = 0
            elif region in new_offsets:
                offset = new_offsets[region]
            elif entry.archive == INLINE_ARCHIVE:
                offset = len(inline_data)
                inline_data.extend(data)
            else:
                if entry.archive not in chunks:
                    chunk = chunk_path(destination, entry.archive)
                    chunks[entry.archive] = stack.enter_context(chunk.open("xb"))
                stream = chunks[entry.archive]
                offset = stream.tell()
                stream.write(data)
            new_offsets[region] = offset
            rebuilt.append(replace(entry, offset=offset))

    write_index(destination, rebuilt, inline_data)
    new_tree_end, actual = read_index(destination)
    if actual != rebuilt:
        raise ValueError(f"{destination}: rebuilt index differs")
    for (_, data), expected in zip(read_payloads(destination, new_tree_end, actual), fingerprints):
        if sha256(data).digest() != expected:
            raise ValueError(f"{destination}: retained payload differs")
    return True


def replace_package(staged: Path, target: Path) -> int:
    old_chunks = {path.name: path for path in target.iterdir() if CHUNK_NAME.fullmatch(path.name)}
    old_index = target / "pak01_dir.vpk"
    before = old_index.stat().st_size + sum(path.stat().st_size for path in old_chunks.values())
    new_index = staged / old_index.name
    new_chunks = [path for path in staged.iterdir() if CHUNK_NAME.fullmatch(path.name)]
    after = new_index.stat().st_size + sum(path.stat().st_size for path in new_chunks)

    for chunk in new_chunks:
        chunk.replace(target / chunk.name)
        old_chunks.pop(chunk.name, None)
    new_index.replace(old_index)
    for obsolete in old_chunks.values():
        obsolete.unlink()
    return before - after


def main() -> None:
    parser = argparse.ArgumentParser(description="Trim stock videos and VTF textures from a stopped L4D2 server.")
    parser.add_argument("server_directory", type=Path)
    server = parser.parse_args().server_directory.resolve(strict=True)

    saved = 0
    with TemporaryDirectory(prefix=".trim-", dir=server) as temporary:
        staging = Path(temporary)
        rebuilt = []
        for package in PACKAGES:
            source = server / package / "pak01_dir.vpk"
            destination = staging / package / source.name
            if repack(source, destination):
                rebuilt.append(package)

        # Verify every package before changing any installed files.
        for package in rebuilt:
            saved += replace_package(staging / package, server / package)
        for directory, names in VIDEOS.items():
            for name in names:
                video = server / directory / name
                if video.is_file():
                    saved += video.stat().st_size
                    video.unlink()

    print(f"Trim complete. Reclaimed {saved / 2 ** 30:.3f} GiB ({saved:,} bytes).")


if __name__ == "__main__":
    main()
