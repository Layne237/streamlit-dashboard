#!/usr/bin/env bash
set -euo pipefail

# Environment variables for the Docker image path and version tag
# (can be overridden from the environment, e.g. DOCKER_USER_PATH=layne237/data-apps ./build_and_push.sh)
DOCKER_USER_PATH="${DOCKER_USER_PATH:-4techcameroun/hca2026}"
VERSION_TAG="${VERSION_TAG:-SMV1}"

# Derived image reference
IMAGE="${DOCKER_USER_PATH}:${VERSION_TAG}"

echo "Building Docker image: ${IMAGE}"
docker build -t "${IMAGE}" .

echo "Pushing Docker image: ${IMAGE}"
docker push "${IMAGE}"

echo "Done: ${IMAGE}"
