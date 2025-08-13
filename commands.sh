#network
  docker network create pg-network

  docker run -it \
  -e POSTGRES_USER=root \
  -e POSTGRES_PASSWORD=root \
  -e POSTGRES_DB=student_db \
  -v ./student-volume:/var/lib/postgresql/data \
  -p 5432:5432 \
  --network=pg-network \
  --name pg-databse
  postgres:13

 docker run -it \
  -e PGADMIN_DEFAULT_EMAIL="admin@admin.com" \
  -e PGADMIN_DEFAULT_PASSWORD="root" \
  -p 8080:80 \
  --network = pg-network \
  --name = pgadmin-4 \
  dpage/pgadmin4


Run Postgres (change the path)

docker run -it \
  -e POSTGRES_USER="root" \
  -e POSTGRES_PASSWORD="root" \
  -e POSTGRES_DB="student_db" \
  -v "./student-volume:/var/lib/postgresql/data" \
  -p 5432:5432 \
  postgres:13

  pgcli -h localhost -p 5432 -u root -d student_db

  docker run -it \
  -e PGADMIN_DEFAULT_EMAIL="admin@admin.com" \
  -e PGADMIN_DEFAULT_PASSWORD="root" \
  -p 8080:80 \
  dpage/pgadmin4

python ingest_data.py \
  --user=root \
  --password=root \
  --host=localhost \
  --port=5432 \
  --db=student_db \
  --table_name1=asignaturas \
  --table_name2=estudiantes \
  --table_name3=inscripcion \