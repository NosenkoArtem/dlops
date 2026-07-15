FROM python:3.10-slim
WORKDIR /app
# копируем файл с "тяжелыми" зависимостями в контейнер и ставим их, чтобы не пересобирать контейнер при изменении приложения
COPY heavy-requirements.txt .                            
RUN pip install --no-cache-dir -r heavy-requirements.txt 
# копируем файл с "легкими" зависимостями в контейнер и ставим их, чтобы не пересобирать контейнер при изменении приложения
COPY light-requirements.txt .                            
RUN pip install --no-cache-dir -r light-requirements.txt 
COPY docker_app.py .                                     
EXPOSE 1234                                              
CMD ["uvicorn", "docker_app:app", "--host", "0.0.0.0", "--port", "1234"]