#!/bin/sh
set -o errexit -o nounset

repository=/workspace/lega-server
server="$repository/local/servers/linux"

if [ ! -x "$server/srcds_linux" ]; then
    echo "Install the Linux server first with scripts/install-linux-dev.cmd." >&2
    exit 1
fi

if [ ! -s "$server/.lega-prepared" ]; then
    python3 "$repository/scripts/trim-server.py" "$server"
    rm --force -- "$server/bin/libstdc++.so.6" "$server/bin/libgcc_s.so.1"
    printf 'prepared\n' > "$server/.lega-prepared"
fi

if [ "${1:-}" = "--prepare-game" ]; then
    exit 0
fi

number="${1:?Missing instance number}"
layout=$repository/servers/l4d2/layout.toml
python3 "$repository/scripts/assemble-server.py" linux --prepare "$layout" --instance "$number"

cd "$repository/local/instances/linux/lega-$number/run"
exec ./srcds_run -norestart -console -condebug -strictportbind -game left4dead2 \
    +hostname "\"Lega $number\"" +map "${LEGA_MAP:?Missing start map}"
