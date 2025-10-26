# Listen on all interfaces, port 8080
bind = "0.0.0.0:8080"
# Use two Gunicorn worker processes
workers = 2
# Log to stdout
accesslog = "-"
# Log to stderr
errorlog = "-"
# Set standard verbosity
loglevel = "info"
