FROM python:3.9-slim
WORKDIR /app
COPY app.py .
RUN pip install flask
ENV MENSAJE_HOLA="Hola Guillermo desde la API!"
EXPOSE 5000
CMD ["python", "app.py"]
