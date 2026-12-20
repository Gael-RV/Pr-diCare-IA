from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import donnees, validation, analyses, documents,historique


from app.api import consultation, modification, historique, prediction
# adapte les imports selon ton package (app.api ou backend.api)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(donnees.router)
app.include_router(validation.router)
app.include_router(analyses.router)
app.include_router(documents.router)
app.include_router(consultation.router)
app.include_router(modification.router)
app.include_router(historique.router)
app.include_router(prediction.router)
app.include_router(historique.router)