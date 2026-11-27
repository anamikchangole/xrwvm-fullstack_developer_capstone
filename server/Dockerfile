FROM python:3.11-slim-bookworm

ENV PYTHONBUFFERED=1
ENV PYTHONWRITEBYTECODE=1

ENV APP=/app
WORKDIR $APP

COPY requirements.txt $APP/requirements.txt
RUN pip3 install --no-cache-dir -r requirements.txt

COPY . $APP/

EXPOSE 8000

RUN chmod +x /app/entrypoint.sh

ENTRYPOINT ["/bin/bash", "/app/entrypoint.sh"]
CMD ["gunicorn", "--bind", ":8000", "--workers", "3", "djangoproj.wsgi"]
