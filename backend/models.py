from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.orm import relationship
import datetime
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    base_price = Column(Float)

class Node(Base):
    """Represents a Supplier, Warehouse, or Customer"""
    __tablename__ = "nodes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    type = Column(String)  # "SUPPLIER", "WAREHOUSE", "CUSTOMER"
    location = Column(String)

class Edge(Base):
    """Represents a route between two Nodes"""
    __tablename__ = "edges"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("nodes.id"))
    target_id = Column(Integer, ForeignKey("nodes.id"))
    distance = Column(Float)
    cost_per_unit = Column(Float)
    lead_time_days = Column(Integer)

class Inventory(Base):
    """Current stock at a given node"""
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)
    node_id = Column(Integer, ForeignKey("nodes.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)

class Order(Base):
    """Customer orders moving through the network"""
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, ForeignKey("nodes.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)
    status = Column(String) # "PENDING", "IN_TRANSIT", "DELIVERED", "FAILED"
    total_cost = Column(Float, default=0.0)
    order_time = Column(Integer) # Tick when ordered
    delivery_time = Column(Integer, nullable=True) # Tick when delivered

class DeliveryEvent(Base):
    """Queue log for in-transit tracking"""
    __tablename__ = "delivery_events"
    
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    current_node = Column(Integer, ForeignKey("nodes.id"))
    next_node = Column(Integer, ForeignKey("nodes.id"))
    arrival_tick = Column(Integer)
