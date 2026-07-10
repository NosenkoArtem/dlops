FROM python:3.10-slim

WORKDIR /app

# Слои от стабильного к изменчивому, чтобы кэш жил дольше.
# torch тяжёлый и меняется редко, ставим первым.
COPY heavy-requirements.txt .
RUN pip install --no-cache-dir -r heavy-requirements.txt

# Лёгкие зависимости меняются чаще.
COPY light-requirements.txt .
RUN pip install --no-cache-dir -r light-requirements.txt

# Код меняется чаще всего, копируем последним.
COPY docker_app.py .

EXPOSE 1234

CMD ["uvicorn", "docker_app:app", "--host", "0.0.0.0", "--port", "1234"]
