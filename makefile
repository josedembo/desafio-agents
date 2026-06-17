# Variáveis
COMPOSE = docker compose
APP_URL = http://localhost:8000

.PHONY: up down test re

## Sobe o ambiente completo
up:
	$(COMPOSE) up -d --build

## Para e remove containers, volumes e networks
down:
	$(COMPOSE) down -v --remove-orphans

## Reinicia do zero
re: down up


## Teste mínimo num endpoint FastAPI
test:
	@echo "Aguardando API ficar disponível..."
	@until curl -sf $(APP_URL)/health > /dev/null; do \
		sleep 1; \
	done
	@echo "API disponível. Rodando teste minimo\n"

	@echo "[GET /health]"
	@curl -sf $(APP_URL)/health | python3 -m json.tool && echo "✓ OK" || echo "✗ FALHOU"

	@echo "\n[POST /messages (body JSON)]"
	@curl -sf -X POST $(APP_URL)/messages \
		-H "Content-Type: application/json" \
		-d '{"message":"O que é composição?"}' \
		| python3 -m json.tool && echo "✓ OK" || echo "✗ FALHOU"

## Mostra logs em tempo real
logs:
	$(COMPOSE) logs -f

## Status dos containers
ps:
	$(COMPOSE) ps

## inicializa os containers
start: 
	$(COMPOSE) start


## para a execução  dos containers
stop: 
	$(COMPOSE) stop