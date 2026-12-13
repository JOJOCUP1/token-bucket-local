FROM python:3.12-slim

WORKDIR /task

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Default: evaluate the current implementation and print the reward.
CMD ["python", "evaluate.py"]
