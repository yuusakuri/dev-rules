FROM gotenberg/gotenberg:9.16.0-libreoffice

USER root
RUN apt-get update \
  && apt-get install --no-install-recommends -y python3 python3-lxml \
  && rm -rf /var/lib/apt/lists/*

RUN --mount=type=bind,source=docker/word-to-pdf/install-monaspace.sh,target=/tmp/install-monaspace.sh \
  sh /tmp/install-monaspace.sh

COPY tools/word-to-pdf /opt/dev-rules/tools/word-to-pdf
USER gotenberg
