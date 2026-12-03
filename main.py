from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="s140-api", description="")

# S79 (ADR S0-083, service-ref Phase B suite) -- ALLOWED_ORIGINS (liste
# separee par virgules, vide par defaut -- aucun changement de
# comportement pour un service sans service-ref reference vers lui).
# Mis a jour et pod redemarre automatiquement par dxp-serve des qu'un
# service tiers declare une dependance de nature browser vers ce
# service. CORSMiddleware lit cette liste au demarrage du process --
# coherent avec le fait qu'un redemarrage de pod est deja necessaire
# pour toute mise a jour de variable d'env (pas de rechargement a chaud).
allowed_origins = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"service": "s140-api", "status": "ok", "platform": "DxP"}


@app.get("/health")
def health():
    return {"status": "ok"}
