FROM python:3.12.11-slim@sha256:47ae396f09c1303b8653019811a8498470603d7ffefc29cb07c88f1f8cb3d19f
ARG REVISION
LABEL org.opencontainers.image.source="https://github.com/siren-observer/secretary" \
      org.opencontainers.image.revision="$REVISION" \
      org.opencontainers.image.version="0.4.0"
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY secretary ./secretary
USER 65532:65532
EXPOSE 8081 9080
CMD ["hypercorn", "--bind", "0.0.0.0:9080", "secretary.restate_services:app"]
