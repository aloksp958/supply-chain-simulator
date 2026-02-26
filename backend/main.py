from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
import os

import models, schemas, crud
from database import SessionLocal, engine
from engine import engine_instance

# ──────────────────────────────────────────────
# Path resolution (works both locally AND on Render)
# ──────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))          # .../backend
ROOT_DIR = os.path.dirname(BASE_DIR)                           # .../supply_chain_sim
FRONTEND_DIR = os.path.join(ROOT_DIR, "frontend")              # .../supply_chain_sim/frontend

# Safety: create frontend dir if it doesn't exist
os.makedirs(FRONTEND_DIR, exist_ok=True)

# ──────────────────────────────────────────────
# Create DB tables
# ──────────────────────────────────────────────
models.Base.metadata.create_all(bind=engine)

# ──────────────────────────────────────────────
# App instance
# ──────────────────────────────────────────────
app = FastAPI(title="Supply Chain Simulator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ──────────────────────────────────────────────
# Dependency
# ──────────────────────────────────────────────
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ──────────────────────────────────────────────
# API Routes
# ──────────────────────────────────────────────

# System info
@app.get("/api/status", response_model=schemas.SimulationStatus)
def get_status(db: Session = Depends(get_db)):
    active = db.query(models.Order).filter(models.Order.status.in_(["PENDING", "IN_TRANSIT"])).count()
    completed = db.query(models.Order).filter(models.Order.status == "DELIVERED").count()
    return schemas.SimulationStatus(
        current_tick=engine_instance.current_tick,
        active_orders=active,
        completed_orders=completed
    )

@app.post("/api/tick")
def step_simulation(db: Session = Depends(get_db)):
    current_tick = engine_instance.tick(db)
    return {"message": "Simulation stepped", "current_tick": current_tick}

# Products
@app.get("/api/products", response_model=List[schemas.ProductResponse])
def read_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.post("/api/products", response_model=schemas.ProductResponse)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db=db, product=product)

# Nodes
@app.get("/api/nodes", response_model=List[schemas.NodeResponse])
def read_nodes(db: Session = Depends(get_db)):
    return crud.get_nodes(db)

@app.post("/api/nodes", response_model=schemas.NodeResponse)
def create_node(node: schemas.NodeCreate, db: Session = Depends(get_db)):
    return crud.create_node(db=db, node=node)

# Edges
@app.get("/api/edges", response_model=List[schemas.EdgeResponse])
def read_edges(db: Session = Depends(get_db)):
    return crud.get_edges(db)

@app.post("/api/edges", response_model=schemas.EdgeResponse)
def create_edge(edge: schemas.EdgeCreate, db: Session = Depends(get_db)):
    return crud.create_edge(db=db, edge=edge)

# Inventory
@app.get("/api/inventory", response_model=List[schemas.InventoryResponse])
def read_inventory(db: Session = Depends(get_db)):
    return crud.get_inventory(db)

@app.post("/api/inventory", response_model=schemas.InventoryResponse)
def create_inventory(inv: schemas.InventoryCreate, db: Session = Depends(get_db)):
    return crud.create_inventory(db=db, inv=inv)

# Orders
@app.get("/api/orders", response_model=List[schemas.OrderResponse])
def read_orders(db: Session = Depends(get_db)):
    return crud.get_orders(db)

@app.post("/api/orders", response_model=schemas.OrderResponse)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    return crud.create_order(db=db, order=order, current_tick=engine_instance.current_tick)

@app.post("/api/seed")
def seed_database(db: Session = Depends(get_db)):
    # Reset existing data first to prevent IntegrityErrors
    db.query(models.DeliveryEvent).delete()
    db.query(models.Order).delete()
    db.query(models.Inventory).delete()
    db.query(models.Edge).delete()
    db.query(models.Node).delete()
    db.query(models.Product).delete()
    db.commit()
    engine_instance.current_tick = 0
    
    # Create Products
    p1 = crud.create_product(db, schemas.ProductCreate(name="Widget A", base_price=10.0))
    p2 = crud.create_product(db, schemas.ProductCreate(name="Gadget B", base_price=25.0))
    
    # Create Nodes
    s1 = crud.create_node(db, schemas.NodeCreate(name="Global Supplier", type="SUPPLIER", location="New York"))
    w1 = crud.create_node(db, schemas.NodeCreate(name="East Warehouse", type="WAREHOUSE", location="Boston"))
    w2 = crud.create_node(db, schemas.NodeCreate(name="West Warehouse", type="WAREHOUSE", location="San Francisco"))
    c1 = crud.create_node(db, schemas.NodeCreate(name="Acme Corp", type="CUSTOMER", location="Chicago"))
    c2 = crud.create_node(db, schemas.NodeCreate(name="Techies Inc", type="CUSTOMER", location="Seattle"))
    
    # Create Edges (Routes)
    crud.create_edge(db, schemas.EdgeCreate(source_id=s1.id, target_id=w1.id, distance=200, cost_per_unit=1.5, lead_time_days=1))
    crud.create_edge(db, schemas.EdgeCreate(source_id=s1.id, target_id=w2.id, distance=2500, cost_per_unit=5.0, lead_time_days=4))
    crud.create_edge(db, schemas.EdgeCreate(source_id=w1.id, target_id=c1.id, distance=800, cost_per_unit=2.0, lead_time_days=2))
    crud.create_edge(db, schemas.EdgeCreate(source_id=w2.id, target_id=c1.id, distance=1800, cost_per_unit=4.0, lead_time_days=3))
    crud.create_edge(db, schemas.EdgeCreate(source_id=w2.id, target_id=c2.id, distance=800, cost_per_unit=1.5, lead_time_days=2))
    
    # Create Initial Inventory
    crud.create_inventory(db, schemas.InventoryCreate(node_id=w1.id, product_id=p1.id, quantity=500))
    crud.create_inventory(db, schemas.InventoryCreate(node_id=w2.id, product_id=p1.id, quantity=200))
    crud.create_inventory(db, schemas.InventoryCreate(node_id=w2.id, product_id=p2.id, quantity=100))
    crud.create_inventory(db, schemas.InventoryCreate(node_id=s1.id, product_id=p1.id, quantity=10000))
    crud.create_inventory(db, schemas.InventoryCreate(node_id=s1.id, product_id=p2.id, quantity=5000))
    
    return {"message": "Network seeded successfully"}

@app.post("/api/reset")
def reset_database(db: Session = Depends(get_db)):
    db.query(models.DeliveryEvent).delete()
    db.query(models.Order).delete()
    db.query(models.Inventory).delete()
    db.query(models.Edge).delete()
    db.query(models.Node).delete()
    db.query(models.Product).delete()
    db.commit()
    engine_instance.current_tick = 0
    return {"message": "Database reset"}

# ──────────────────────────────────────────────
# Static files — MUST BE AT THE BOTTOM
# so that /api/* routes are matched first
# ──────────────────────────────────────────────
app.mount("/", StaticFiles(directory=FRONTEND_DIR, html=True), name="frontend")
