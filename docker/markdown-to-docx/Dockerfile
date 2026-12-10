FROM ubuntu:26.04

RUN apt-get update \
  && apt-get install --no-install-recommends -y ca-certificates curl pandoc python3 librsvg2-bin \
  && rm -rf /var/lib/apt/lists/*

RUN --mount=type=bind,source=docker/node/install.sh,target=/tmp/install-node.sh \
  sh /tmp/install-node.sh

COPY tools/markdown-to-docx /opt/dev-rules/tools/markdown-to-docx
RUN --mount=type=bind,source=docker/node/install-dependencies.sh,target=/tmp/install-node-dependencies.sh \
  sh /tmp/install-node-dependencies.sh /opt/dev-rules/tools/markdown-to-docx

WORKDIR /data
ENTRYPOINT ["node", "/opt/dev-rules/tools/markdown-to-docx/convert.mjs"]
