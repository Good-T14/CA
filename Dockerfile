FROM nginxinc/nginx-unprivileged:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY index.html /usr/share/nginx/html/
COPY src/ /usr/share/nginx/html/src/
COPY vendor/ /usr/share/nginx/html/vendor/
# data/ is intentionally NOT copied (contains financial records).
EXPOSE 8080
HEALTHCHECK CMD wget -qO- http://127.0.0.1:8080/index.html >/dev/null || exit 1
