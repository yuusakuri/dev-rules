FROM ubuntu:26.04

RUN apt-get update \
  && apt-get install --no-install-recommends -y fonts-noto-cjk imagemagick poppler-utils \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /data
CMD ["pdfinfo", "-v"]
