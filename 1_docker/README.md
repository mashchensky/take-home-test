# Build the image
```
docker build -t hello-world-app .
````

# Run the container
````
docker run -d --name hello-world-app -p 8080:8080 hello-world-app
````

# Reasoning
Initially, the idea was to use the official NGINX Docker image with a static HTML file and an NGINX configuration mounted into the container.
However, that approach doesn’t actually require building a new image — it simply runs the existing NGINX container with mounted files.

To better fit the task of building a custom Docker image, this setup instead uses:

- **Python** + **Flask** — as the WSGI web application framework

- **Gunicorn** — as the production-grade WSGI server

The default Gunicorn configuration is included inside the image, providing sensible defaults for local development and testing.
However, you can easily override the configuration at runtime by mounting your own config file, for example:
```
docker run -d \
  --name hello-world-app \
  -p 8080:8080 \
  -v $(pwd)/gunicorn.conf.py:/app/gunicorn.conf.py:ro \
  hello-world-app
```
This allows you to customize Gunicorn settings such as the number of workers, log level, and bind address without rebuilding the image.