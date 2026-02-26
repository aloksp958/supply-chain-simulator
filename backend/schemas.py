from pydantic import BaseModel
from typing import Optional, List

# Product
class ProductBase(BaseModel):
    name: str
    base_price: float

class ProductCreate(ProductBase):
    pass

class ProductResponse(ProductBase):
    id: int
    class Config:
        orm_mode = True

# Node
class NodeBase(BaseModel):
    name: str
    type: str
    location: str

class NodeCreate(NodeBase):
    pass

class NodeResponse(NodeBase):
    id: int
    class Config:
        orm_mode = True

# Edge
class EdgeBase(BaseModel):
    source_id: int
    target_id: int
    distance: float
    cost_per_unit: float
    lead_time_days: int

class EdgeCreate(EdgeBase):
    pass

class EdgeResponse(EdgeBase):
    id: int
    class Config:
        orm_mode = True

# Inventory
class InventoryBase(BaseModel):
    node_id: int
    product_id: int
    quantity: int

class InventoryCreate(InventoryBase):
    pass

class InventoryResponse(InventoryBase):
    id: int
    class Config:
        orm_mode = True

# Order
class OrderBase(BaseModel):
    customer_id: int
    product_id: int
    quantity: int

class OrderCreate(OrderBase):
    pass

class OrderResponse(OrderBase):
    id: int
    status: str
    total_cost: float
    order_time: int
    delivery_time: Optional[int]
    class Config:
        orm_mode = True

# Simulation status
class SimulationStatus(BaseModel):
    current_tick: int
    active_orders: int
    completed_orders: int
