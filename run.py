import uvicorn

import utils.transport
import utils.session
if __name__ == "__main__":
    uvicorn.run(
        "backend.app.main:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info",
    )