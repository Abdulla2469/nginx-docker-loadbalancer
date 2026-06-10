# nginx-docker-loadbalancer

A Python Flask web application containerized with Docker and load balanced across **3 instances** using **Nginx** (round-robin algorithm).

---

## Architecture

```
Client Request
      │
      ▼
 Nginx (port 80)          ← Single entry point
      │
      ├──▶ flask_app_1 (port 5000)
      ├──▶ flask_app_2 (port 5000)
      └──▶ flask_app_3 (port 5000)
```

Each Flask container returns its hostname in the response, proving which container handled the request. Refreshing the page cycles through all three containers — confirming round-robin load balancing.

---

## Project Structure

```
nginx-docker-loadbalancer/
├── app/
│   ├── app.py               # Flask application
│   ├── Dockerfile           # Container build instructions
│   └── requirements.txt     # Python dependencies
├── nginx/
│   └── nginx.conf           # Nginx load balancer config
├── docker-compose.yml       # Multi-container orchestration
└── README.md
```

---

## Prerequisites

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

---

## How to Run

**1. Clone the repository**
```bash
git clone https://github.com/your-username/nginx-docker-loadbalancer.git
cd nginx-docker-loadbalancer
```

**2. Build and start all containers**
```bash
docker-compose up --build
```

This starts 4 containers:
- `flask_app_1`
- `flask_app_2`
- `flask_app_3`
- `nginx_loadbalancer`

**3. Open your browser**
```
http://localhost
```

---

## How to Verify Load Balancing

Refresh `http://localhost` multiple times. The container hostname in the response will change each time:

```
Hello, this is from Container: a3f9c1b2d4e7   ← flask_app_1
Hello, this is from Container: b7e2d4c1f9a3   ← flask_app_2
Hello, this is from Container: c1d8f3b2e7a9   ← flask_app_3
```

This confirms Nginx is distributing requests evenly using round-robin.

---

## How to Stop

```bash
# Stop containers (Ctrl+C if running attached), then:
docker-compose down

# To also remove images and free disk space:
docker system prune -a
```

---

## Key Concepts Demonstrated

| Concept | Implementation |
|--------|---------------|
| Containerization | Each Flask app runs in its own Docker container |
| Layer caching | `requirements.txt` copied before source code in Dockerfile |
| Service orchestration | Docker Compose manages all 4 containers together |
| Load balancing | Nginx distributes traffic round-robin across 3 backends |
| Internal DNS | Nginx reaches `app1`, `app2`, `app3` via Docker's built-in DNS |
| Single entry point | Only Nginx exposes a host port (80); Flask containers are internal |

---

## Skills Demonstrated

- Docker & Dockerfile best practices
- Nginx reverse proxy and load balancer configuration
- Docker Compose multi-service orchestration
- Python Flask application development
- Container networking and internal DNS resolution

---

## Author

**Vendikatla Abdulla** — EDU TANTR
