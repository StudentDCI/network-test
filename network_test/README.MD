# Docker Network Test — Day 1 Exercise

## Objective
Understand how Docker networking works and compare container IP addresses on the **default bridge** vs a **user-defined bridge**.

---

## Files
- `app.py` — simple Python app that prints a message and keeps running.
- `Dockerfile` — containerizes the Python app.

---

## Steps Performed

### 1. Build the image
```bash
docker build -t network-test:latest .

docker run -d --name nettest_default network-test:latest
docker network ls
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' nettest_default
docker network create --driver bridge my_network
docker rm -f nettest_default #172.18.0.2
docker run -d --name nettest_custom --network my_network network-test:latest
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' nettest_custom
docker network inspect bridge #172.18.0.0/16"
docker network inspect my_network #172.18.0.0/16"
