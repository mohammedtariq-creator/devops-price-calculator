terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

# Replaces: docker network create price-network
resource "docker_network" "price_network" {
  name = "price-network"
}

# Replaces: docker run -d --name price-app -p 127.0.0.1:8080:5000 price-calculator:v1
resource "docker_image" "price_app" {
  name = "tariqgit1/price-calculator:v1"
}

resource "docker_container" "price_app" {
  name  = "price-app"
  image = docker_image.price_app.image_id

  networks_advanced {
    name = docker_network.price_network.name
  }

  ports {
    internal = 5000
    external = 8080
    ip       = "127.0.0.1"
  }
}

# Replaces: docker run -d --name price-nginx --network price-network
#           -p 127.0.0.1:8081:80 -v "${PWD}/nginx.conf:/etc/nginx/nginx.conf:ro" nginx:stable-alpine
resource "docker_image" "nginx" {
  name = "nginx:stable-alpine"
}

resource "docker_container" "nginx" {
  name  = "price-nginx"
  image = docker_image.nginx.image_id

  networks_advanced {
    name = docker_network.price_network.name
  }

  ports {
    internal = 80
    external = 8081
    ip       = "127.0.0.1"
  }

  volumes {
    host_path      = abspath("${path.module}/../nginx.conf")
    container_path = "/etc/nginx/nginx.conf"
    read_only      = true
  }

  depends_on = [docker_container.price_app]
}
