# first add this to pyproject.toml:
[tool.fastapi]
entrypoint = "app.main:app"

# then start fastapi app using any of the following commands:
uv run fastapi run
uv run fastapi dev
