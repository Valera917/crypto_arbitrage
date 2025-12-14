.PHONY: help build push deploy clean logs

# Variables
IMAGE_NAME = crypto-arbitrage-api
IMAGE_TAG = latest
REGISTRY = your-registry.io
NAMESPACE = crypto-arbitrage

help:
	@echo "Crypto Arbitrage Monitoring System - Build & Deploy"
	@echo ""
	@echo "Available targets:"
	@echo "  build          - Build Docker image"
	@echo "  push           - Push image to registry"
	@echo "  deploy-local   - Deploy with Docker Compose"
	@echo "  deploy-k8s     - Deploy to Kubernetes"
	@echo "  clean          - Clean up containers and volumes"
	@echo "  logs           - Show application logs"
	@echo "  test           - Run tests"
	@echo "  metrics        - Open Prometheus"
	@echo "  dashboard      - Open Grafana dashboard"

# Docker Commands
build:
	@echo "Building Docker image..."
	docker build -t $(IMAGE_NAME):$(IMAGE_TAG) .
	@echo "Build complete!"

push: build
	@echo "Tagging and pushing to registry..."
	docker tag $(IMAGE_NAME):$(IMAGE_TAG) $(REGISTRY)/$(IMAGE_NAME):$(IMAGE_TAG)
	docker push $(REGISTRY)/$(IMAGE_NAME):$(IMAGE_TAG)
	@echo "Push complete!"

# Docker Compose Commands
deploy-local:
	@echo "Deploying with Docker Compose..."
	docker-compose up -d
	@echo "Services started!"
	@echo "API: http://localhost:8000"
	@echo "Prometheus: http://localhost:9090"
	@echo "Grafana: http://localhost:3001"

stop-local:
	@echo "Stopping Docker Compose services..."
	docker-compose down

restart-local:
	@echo "Restarting services..."
	docker-compose restart

# Kubernetes Commands
deploy-k8s:
	@echo "Deploying to Kubernetes..."
	kubectl apply -f k8s/configmap.yaml
	kubectl apply -f k8s/mongodb.yaml
	kubectl apply -f k8s/redis.yaml
	kubectl apply -f k8s/deployment.yaml
	@echo "Deployment complete!"
	@echo "Checking pod status..."
	kubectl get pods -n $(NAMESPACE)

update-k8s:
	@echo "Updating Kubernetes deployment..."
	kubectl rollout restart deployment/crypto-arbitrage-api -n $(NAMESPACE)
	kubectl rollout status deployment/crypto-arbitrage-api -n $(NAMESPACE)

scale-k8s:
	@echo "Scaling deployment to 5 replicas..."
	kubectl scale deployment/crypto-arbitrage-api --replicas=5 -n $(NAMESPACE)

# Kubernetes Info Commands
k8s-pods:
	kubectl get pods -n $(NAMESPACE) -o wide

k8s-services:
	kubectl get services -n $(NAMESPACE)

k8s-logs:
	kubectl logs -f -l app=crypto-arbitrage -n $(NAMESPACE)

k8s-describe:
	kubectl describe deployment crypto-arbitrage-api -n $(NAMESPACE)

# Monitoring Commands
metrics:
	@echo "Opening Prometheus..."
	@open http://localhost:9090 || xdg-open http://localhost:9090

dashboard:
	@echo "Opening Grafana..."
	@echo "Username: admin"
	@echo "Password: admin"
	@open http://localhost:3001 || xdg-open http://localhost:3001

# Cleanup Commands
clean:
	@echo "Cleaning up..."
	docker-compose down -v
	docker system prune -f
	@echo "Cleanup complete!"

clean-k8s:
	@echo "Cleaning up Kubernetes resources..."
	kubectl delete namespace $(NAMESPACE)

# Development Commands
dev:
	@echo "Starting development server..."
	uvicorn main:app --reload --host 0.0.0.0 --port 8000

test:
	@echo "Running tests..."
	pytest tests/ -v

logs:
	docker-compose logs -f api

# Database Commands
mongo-shell:
	docker-compose exec mongodb mongo crypto_arbitrage

redis-cli:
	docker-compose exec redis redis-cli

# Backup Commands
backup-db:
	@echo "Backing up MongoDB..."
	docker-compose exec mongodb mongodump --out /tmp/backup
	docker-compose cp mongodb:/tmp/backup ./backups/$(shell date +%Y%m%d_%H%M%S)
	@echo "Backup complete!"

# Monitoring Setup
setup-monitoring:
	@echo "Setting up Prometheus and Grafana..."
	kubectl apply -f monitoring/prometheus-config.yaml
	kubectl apply -f monitoring/grafana-config.yaml
	@echo "Monitoring setup complete!"