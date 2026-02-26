import networkx as nx
from sqlalchemy.orm import Session
import models

class SimulationEngine:
    def __init__(self):
        self.current_tick = 0
        self.graph = nx.DiGraph()
    
    def build_graph(self, db: Session):
        self.graph.clear()
        nodes = db.query(models.Node).all()
        for node in nodes:
            self.graph.add_node(node.id, type=node.type, name=node.name)
        
        edges = db.query(models.Edge).all()
        for edge in edges:
            self.graph.add_edge(
                edge.source_id, 
                edge.target_id, 
                weight=edge.cost_per_unit, 
                lead_time=edge.lead_time_days,
                id=edge.id
            )

    def find_best_source(self, db: Session, target_node_id: int, product_id: int, quantity: int):
        # Find path with lowest cost_per_unit sum where source has enough inventory
        # For simplicity, we assume one source fulfills the whole order
        possible_sources = db.query(models.Inventory).filter(
            models.Inventory.product_id == product_id,
            models.Inventory.quantity >= quantity
        ).all()
        
        best_path = None
        best_cost = float('inf')
        best_source = None
        
        for inv in possible_sources:
            try:
                # Get shortest path by cost
                path = nx.shortest_path(self.graph, source=inv.node_id, target=target_node_id, weight='weight')
                path_length = nx.shortest_path_length(self.graph, source=inv.node_id, target=target_node_id, weight='weight')
                
                # Check actual cost = path_length weight * quantity
                total_cost = path_length * quantity
                
                if total_cost < best_cost:
                    best_cost = total_cost
                    best_path = path
                    best_source = inv
            except nx.NetworkXNoPath:
                continue
                
        return best_source, best_path, best_cost
        
    def process_pending_orders(self, db: Session):
        pending_orders = db.query(models.Order).filter(models.Order.status == "PENDING").all()
        
        for order in pending_orders:
            source_inv, path, cost = self.find_best_source(db, order.customer_id, order.product_id, order.quantity)
            
            if source_inv and path:
                # Deduct inventory
                source_inv.quantity -= order.quantity
                
                # Turn order to IN_TRANSIT
                order.status = "IN_TRANSIT"
                order.total_cost = cost
                
                # Calculate total lead time
                total_lead_time = 0
                for i in range(len(path)-1):
                    u = path[i]
                    v = path[i+1]
                    edge_data = self.graph.get_edge_data(u, v)
                    total_lead_time += edge_data['lead_time']
                
                # Schedule delivery event
                arrival_time = self.current_tick + total_lead_time
                db_event = models.DeliveryEvent(
                    order_id=order.id,
                    current_node=path[0],
                    next_node=path[-1], # simplify directly to customer
                    arrival_tick=arrival_time
                )
                db.add(db_event)
        db.commit()

    def process_deliveries(self, db: Session):
        # Check for deliveries that arrive on this tick
        events = db.query(models.DeliveryEvent).filter(models.DeliveryEvent.arrival_tick <= self.current_tick).all()
        for event in events:
            order = db.query(models.Order).filter(models.Order.id == event.order_id).first()
            if order:
                order.status = "DELIVERED"
                order.delivery_time = self.current_tick
            db.delete(event)
        db.commit()

    def tick(self, db: Session):
        self.build_graph(db)
        self.process_pending_orders(db)
        self.process_deliveries(db)
        self.current_tick += 1
        return self.current_tick

engine_instance = SimulationEngine()
