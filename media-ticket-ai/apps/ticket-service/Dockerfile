# 构建阶段
FROM maven:3.9-amazoncorretto-21 AS build
WORKDIR /app
COPY . .
RUN mvn clean package -DskipTests

# 运行阶段
FROM amazoncorretto:21-alpine
WORKDIR /app
COPY --from=build /app/target/ticket-service.jar app.jar
ENTRYPOINT ["java","-jar","/app/app.jar"]
