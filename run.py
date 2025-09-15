import uvicorn
from server.backend import endpoints # импортируем FastAPI экземпляр из файла app.py

if __name__ == "__main__":
    uvicorn.run("server.backend.endpoints:api", host="127.0.0.1", port=8000, reload=True)