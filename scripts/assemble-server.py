from argparse import ArgumentParser
from filecmp import cmp
from pathlib import Path
from shutil import copy2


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


def collect_files(*roots: Path) -> dict[Path, Path]:
    files = {}
    for root in roots:
        for source in root.rglob("*"):
            if not source.is_file():
                continue
            relative = source.relative_to(root)
            if relative in files:
                raise ValueError(f"{relative} is supplied by both {files[relative]} and {source}")
            files[relative] = source
    return files


def assemble(platform: str) -> None:
    public = REPOSITORY / GAME
    private = PRIVATE_REPOSITORY / GAME
    server = (REPOSITORY / "local/servers" / platform).resolve()
    if not (server / "left4dead2/gameinfo.txt").is_file():
        raise FileNotFoundError(f"Install the {platform} server first: {server}")

    packages = [(public / "packages" / name / platform).resolve(strict=True) for name in PACKAGES]
    public_base = (public / "base/common").resolve(strict=True)
    private_base = (private / "base/common").resolve(strict=True)

    files = collect_files(*packages)
    files.update(collect_files(public_base, private_base))
    files.update(collect_files(public / "base" / platform, private / "base" / platform))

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
    assemble(parser.parse_args().platform)
