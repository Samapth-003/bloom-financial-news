FROM node:24-alpine
WORKDIR /app
COPY . .
RUN mkdir -p .data && chown node:node .data
USER node
ENV BIND=0.0.0.0 PORT=8302
EXPOSE 8302
VOLUME /app/.data
HEALTHCHECK CMD wget -q -O /dev/null http://127.0.0.1:8302/healthz || exit 1
CMD ["node", "server.js"]
