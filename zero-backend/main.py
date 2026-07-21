from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from routes import reviews, service_categories, services


app = FastAPI(title="Zero Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/images", StaticFiles(directory="images"), name="images")

app.include_router(service_categories.router)
app.include_router(services.router)
app.include_router(reviews.router)


@app.get("/")
def root():
    return {"message": "Zero Backend API"}
