FROM tensorflow/tensorflow:2.19.0

WORKDIR /app

# Install only inference dependencies
RUN pip install --no-cache-dir \
    fastapi \
    uvicorn \
    pillow \
    python-multipart \
    google-cloud-storage

COPY app ./app

ENV PORT=8080
ENV TF_CPP_MIN_LOG_LEVEL=2

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]