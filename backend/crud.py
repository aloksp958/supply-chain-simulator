from sqlalchemy.orm import Session
import models, schemas

def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_nodes(db: Session):
    return db.query(models.Node).all()

def create_node(db: Session, node: schemas.NodeCreate):
    db_node = models.Node(**node.dict())
    db.add(db_node)
    db.commit()
    db.refresh(db_node)
    return db_node

def get_edges(db: Session):
    return db.query(models.Edge).all()

def create_edge(db: Session, edge: schemas.EdgeCreate):
    db_edge = models.Edge(**edge.dict())
    db.add(db_edge)
    db.commit()
    db.refresh(db_edge)
    return db_edge

def get_inventory(db: Session):
    return db.query(models.Inventory).all()

def create_inventory(db: Session, inv: schemas.InventoryCreate):
    db_inv = models.Inventory(**inv.dict())
    db.add(db_inv)
    db.commit()
    db.refresh(db_inv)
    return db_inv

def get_orders(db: Session):
    return db.query(models.Order).all()

def create_order(db: Session, order: schemas.OrderCreate, current_tick: int):
    db_order = models.Order(
        customer_id=order.customer_id,
        product_id=order.product_id,
        quantity=order.quantity,
        status="PENDING",
        total_cost=0.0,
        order_time=current_tick
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order
