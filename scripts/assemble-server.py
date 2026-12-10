from argparse import ArgumentParser
from filecmp import cmp
from pathlib import Path
from shutil import copy2
from sys import stdout


REPOSITORY = Path(__file__).resolve().parents[1]
PRIVATE_REPOSITORY = REPOSITORY.with_name("lega-private")
GAME = Path("servers/l4d2")
PACKAGES = ("metamod", "sourcemod", "accelerator")
MANAGED_FILES = (
    Path("left4dead2/cfg/rcon.cfg"),
    Path("left4dead2/addons/sourcemod/configs/admins_simple.ini"),
)
MANAGED_DIRECTORIES = (
    "left4dead2/addons/metamod/bin",
    "left4dead2/addons/sourcemod/bin",
    "left4dead2/addons/sourcemod/configs/sql-init-scripts",
    "left4dead2/addons/sourcemod/extensions",
    "left4dead2/addons/sourcemod/gamedata",
    "left4dead2/addons/sourcemod/plugins",
    "left4dead2/addons/sourcemod/translations",
)


def collect_files(*roots: Path, require_files: bool = False) -> dict[Path, Path]:
    files = {}
    for root in roots:
        previous_count = len(files)
        for source in root.rglob("*"):
            if not source.is_file():
                continue
            relative = source.relative_to(root)
            if relative in files:
                raise ValueError(f"{relative} is supplied by both {files[relative]} and {source}")
            files[relative] = source
        if require_files and len(files) == previous_count:
            raise ValueError(f"No package files in {root}")
    return files


def collect_package_files(platform: str) -> dict[Path, Path]:
    packages = REPOSITORY / GAME / "packages"
    roots = [(packages / name / platform).resolve(strict=True) for name in PACKAGES]
    return collect_files(*roots, require_files=True)


def base_directories(game: Path, platform: str) -> tuple[Path, Path]:
    base = game / "base"
    return (base / "common").resolve(strict=True), base / platform


def list_public_inputs(platform: str) -> None:
    inputs = list(collect_package_files(platform).values())
    for directory in base_directories(REPOSITORY / GAME, platform):
        inputs.extend(collect_files(directory).values())

    stdout.reconfigure(encoding="utf-8", newline="\n")
    for path in sorted(source.relative_to(REPOSITORY).as_posix() for source in inputs):
        print(path)


def assemble(platform: str) -> None:
    server = (REPOSITORY / "local/servers" / platform).resolve()
    if not (server / "left4dead2/gameinfo.txt").is_file():
        raise FileNotFoundError(f"Install the {platform} server first: {server}")

    public_common, public_platform = base_directories(REPOSITORY / GAME, platform)
    private_common, private_platform = base_directories(PRIVATE_REPOSITORY / GAME, platform)

    files = collect_package_files(platform)
    files.update(collect_files(public_common, private_common))
    files.update(collect_files(public_platform, private_platform))

    obsolete = []
    for relative in MANAGED_FILES:
        destination = server / relative
        if relative not in files and destination.is_file():
            if not destination.parent.resolve().is_relative_to(server):
                raise ValueError(f"Managed file is outside the server: {destination}")
            obsolete.append(destination)

    for directory in MANAGED_DIRECTORIES:
        managed = server / directory
        if not managed.resolve().is_relative_to(server):
            raise ValueError(f"Managed directory is outside the server: {managed}")
        for destination in managed.rglob("*"):
            if destination.is_file() and destination.relative_to(server) not in files:
                obsolete.append(destination)

    copied = 0
    for relative, source in files.items():
        destination = server / relative
        if destination.is_file() and cmp(source, destination, shallow=False):
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        copy2(source, destination)
        copied += 1

    for destination in obsolete:
        destination.unlink()

    print(f"Assembled {platform}: {copied} copied, {len(files) - copied} unchanged, {len(obsolete)} removed.")


if __name__ == "__main__":
    parser = ArgumentParser(description="Apply Lega packages and configuration to a stopped L4D2 server.")
    parser.add_argument("platform", choices=("windows", "linux"))
    parser.add_argument("--list-public-inputs", action="store_true", help="List public inputs without installing files.")
    args = parser.parse_args()
    if args.list_public_inputs:
        list_public_inputs(args.platform)
    else:
        assemble(args.platform)
