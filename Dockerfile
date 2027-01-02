# Cloud Run ana klasördeki Dockerfile'ı arar; hesap sunucusu sunucu/ klasöründedir
FROM node:24-slim
WORKDIR /app
ENV NODE_ENV=production
COPY sunucu/package.json sunucu/package-lock.json ./
RUN npm ci --omit=dev
COPY sunucu/index.mjs sunucu/sunucu.mjs sunucu/sema.sql ./
USER node
CMD ["node", "index.mjs"]
