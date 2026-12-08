FROM ubuntu:26.04

RUN dpkg --add-architecture i386 \
    && apt-get update \
    && printf '%s\n' 'steam steam/license note' 'steam steam/question select I AGREE' | debconf-set-selections \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ca-certificates python3 steamcmd:i386 \
    && rm -rf /var/lib/apt/lists/*

RUN useradd --create-home --shell /bin/sh steam \
    && install -d -o steam -g steam /workspace/lega-server/local/servers/linux

COPY start.sh /usr/local/bin/start-linux-dev
RUN sed -i 's/\r$//' /usr/local/bin/start-linux-dev

ENV HOME=/home/steam
USER steam
RUN /usr/games/steamcmd +quit \
    && ln -sfn "$HOME/.local/share/Steam/steamcmd/linux32" "$HOME/.steam/sdk32"

ENTRYPOINT ["/bin/sh", "/usr/local/bin/start-linux-dev"]
