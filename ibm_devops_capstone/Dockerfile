# Use Python base image
FROM python:3.10-slim

WORKDIR /app

COPY . .

RUN pip install -r ibm_devops_capstone/requirements.txt

EXPOSE 5000

CMD ["python", "ibm_devops_capstone/app.py"]
