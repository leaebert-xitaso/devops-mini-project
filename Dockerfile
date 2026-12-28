# Describes step by step how a Docker image is built
# Image is a package in which the app and Python and all dependancies are

# Start from a small official Python image
# This is the base image. We don't start at zero, but on a finished Linux with Python 3.12 installed
FROM python:3.12-slim

# creates the folder '/app' in the container and cds into it
WORKDIR /app        

# Copies requirements.txt from my laptop into the container in the current directory.
# Copied separately from code because Docker caches.
COPY requirements.txt .

# 'RUN' runs a command upon building the container.
# This command installs all packages from the requirements file.
# --no-cache-dir means pip does not store intermediate download copies, therefore the image gets smaller.
RUN pip install --no-cache-dir -r requirements.txt

# Copies everything from my folder into the container.
COPY . .

# This documents that the application listens on port 8000
EXPOSE 8000

# 'CMD' runs a command upon starting the container.
# uvicorn is a webserver, that facilitates network connection
# 'app:app' use the app object (2nd app) from the file app.py (1st app).
# '--host 0.0.0.0' means listening on all ports, so that it is reachable from outside of container
# '--port 8000' decides port on which server runs
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
