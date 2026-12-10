from argparse import ArgumentParser
from filecmp import cmp
from os import environ, link, name as os_name
from pathlib import Path
from re import fullmatch
from shutil import copy2, rmtree
from subprocess import run
from sys import stdout


REPOSITORY = Path(__file__).resolve().parents[1]
PRIVATE_REPOSITORY = REPOSITORY.with_name("lega-private")
GAME = Path("servers/l4d2")
GAME_DIR = Path("left4dead2")
STATE_DIRECTORIES = (
    GAME_DIR / "downloads",
    GAME_DIR / "ems",
    GAME_DIR / "logs",
    GAME_DIR / "addons/sourcemod/data",
    GAME_DIR / "addons/sourcemod/logs",
)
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


def collect_base_files(platform: str) -> dict[Path, Path]:
    public_common, public_platform = base_directories(REPOSITORY / GAME, platform)
    private_common, private_platform = base_directories(PRIVATE_REPOSITORY / GAME, platform)
    files = collect_files(public_common, private_common)
    files.update(collect_files(public_platform, private_platform))
    return files


def collect_profile_files(platform: str, profile: str) -> dict[Path, Path]:
    root = (REPOSITORY / GAME / "profiles" / profile).resolve(strict=True)
    target = root / platform
    if not target.is_dir() and any((root / name).is_dir() for name in ("windows", "linux")):
        raise FileNotFoundError(f"Profile {profile} has no {platform} files")

    files = collect_files(root / "common")
    files.update(collect_files(target, require_files=target.is_dir()))
    if not files:
        raise ValueError(f"Profile {profile} has no inputs for {platform}")
    return files


def instance_plans(platform: str, layout: Path) -> dict[str, dict[Path, Path]]:
    from tomllib import load

    with layout.open("rb") as stream:
        config = load(stream)
    instances = config.get("instances")
    if set(config) != {"instances"} or not isinstance(instances, dict) or not instances:
        raise ValueError(f"{layout}: expected a nonempty [instances] table")
    if not all(fullmatch(r"[1-9][0-9]*", number) for number in instances):
        raise ValueError(f"{layout}: instance numbers must be positive integers")

    base = collect_package_files(platform)
    base.update(collect_base_files(platform))
    plans = {}
    for number in sorted(instances, key=int):
        profiles = instances[number]
        if not isinstance(profiles, list) or not all(
            isinstance(name, str) and fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) for name in profiles
        ):
            raise ValueError(f"Instance {number}: expected a list of profile names")

        files = base.copy()
        for profile in sorted(set(profiles)):
            for path, source in collect_profile_files(platform, profile).items():
                if path in files:
                    raise ValueError(f"Instance {number}: {path} is supplied by both {files[path]} and {source}")
                files[path] = source
        for path in files:
            if any(parent in files for parent in path.parents):
                raise ValueError(f"Instance {number}: a parent directory of {path} is also supplied as a file")
        plans[number] = files
    return plans


def list_instance_plans(plans: dict[str, dict[Path, Path]]) -> None:
    stdout.reconfigure(encoding="utf-8", newline="\n")
    for number, files in plans.items():
        for path, source in sorted(files.items(), key=lambda item: item[0].as_posix()):
            print(f"{number}\t{path.as_posix()}\t{source.relative_to(REPOSITORY.parent).as_posix()}")


def link_shared(source: Path, destination: Path) -> None:
    if os_name != "nt":
        destination.symlink_to(source, target_is_directory=source.is_dir())
    elif source.is_dir():
        run(
            ["pwsh", "-NoProfile", "-Command",
             "New-Item -ItemType Junction -Path $env:LEGA_LINK -Target $env:LEGA_TARGET -ErrorAction Stop | Out-Null"],
            env=environ | {"LEGA_LINK": str(destination), "LEGA_TARGET": str(source)},
            check=True,
        )
    else:
        link(source, destination)


def attach_game(installation: Path, output: Path, state: Path) -> None:
    for source in installation.iterdir():
        if source.name not in {"left4dead2", "steamapps", ".lega-prepared"}:
            link_shared(source, output / source.name)

    game = output / GAME_DIR
    game.mkdir(exist_ok=True)
    for source in (installation / GAME_DIR).iterdir():
        if source.name in {"addons", "cfg", "downloads", "ems", "logs", "console.log", "stats.txt"}:
            continue
        destination = game / source.name
        if destination.is_dir() and source.is_dir():
            for stock_file in collect_files(source):
                target = destination / stock_file
                if not target.is_file():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    link_shared(source / stock_file, target)
        elif not destination.exists():
            if source.is_dir() or source.suffix == ".vpk":
                link_shared(source, destination)
            else:
                copy2(source, destination)

    config = game / "cfg"
    config.mkdir(exist_ok=True)
    for source in (installation / GAME_DIR / "cfg").iterdir():
        if source.is_file() and source.name not in {"server.cfg", "rcon.cfg", "autoexec.cfg", "banned_user.cfg", "banned_ip.cfg"}:
            if not (config / source.name).exists():
                copy2(source, config / source.name)

    for relative in STATE_DIRECTORIES:
        directory = state / relative
        directory.mkdir(parents=True, exist_ok=True)
        (output / relative).parent.mkdir(parents=True, exist_ok=True)
        link_shared(directory, output / relative)


def prepare_instances(platform: str, plans: dict[str, dict[Path, Path]]) -> None:
    installation = (REPOSITORY / "local/servers" / platform).resolve()
    executable = "srcds.exe" if platform == "windows" else "srcds_run"
    if not (installation / executable).is_file() or not (installation / GAME_DIR / "gameinfo.txt").is_file():
        raise FileNotFoundError(f"Install the {platform} server first: {installation}")
    root = REPOSITORY / "local/instances" / platform
    outputs = {number: root / f"lega-{number}" / "run" for number in plans}
    for number, output in outputs.items():
        state = output.with_name("state")
        if output.resolve() != output or state.resolve() != state:
            raise ValueError(f"Instance run path redirects elsewhere: {output}")
        if output.exists() and not output.is_dir():
            raise NotADirectoryError(output)
        for path in plans[number]:
            if any(path.is_relative_to(directory) for directory in STATE_DIRECTORIES):
                raise ValueError(f"Instance {number}: cannot assemble into persistent state: {path}")

    for number, files in plans.items():
        output = outputs[number]
        if output.exists():
            rmtree(output)
        output.mkdir(parents=True)
        for path, source in files.items():
            destination = output / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            copy2(source, destination)
        attach_game(installation, output, output.with_name("state"))
        print(f"Prepared instance {number}: {len(files)} files in {output.relative_to(REPOSITORY)}")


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

    files = collect_package_files(platform)
    files.update(collect_base_files(platform))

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
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--list-public-inputs", action="store_true", help="List public inputs without installing files.")
    mode.add_argument("--plan", type=Path, metavar="LAYOUT", help="List instance inputs from a TOML layout without copying.")
    mode.add_argument("--prepare", type=Path, metavar="LAYOUT", help="Prepare clean instance trees from a shared installation.")
    args = parser.parse_args()
    if args.plan:
        list_instance_plans(instance_plans(args.platform, args.plan))
    elif args.prepare:
        prepare_instances(args.platform, instance_plans(args.platform, args.prepare))
    elif args.list_public_inputs:
        list_public_inputs(args.platform)
    else:
        assemble(args.platform)
