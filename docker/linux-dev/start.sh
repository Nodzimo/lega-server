#!/bin/sh
set -o errexit -o nounset

repository=/workspace/lega-server
server="$repository/local/servers/linux"

if [ ! -x "$server/srcds_linux" ]; then
    echo "Install the Linux server first with scripts/install-linux-dev.cmd." >&2
    exit 1
fi

if [ ! -f "$server/.lega-prepared" ]; then
    python3 "$repository/scripts/trim-server.py" "$server"
    touch "$server/.lega-prepared"
fi

python3 "$repository/scripts/assemble-server.py" linux

cd "$server"
exec ./srcds_run -norestart -console -condebug -game left4dead2 -port 27019 \
    +hostname "\"$LEGA_SERVER_NAME\"" +map c1m2_streets
