from fastapi import FastAPI , Body
from fastapi.responses import HTMLResponse
from api.router import api_router

app =FastAPI()
app.include_router(api_router)

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html> 
    <html>
    <head>
        <title>course and student API</title>
    </head>
    <body>
        <h>welcome to course and student API</h>
        <p>Your FastAPI app is running successfully </p>
        <a heref="/docs">Explore API documentation</a>
    </body>
    </html>


"""