FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY easyrecon.py dns_resolver.py ./
USER 10001:10001

ENTRYPOINT ["python", "easyrecon.py"]
CMD ["--demo"]
