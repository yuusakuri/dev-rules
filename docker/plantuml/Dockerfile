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

ADD --checksum=sha256:aa4a1d06f8911c4b842beff4828dd955be431692b631a312d04c0e9fab9581de \
  https://github.com/plantuml/plantuml/releases/download/v1.2026.9/plantuml-1.2026.9.jar \
  /opt/plantuml/plantuml.jar
RUN chmod 644 /opt/plantuml/plantuml.jar

WORKDIR /data
ENTRYPOINT ["java", "-Djava.awt.headless=true", "-jar", "/opt/plantuml/plantuml.jar"]
