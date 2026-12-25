FROM ubuntu:26.04

RUN apt-get update \
  && apt-get install --no-install-recommends -y ca-certificates curl \
  && rm -rf /var/lib/apt/lists/*

RUN --mount=type=bind,source=docker/node/install.sh,target=/tmp/install-node.sh \
  sh /tmp/install-node.sh

RUN --mount=type=bind,source=docker/chromium/install.sh,target=/tmp/install-chromium.sh \
  sh /tmp/install-chromium.sh
COPY --chmod=755 docker/chromium/launch.sh /usr/local/bin/chromium

ENV PUPPETEER_EXECUTABLE_PATH=/usr/local/bin/chromium \
  HOME=/tmp

COPY tools/mermaid-cli /opt/dev-rules/tools/mermaid-cli
RUN --mount=type=bind,source=docker/node/install-dependencies.sh,target=/tmp/install-node-dependencies.sh \
  sh /tmp/install-node-dependencies.sh /opt/dev-rules/tools/mermaid-cli

WORKDIR /data
ENTRYPOINT ["node", "/opt/dev-rules/tools/mermaid-cli/node_modules/@mermaid-js/mermaid-cli/src/cli.js"]
