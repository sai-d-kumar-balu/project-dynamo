FROM python:3.13-slim-bookworm@sha256:914bf5c12ea40a97a78d8b9bf9267f1b1f3cab69a3d04970024547f23e553a0b

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
