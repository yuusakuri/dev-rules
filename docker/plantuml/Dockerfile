FROM ubuntu:26.04

RUN apt-get update \
  && apt-get install --no-install-recommends -y fonts-noto-cjk graphviz openjdk-21-jre-headless \
  && rm -rf /var/lib/apt/lists/*

ADD --checksum=sha256:aa4a1d06f8911c4b842beff4828dd955be431692b631a312d04c0e9fab9581de \
  https://github.com/plantuml/plantuml/releases/download/v1.2026.9/plantuml-1.2026.9.jar \
  /opt/plantuml/plantuml.jar
RUN chmod 644 /opt/plantuml/plantuml.jar

WORKDIR /data
ENTRYPOINT ["java", "-jar", "/opt/plantuml/plantuml.jar"]
