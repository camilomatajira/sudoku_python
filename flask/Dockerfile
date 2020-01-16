#FROM python:3.8-slim-buster
#
#RUN apt update && apt install python3-flask uwscgi
#
#
#export PYTHONPATH=/usr/lib/python3/dist-packages
#
#apt install uwsgi-plugin-python3 nginx
## removi el default de nginx
#uwsgi_python3 --socket 0.0.0.0:5000 --protocol=http -w wsgi:app
#
#
#agregue el systemd peor el se queja porque no es el proceso con pid 1.
#
#uwsgi_python3 --ini myproject.ini --uid www-data
#Era importante que el socket fuera owned por www-data para que nginx y uswgi se puedan comunicar.

FROM ubuntu:19.04 
RUN apt-get update && apt-get install -y supervisor python3 nginx python3-flask uwsgi-plugin-python3


#RUN mkdir -p /var/lock/apache2 /var/run/apache2 /var/run/sshd /var/log/supervisor
RUN mkdir -p /var/log/supervisor /app

ENV PATH=${PATH}:/app
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY nginx_vhost.conf /etc/nginx/sites-enabled/nginx_vhost.conf

CMD ["/usr/bin/supervisord"]
