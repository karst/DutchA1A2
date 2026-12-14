# Dutch A1–A2 learning webapp
# PHP + Apache serving the static/PHP app from /var/www/html
FROM php:8.3-apache

LABEL org.opencontainers.image.title="Dutch A1-A2" \
      org.opencontainers.image.description="Learn Dutch basics (A1–A2) for English speakers. Material 3 Expressive webapp."

# Production PHP settings + Apache modules
RUN mv "$PHP_INI_DIR/php.ini-production" "$PHP_INI_DIR/php.ini" \
 && a2enmod headers expires rewrite deflate

COPY docker/php.ini     "$PHP_INI_DIR/conf.d/zz-app.ini"
COPY docker/apache.conf /etc/apache2/conf-available/app.conf
RUN a2enconf app

# App files
COPY --chown=www-data:www-data public/ /var/www/html/

EXPOSE 80

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD curl -fsS http://localhost/healthz.php || exit 1
