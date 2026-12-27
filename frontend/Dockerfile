# ---------- dev: окружение для npm run dev (код подключается через volume) ----------
FROM node:22-alpine AS dev
WORKDIR /app
COPY package*.json ./
RUN npm install
EXPOSE 8080
CMD ["npm", "run", "dev"]

# ---------- build: сборка проекта ----------
FROM dev AS build
# В prod запросы идут на тот же адрес, откуда открыт сайт (nginx проксирует /api)
ARG VITE_BACKEND_URL=/
ENV VITE_BACKEND_URL=$VITE_BACKEND_URL
COPY . .
RUN npx vite build

# ---------- prod: nginx раздаёт собранные файлы и проксирует /api ----------
FROM nginx:alpine AS prod
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
