# Use official Python base image
FROM python:3.16.0a2-trixie

# Copy project files into the container
COPY . /app/

# Set the working directory
WORKDIR /app/

# Install dependencies
RUN pip install -r requirements.txt 

# Expose port 5000 for Flask
EXPOSE 5000  

# Run the app
CMD ["flask", "--app", "run.py", "run", "--host=0.0.0.0", "--port=5000"]