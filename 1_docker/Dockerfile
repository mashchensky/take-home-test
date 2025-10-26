# Use an official lightweight Python image
FROM --platform=linux/amd64/v2 python:3.13-slim

# Install dependencies
RUN pip install flask gunicorn

# Create a custom user
RUN groupadd -g 1000 hello-world && \
    useradd -m -u 1000 -g hello-world hello-world

# Switch to the custom user
USER hello-world

# Set working directory
WORKDIR /app

# Copy the app code and cofiguration file into the container
COPY --chown=1000:1000 app.py gunicorn.conf.py ./

# Expose port 8080
EXPOSE 8080

# Run Gunicorn with config file
CMD ["gunicorn", "-c", "gunicorn.conf.py", "app:app"]
