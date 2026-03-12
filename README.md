# Hotel BI (Docker)

## Quick start
```bash
cp backend/.env.example backend/.env
# edit backend/.env and set JWT_SECRET
docker compose up -d --build
```

- Frontend: http://localhost:3000
- Backend docs: http://localhost:8000/docs

Default admin (from backend/.env):
- admin@hotelbi.local / admin123!

## VPS note
Set `NEXT_PUBLIC_API_BASE_URL` to your public backend URL (not localhost) for browser clients.
