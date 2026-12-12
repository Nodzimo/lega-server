FROM ubuntu:26.04

RUN dpkg --add-architecture i386 \
    && apt-get update \
    && printf '%s\n' 'steam steam/license note' 'steam steam/question select I AGREE' | debconf-set-selections \
    && DEBIAN_FRONTEND=noninteractive apt-get install --assume-yes --no-install-recommends \
        ca-certificates python3 steamcmd:i386 \
    && rm --recursive --force /var/lib/apt/lists/*

RUN useradd --create-home --shell /bin/sh steam \
    && install --directory --owner=steam --group=steam \
        /workspace/lega-server/local/servers/linux /workspace/lega-server/local/instances/linux

COPY docker/linux/start.sh /usr/local/bin/start-server
RUN sed --in-place 's/\r$//' /usr/local/bin/start-server

ENV HOME=/home/steam
USER steam
RUN /usr/games/steamcmd +quit \
    && ln --symbolic --force --no-dereference "$HOME/.local/share/Steam/steamcmd/linux32" "$HOME/.steam/sdk32"

COPY scripts/ /workspace/lega-server/scripts/
COPY servers/l4d2/ /workspace/lega-server/servers/l4d2/
RUN python3 /workspace/lega-server/scripts/lib/assemble-server.py linux --list-public-inputs > /dev/null

ENTRYPOINT ["/bin/sh", "/usr/local/bin/start-server"]
