#!/usr/bin/env bash
# Use a disposable Linux amd64 runner with Docker Compose, Git, Python 3 and zip.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
out="$PWD/dist"
mkdir -p "$out"
work=$(mktemp -d)
cd "$work"
mkdir kit
cp "$here"/{README.md,compose.yaml,verify.py,requests.json} kit/
system=d2686cd01a52fa1c14a8cc03eed220e63832a294
store=10d36c09ff6e0dac3c098a004821efea81a2b58d
fetch_source() {
  git init -q "$1"
  git -C "$1" fetch --depth=1 "https://github.com/GeorgePlattDemo/$1.git" "$2"
  test "$(git -C "$1" rev-parse FETCH_HEAD)" = "$2"
  git -C "$1" archive FETCH_HEAD | tar -x -C "$1"
  echo .git > "$1/.dockerignore"
}
fetch_source new-system "$system"
fetch_source store-zero "$store"
docker pull node:22-bookworm-slim
base=$(docker image inspect node:22-bookworm-slim --format '{{index .RepoDigests 0}}')
docker build --build-arg BASE="$base" --label org.opencontainers.image.revision="$system" -t stb-system:alcove-v1 -f - new-system <<'EOF'
ARG BASE
FROM ${BASE} AS build
WORKDIR /app
COPY . .
RUN npm ci && npm run build
FROM ${BASE}
WORKDIR /app
COPY --from=build /app/.output ./.output
ENV NODE_ENV=production HOST=0.0.0.0 PORT=8080 STORE_ZERO_ORIGIN=http://store:8091
USER node
CMD ["node",".output/server/index.mjs"]
EOF
docker build --build-arg BASE="$base" --build-arg RELEASE="$store" --label org.opencontainers.image.revision="$store" -t stb-store:alcove-v1 -f - store-zero <<'EOF'
ARG BASE
FROM ${BASE}
ARG RELEASE
WORKDIR /app
COPY package.json ./
COPY src ./src
COPY data ./data
ENV NODE_ENV=production HOST=0.0.0.0 PORT=8091 STORE_ZERO_RELEASE=${RELEASE}
USER node
CMD ["node","src/service/server.mjs"]
EOF
cd kit
printf 'System %s\nStore %s\nNode %s\n' "$system" "$store" "$base" > SOURCES
docker save -o stb-images.tar stb-system:alcove-v1 stb-store:alcove-v1
sha256sum README.md SOURCES compose.yaml verify.py requests.json stb-images.tar > SHA256SUMS
zip -q "$out/Scan-to-Build-Container-Kit.zip" ./*
docker image rm stb-system:alcove-v1 stb-store:alcove-v1
mkdir ../trial
cd ../trial
unzip -q "$out/Scan-to-Build-Container-Kit.zip"
sha256sum -c SHA256SUMS
docker load -i stb-images.tar
export COMPOSE_PROJECT_NAME="alcove-test-$$"
trap 'docker compose logs --tail=25; docker compose down' EXIT
for trial in 1 2; do
  docker compose up -d --wait --wait-timeout 100
  docker compose ps
  test "$(docker network inspect "${COMPOSE_PROJECT_NAME}_lab" --format '{{.Internal}}')" = true
  test "$(docker compose port local-entry 8080)" = 127.0.0.1:8080
  for service in store system; do
    test "$(docker inspect "$(docker compose ps -q "$service")" --format '{{len .NetworkSettings.Networks}}')" = 1
  done
  python3 verify.py
  docker compose down
done
trap - EXIT
cd "$out"
sha256sum Scan-to-Build-Container-Kit.zip > Scan-to-Build-Container-Kit.zip.sha256
