import uvicorn
from server.backend import endpoints# импортируем FastAPI экземпляр из файла app.py
import asyncio
from server.database import db
if __name__ == "__main__":
    #asyncio.run(db.main())
    uvicorn.run(
        "server.backend.endpoints:api", 
        host="127.0.0.1", 
        port=8000, 
        reload=True,
        log_level="info",
        access_log=True 
    )

#ps aux | grep uvicorn 
# kill -9 pid