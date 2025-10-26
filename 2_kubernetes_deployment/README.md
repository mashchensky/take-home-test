# Hello World Web App — Kubernetes Deployment

I assumed that **NGINX Ingress** was intended to be used as the load balancer, not a standalone NGINX reverse proxy.

I created a **Deployment** for the `hello-world-app` and a **HorizontalPodAutoscaler** to enable automatic scaling under high load.

Resource requests and limits are configured according to common best practices, and **Security context** is set to enforce least privilege.
