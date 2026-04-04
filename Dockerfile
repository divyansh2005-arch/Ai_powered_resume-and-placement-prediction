FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
# If you create a requirements.txt later, uncomment lines 8 and 10
# COPY requirements.txt .
# RUN pip install --no-cache-dir -r requirements.txt

# For demonstration, install known dependencies directly
RUN pip install --no-cache-dir streamlit pandas scikit-learn transformers pypdf2

# Copy the rest of the application code
COPY . .

# Expose the port Streamlit runs on
EXPOSE 8501

# Command to run the application
CMD ["streamlit", "run", "app/main.py", "--server.port=8501", "--server.address=0.0.0.0"]
