FROM python:3.13-slim

WORKDIR /srv/web
COPY index.html .
COPY app.py /srv/app.py

USER 65534:65534
EXPOSE 8000
CMD ["python", "/srv/app.py"]
