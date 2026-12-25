FROM ubuntu:26.04

ADD --checksum=sha256:6db32832d82839d368181ae730df7d642b0bff161277f0ab6023359d347cca6b \
  https://apt.corretto.aws/corretto.key /usr/share/keyrings/corretto.asc

RUN apt-get update \
  && apt-get install --no-install-recommends -y ca-certificates fonts-noto-cjk graphviz \
  && chmod 644 /usr/share/keyrings/corretto.asc \
  && echo 'deb [signed-by=/usr/share/keyrings/corretto.asc] https://apt.corretto.aws stable main' > /etc/apt/sources.list.d/corretto.list \
  && apt-get update \
  && apt-get install --no-install-recommends -y java-21-amazon-corretto-jdk \
  && rm -rf /var/lib/apt/lists/*

ADD --checksum=sha256:142e5069a773fc7725e339811217f2d81b795ea65098d6fc39f6583ccc2739d4 \
  https://github.com/plantuml/plantuml/releases/download/v1.2026.10/plantuml-gplv2-1.2026.10.jar \
  /opt/plantuml/plantuml.jar
RUN chmod 644 /opt/plantuml/plantuml.jar

WORKDIR /data
ENTRYPOINT ["java", "-Djava.awt.headless=true", "-jar", "/opt/plantuml/plantuml.jar"]
