FROM python:3.12-slim
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project
COPY . .
RUN useradd -m lab && chown -R lab:lab /app
USER lab
RUN .venv/bin/python run_lab.py
EXPOSE 8501
CMD ["/app/.venv/bin/streamlit", "run", "app.py", "--server.address=0.0.0.0"]
