FROM node:24-slim
WORKDIR /app
ENV NODE_ENV=production
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY index.mjs sunucu.mjs sema.sql ./
USER node
CMD ["node", "index.mjs"]
