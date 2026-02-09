if (!(Test-Path ".env")) {
  Copy-Item ".env.example" ".env"
  Write-Host "⚠️  .env not found. Created from .env.example"
}

docker compose -f infra/docker-compose.yml up --build
