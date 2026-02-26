# 📦 Synapse — Supply Chain Mini-Simulator

> A full-stack simulation system that models product flow between **Suppliers**, **Warehouses**, and **Customers**. It integrates **graph-based algorithms** (Dijkstra's shortest path) and a **queue-based simulation engine** to manage order processing, delivery times, and stock movement across a dynamic supply chain network.

---

## 📑 Table of Contents

1. [About the Project](#about-the-project)
2. [Tech Stack & Why](#tech-stack--why)
3. [System Architecture](#system-architecture)
4. [Project Structure](#project-structure)
5. [Database Schema (ER Model)](#database-schema-er-model)
6. [Core Algorithms](#core-algorithms)
7. [API Endpoints](#api-endpoints)
8. [Frontend Pages](#frontend-pages)
9. [How It Works (Step-by-Step)](#how-it-works-step-by-step)
10. [How to Run](#how-to-run)
11. [Screenshots](#screenshots)

---

## 🧠 About the Project

**Synapse** is a Supply Chain Mini-Simulator built for small businesses to understand and optimize the flow of goods across their network. It allows users to:

- **Create a supply chain network** with Suppliers, Warehouses, and Customers connected by routes (edges)
- **Place customer orders** and watch the simulation engine automatically find the cheapest route and fulfill orders
- **Step through time** (tick-by-tick) to observe delivery progress, inventory deductions, and cost accumulation
- **View analytics** with interactive charts showing monthly expenditure breakdowns
- **Manage logistics** by viewing all established supply routes, distances, and lead times
- **Configure settings** such as simulation parameters and routing algorithms

The system demonstrates real-world supply chain concepts like:

- **Inventory management** (stock levels across warehouses)
- **Route optimization** (cheapest path using Dijkstra's algorithm)
- **Order fulfillment queues** (FIFO-based processing)
- **Lead time simulation** (tick-based delivery scheduling)
- **Cost summarization** (per-unit transport costing)

---

## 🛠 Tech Stack & Why

### Backend

| Technology     | Version  | Purpose                         | Why Chosen                                                                                                                             |
| -------------- | -------- | ------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| **Python**     | 3.x      | Core backend language           | Industry-standard for data-heavy applications, rich ecosystem for graph algorithms and ORMs                                            |
| **FastAPI**    | Latest   | REST API framework              | Blazing fast, async-capable, automatic Swagger docs, Pydantic validation built-in                                                      |
| **SQLAlchemy** | 2.x      | ORM (Object-Relational Mapping) | Mature, flexible ORM that abstracts raw SQL while supporting complex queries and relationships                                         |
| **SQLite**     | Built-in | Relational Database (DBMS)      | Zero-configuration, file-based, perfect for local simulations without needing a database server                                        |
| **Pydantic**   | v2       | Data validation & serialization | Enforces strict type checking on API inputs/outputs, auto-generates JSON schemas                                                       |
| **NetworkX**   | Latest   | Graph algorithms library        | Industry-standard Python library for creating, manipulating, and studying complex networks. Provides built-in Dijkstra's shortest path |
| **Uvicorn**    | Latest   | ASGI web server                 | High-performance async server optimized for FastAPI applications                                                                       |

### Frontend

| Technology               | Purpose                                    | Why Chosen                                                                |
| ------------------------ | ------------------------------------------ | ------------------------------------------------------------------------- |
| **HTML5**                | Page structure & semantic markup           | Universal, no build step, accessible                                      |
| **Vanilla CSS**          | Styling with Neo-Brutalist design system   | Full control over aesthetics without framework overhead                   |
| **Vanilla JavaScript**   | DOM manipulation, API calls, interactivity | Lightweight, no dependencies, direct fetch API usage                      |
| **Chart.js** (CDN)       | Data visualization (line charts)           | Simple, beautiful, responsive charts with minimal setup                   |
| **Google Fonts (Inter)** | Typography                                 | Clean, professional, highly legible typeface used in modern SaaS products |

### Why This Stack?

1. **No heavy frameworks needed**: The project is a simulation tool, not a consumer-facing SPA. Vanilla HTML/CSS/JS keeps it simple, fast, and dependency-free on the frontend.
2. **Python + FastAPI** is the ideal pairing for data-centric backends — it gives us strong typing, async support, and automatic API documentation.
3. **SQLite** removes the need for installing and configuring a database server (like PostgreSQL or MySQL), making this project portable and easy to run on any machine.
4. **NetworkX** provides battle-tested graph algorithms out of the box, saving us from writing Dijkstra's algorithm from scratch.

---

## 🏗 System Architecture

```
┌──────────────────────────────────────────────────────────┐
│                      FRONTEND                            │
│  ┌─────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐  │
│  │Dashboard│ │ Analytics │ │ Logistics │ │ Settings  │  │
│  │  (HTML) │ │   (HTML)  │ │   (HTML)  │ │   (HTML)  │  │
│  └────┬────┘ └─────┬─────┘ └─────┬─────┘ └─────┬─────┘  │
│       │             │             │             │        │
│       └─────────────┴──────┬──────┴─────────────┘        │
│                            │ fetch() API calls           │
│                     ┌──────┴──────┐                       │
│                     │   app.js    │                       │
│                     │ (JavaScript)│                       │
│                     └──────┬──────┘                       │
└────────────────────────────┼─────────────────────────────┘
                             │ HTTP REST (JSON)
┌────────────────────────────┼─────────────────────────────┐
│                      BACKEND                             │
│                     ┌──────┴──────┐                       │
│                     │  FastAPI    │                       │
│                     │  (main.py) │                       │
│                     └──────┬──────┘                       │
│              ┌─────────────┼─────────────┐               │
│        ┌─────┴─────┐ ┌────┴────┐ ┌──────┴──────┐        │
│        │  crud.py  │ │schemas  │ │   engine.py │        │
│        │  (CRUD    │ │(Pydantic│ │ (Simulation │        │
│        │   Ops)    │ │ Models) │ │   Engine)   │        │
│        └─────┬─────┘ └─────────┘ └──────┬──────┘        │
│              │                          │               │
│        ┌─────┴─────┐            ┌───────┴───────┐       │
│        │ models.py │            │   NetworkX    │       │
│        │(SQLAlchemy│            │ (Dijkstra's   │       │
│        │  Tables)  │            │  Algorithm)   │       │
│        └─────┬─────┘            └───────────────┘       │
│              │                                          │
│        ┌─────┴─────┐                                    │
│        │database.py│                                    │
│        │ (SQLite   │                                    │
│        │  Engine)  │                                    │
│        └───────────┘                                    │
└──────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
supply_chain_sim/
│
├── backend/                    # Python FastAPI Server
│   ├── main.py                 # Application entry point, API routes, static file serving
│   ├── models.py               # SQLAlchemy ORM table definitions
│   ├── schemas.py              # Pydantic request/response schemas
│   ├── crud.py                 # Create, Read, Update, Delete operations
│   ├── database.py             # SQLite engine & session configuration
│   ├── engine.py               # Core simulation engine (graph + queue logic)
│   └── supply_chain.db         # SQLite database file (auto-generated)
│
├── frontend/                   # Static Web UI
│   ├── index.html              # Dashboard page (main control panel)
│   ├── analytics.html          # Analytics page (charts + cost breakdown)
│   ├── logistics.html          # Logistics page (supply routes table)
│   ├── settings.html           # Settings page (engine config + danger zone)
│   ├── app.js                  # JavaScript logic (API calls, DOM updates)
│   └── styles.css              # Complete CSS design system
│
└── README.md                   # This documentation file
```

---

## 🗃 Database Schema (ER Model)

The system uses **6 tables** in a relational SQLite database:

### Products Table

| Column       | Type         | Description                     |
| ------------ | ------------ | ------------------------------- |
| `id`         | INTEGER (PK) | Auto-incrementing unique ID     |
| `name`       | STRING       | Product name (e.g., "Widget A") |
| `base_price` | FLOAT        | Base price of the product       |

### Nodes Table

| Column     | Type         | Description                                 |
| ---------- | ------------ | ------------------------------------------- |
| `id`       | INTEGER (PK) | Auto-incrementing unique ID                 |
| `name`     | STRING       | Node name (e.g., "East Warehouse")          |
| `type`     | STRING       | One of: `SUPPLIER`, `WAREHOUSE`, `CUSTOMER` |
| `location` | STRING       | Geographic location label                   |

### Edges Table (Routes)

| Column           | Type                    | Description                            |
| ---------------- | ----------------------- | -------------------------------------- |
| `id`             | INTEGER (PK)            | Auto-incrementing unique ID            |
| `source_id`      | INTEGER (FK → nodes.id) | Starting node of the route             |
| `target_id`      | INTEGER (FK → nodes.id) | Ending node of the route               |
| `distance`       | FLOAT                   | Distance in kilometers                 |
| `cost_per_unit`  | FLOAT                   | Transport cost per unit shipped        |
| `lead_time_days` | INTEGER                 | Number of simulation ticks to traverse |

### Inventory Table

| Column       | Type                       | Description                 |
| ------------ | -------------------------- | --------------------------- |
| `id`         | INTEGER (PK)               | Auto-incrementing unique ID |
| `node_id`    | INTEGER (FK → nodes.id)    | Which node holds this stock |
| `product_id` | INTEGER (FK → products.id) | Which product is stocked    |
| `quantity`   | INTEGER                    | Current quantity in stock   |

### Orders Table

| Column          | Type                       | Description                                       |
| --------------- | -------------------------- | ------------------------------------------------- |
| `id`            | INTEGER (PK)               | Auto-incrementing unique ID                       |
| `customer_id`   | INTEGER (FK → nodes.id)    | Destination customer node                         |
| `product_id`    | INTEGER (FK → products.id) | Ordered product                                   |
| `quantity`      | INTEGER                    | Ordered quantity                                  |
| `status`        | STRING                     | `PENDING` → `IN_TRANSIT` → `DELIVERED` / `FAILED` |
| `total_cost`    | FLOAT                      | Calculated total transport cost                   |
| `order_time`    | INTEGER                    | Tick when the order was placed                    |
| `delivery_time` | INTEGER (nullable)         | Tick when the order was delivered                 |

### DeliveryEvents Table (Queue)

| Column         | Type                     | Description                   |
| -------------- | ------------------------ | ----------------------------- |
| `id`           | INTEGER (PK)             | Auto-incrementing unique ID   |
| `order_id`     | INTEGER (FK → orders.id) | Associated order              |
| `current_node` | INTEGER (FK → nodes.id)  | Source node (shipment origin) |
| `next_node`    | INTEGER (FK → nodes.id)  | Destination node              |
| `arrival_tick` | INTEGER                  | Scheduled tick of arrival     |

### Entity Relationships

```
Products ──┬── Inventory (1:N)
           └── Orders (1:N)

Nodes ──┬── Inventory (1:N)
        ├── Edges.source_id (1:N)
        ├── Edges.target_id (1:N)
        ├── Orders.customer_id (1:N)
        └── DeliveryEvents (1:N)

Orders ──── DeliveryEvents (1:N)
```

---

## ⚙ Core Algorithms

### 1. Graph-Based Route Optimization (Dijkstra's Algorithm)

The supply chain network is modeled as a **Directed Weighted Graph** using NetworkX:

- **Nodes** = Suppliers, Warehouses, Customers
- **Edges** = Transport routes with `cost_per_unit` as the weight

When an order is placed, the engine:

1. Queries all inventory sources that have sufficient stock of the requested product
2. For each candidate source, computes the **shortest path** (by cost) to the customer using `nx.shortest_path(graph, source, target, weight='weight')`
3. Selects the source with the **lowest total cost** (path cost × quantity)
4. Returns the optimal path, source inventory reference, and calculated cost

This is effectively **Dijkstra's Shortest Path Algorithm**, which guarantees finding the minimum-cost route in O((V + E) log V) time.

### 2. Queue-Based Order Processing (FIFO)

Orders flow through a simple state machine:

```
PENDING  →  IN_TRANSIT  →  DELIVERED
                        →  FAILED (if no source found)
```

**Processing Logic per Tick:**

1. **Process Pending Orders**: All `PENDING` orders are evaluated. For each:
   - Find the best source (cheapest route with available inventory)
   - Deduct inventory from the source
   - Create a `DeliveryEvent` with the calculated `arrival_tick`
   - Transition order status to `IN_TRANSIT`

2. **Process Deliveries**: All `DeliveryEvent` entries where `arrival_tick <= current_tick`:
   - Mark the associated order as `DELIVERED`
   - Record the `delivery_time`
   - Delete the delivery event from the queue

3. **Increment Tick**: Advance the simulation clock by 1.

---

## 🌐 API Endpoints

All endpoints are prefixed with `/api/`.

| Method | Endpoint         | Description                                             |
| ------ | ---------------- | ------------------------------------------------------- |
| `GET`  | `/api/status`    | Returns current tick, active orders, completed orders   |
| `POST` | `/api/tick`      | Advances the simulation by one tick                     |
| `GET`  | `/api/products`  | List all products                                       |
| `POST` | `/api/products`  | Create a new product                                    |
| `GET`  | `/api/nodes`     | List all network nodes                                  |
| `POST` | `/api/nodes`     | Create a new node (Supplier/Warehouse/Customer)         |
| `GET`  | `/api/edges`     | List all supply routes                                  |
| `POST` | `/api/edges`     | Create a new route between two nodes                    |
| `GET`  | `/api/inventory` | List all inventory records                              |
| `POST` | `/api/inventory` | Add inventory to a node                                 |
| `GET`  | `/api/orders`    | List all orders                                         |
| `POST` | `/api/orders`    | Place a new customer order                              |
| `POST` | `/api/seed`      | Populate the database with sample data (resets first)   |
| `POST` | `/api/reset`     | Completely wipe all data and reset the simulation clock |

### Auto-Generated API Docs

FastAPI automatically generates interactive documentation:

- **Swagger UI**: `http://127.0.0.1:8080/docs`
- **ReDoc**: `http://127.0.0.1:8080/redoc`

---

## 🖥 Frontend Pages

### 1. Dashboard (`index.html`)

The main control panel featuring:

- **3 KPI cards**: Current Tick, Active Orders, Completed Orders
- **Network Nodes table**: Shows all nodes (Suppliers, Warehouses, Customers) with color-coded type badges
- **Live Inventory table**: Real-time stock levels across all nodes
- **Place Order form**: Submit new customer orders (Customer ID, Product ID, Quantity)
- **Order Queue table**: Track all orders with status badges (PENDING, IN_TRANSIT, DELIVERED)
- **Control buttons**: Seed Network, Tick Simulation, Reset

### 2. Analytics (`analytics.html`)

- **3 KPI cards**: Total Spend, Avg Lead Time, Fulfillment Rate
- **Line Chart** (Chart.js): Monthly Expenditure Overview showing Transport Cost vs Inventory Storage trends
- **Cost Breakdown table**: Per-node cost analysis

### 3. Logistics (`logistics.html`)

- **Supply Routes table**: All established edges showing Source Node → Target Node, Distance (km), Cost/Unit, and Lead Time (Ticks)
- **Optimize Routes button** (placeholder for future route optimization features)

### 4. Settings (`settings.html`)

- **Simulation Parameters**: Configure Tick Duration (ms) and Default Algorithm
- **Danger Zone**: Hard Reset Database button to permanently wipe all simulation data

---

## 🚀 How It Works (Step-by-Step)

### Step 1: Seed the Network

Click **"Seed Network"** on the Dashboard. This populates the database with:

- 2 products (Widget A, Gadget B)
- 5 nodes (1 Supplier, 2 Warehouses, 2 Customers)
- 5 routes connecting them
- Initial inventory at all warehouses and the supplier

### Step 2: Observe the Network

The Dashboard automatically displays:

- All 5 nodes in the **Network Nodes** table
- All inventory levels in the **Live Inventory** table
- KPIs showing tick = 0, zero active/completed orders

### Step 3: Place an Order

Fill in the **Place Order** form:

- **Customer ID**: e.g., `4` (Acme Corp)
- **Product ID**: e.g., `1` (Widget A)
- **Quantity**: e.g., `50`

Click **Submit Order**. The order appears in the **Order Queue** with status `PENDING`.

### Step 4: Tick the Simulation

Click **"Tick Simulation"**. The engine:

1. Builds the graph from the current database state
2. For each PENDING order, finds the cheapest source-to-customer path
3. Deducts inventory, sets the order to IN_TRANSIT, schedules delivery
4. Checks if any IN_TRANSIT orders have arrived (based on lead time)
5. Marks arrived orders as DELIVERED
6. Increments the tick counter

### Step 5: Watch Delivery

Continue clicking **Tick Simulation**. As the simulation advances:

- Orders transition from `PENDING` → `IN_TRANSIT` → `DELIVERED`
- Inventory levels decrease at source nodes
- The cost column shows the optimized transport cost
- The wait/lead column shows how many ticks the delivery took

### Step 6: Analyze & Review

- Visit **Analytics** to see expenditure charts and cost breakdowns
- Visit **Logistics** to review all established supply routes
- Visit **Settings** to adjust parameters or hard-reset the database

---

## 🏃 How to Run

### Prerequisites

- **Python 3.8+** installed
- **pip** package manager

### Installation

```bash
# 1. Navigate to the project directory
cd supply_chain_sim

# 2. Create a virtual environment (recommended)
python -m venv venv

# 3. Activate the virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install fastapi uvicorn sqlalchemy pydantic networkx

# 5. Start the server
cd backend
uvicorn main:app --host 127.0.0.1 --port 8080
```

### Access the Application

| Page      | URL                                  |
| --------- | ------------------------------------ |
| Dashboard | http://127.0.0.1:8080/index.html     |
| Analytics | http://127.0.0.1:8080/analytics.html |
| Logistics | http://127.0.0.1:8080/logistics.html |
| Settings  | http://127.0.0.1:8080/settings.html  |
| API Docs  | http://127.0.0.1:8080/docs           |

---

## 🎨 Design System

The UI follows a **Neo-Brutalist** design language featuring:

- **Warm cream background** (`#EEECD8`) with white card surfaces
- **Bold dark strokes** (`2px solid #1F2826`) around all containers
- **Solid block shadows** (sharp offset, no blur) for depth
- **Pastel color-coded badges** (Yellow = WAREHOUSE, Blue = SUPPLIER, Green = CUSTOMER)
- **Inter font family** from Google Fonts for clean, professional typography
- **Responsive grid layout** with sidebar navigation

---

## 📄 License

This project is developed as an educational simulation tool for learning supply chain management concepts, graph algorithms, and full-stack web development.

---

_Built with ❤️ using Python, FastAPI, NetworkX, SQLite, HTML/CSS/JS, and Chart.js_
