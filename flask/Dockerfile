FROM ubuntu:19.04 
RUN apt-get update && apt-get install -y supervisor python3 nginx python3-flask uwsgi-plugin-python3

ENV PATH=${PATH}:/app
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY nginx_vhost.conf /etc/nginx/sites-enabled/nginx_vhost.conf

CMD ["/usr/bin/supervisord"]
