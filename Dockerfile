FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

# Runtime libs required by scientific/onnx stack on slim images
RUN apt-get update \
	&& apt-get install -y --no-install-recommends libgomp1 libglib2.0-0 \
	&& rm -rf /var/lib/apt/lists/*

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY . .

# Use project-local onnxtr cache that is copied with the image
ENV ONNXTR_CACHE_DIR=/app/models/onnxtr-cache

# Air-gapped mode: require pre-bundled model files in the build context
RUN test -f /app/models/onnxtr-cache/models/rep_fast_base-1b89ebf9.onnx \
	&& test -f /app/models/onnxtr-cache/models/crnn_vgg16_bn-743599aa.onnx

# Ensure OpenShift random UID can read/write app and cache directories
RUN chgrp -R 0 /app && chmod -R g=u /app

EXPOSE 8080

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
