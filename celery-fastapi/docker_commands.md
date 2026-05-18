docker --version

docker info                   👉 Why: See containers, images, memory, CPU info

docker ps                     👉 Why: Check active containers

docker ps -a                  👉 Why: Debug stopped containers

docker stop <container_id>
docker start <container_id>

docker rm <container_id>

docker logs <container_id>

docker exec -it <container_id> bash          👉 Why: Go inside container (debug, run commands)

docker exec -👉 Run a command inside an already running container, -it ✅ -i (interactive) - Lets you type commands
✅ -t (terminal) - Gives you a proper terminal (like Linux shell), bash - 👉 Opens Bash shell inside container

docker build -t my-app .                  👉 Why: Create your own image (your project)

docker compose up           👉 Why: Run full project

docker compose up --build        👉 Why: Rebuild images after code changes

docker compose up -d               👉  Run in background

docker compose up --build -d 

docker compose down     👉 Why: Stop and remove all containers

docker compose restart    👉 Why: Apply quick changes

docker compose logs

clear  => clear all terminal