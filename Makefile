clean:	## Очистить .pyc-файлы и __pycache__
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -delete

collectstatic:	## Собрать статические файлы (production)
	uv run manage.py collectstatic --settings=core.settings.production

createsuperuser:	## Создать суперпользователя (development)
	uv run manage.py createsuperuser --settings=core.settings.development

createsuperuser-prod:	## Создать суперпользователя (production)
	uv run manage.py createsuperuser --settings=core.settings.production

help:	## Показать список доступных команд
	@echo ""
	@echo "Доступные команды:"
	@awk 'BEGIN {FS = ":.*##"; printf ""} /^[a-zA-Z_-]+:.*##/ {printf " \033[36m%-20s\033[0m %s\n", $$1, $$2}' $(MAKEFILE_LIST)
	@echo ""

migrate:	## Применить миграции (development)
	uv run manage.py makemigrations --settings=core.settings.development
	uv run manage.py migrate --settings=core.settings.development

migrate-prod:	## Применить миграции (production)
	uv run manage.py migrate --settings=core.settings.production

run:	## Запустить сервер (development)
	uv run python manage.py runserver --settings=core.settings.development

shell:	## Открыть Django shell (development)
	uv run manage.py shell --settings=core.settings.development

shell-prod:	## Открыть Django shell (production)
	uv run manage.py shell --settings=core.settings.production

test:	## Запустить тесты (development)
	uv run manage.py test --settings=core.settings.development

test-prod:	## Запустить тесты (production)
	uv run manage.py test --settings=core.settings.production

to-req: ## Генерация requirements.txt из pyproject.toml
	uv export --no-dev --no-hashes -o requirements.txt
