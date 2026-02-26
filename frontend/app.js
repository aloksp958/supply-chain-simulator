const API_URL = window.location.origin + "/api";

// Elements
const kpiTick = document.getElementById("kpi-tick");
const kpiActive = document.getElementById("kpi-active-orders");
const kpiCompleted = document.getElementById("kpi-completed-orders");
const tableNodes = document.querySelector("#table-nodes tbody");
const tableInventory = document.querySelector("#table-inventory tbody");
const tableOrders = document.querySelector("#table-orders tbody");
const btnSeed = document.getElementById("btn-seed");
const btnTick = document.getElementById("btn-tick");
const btnReset = document.getElementById("btn-reset");
const formOrder = document.getElementById("form-order");

// Utility to fetch and update
async function fetchData() {
  try {
    const [status, nodes, inventory, orders] = await Promise.all([
      fetch(`${API_URL}/status`).then((r) => r.json()),
      fetch(`${API_URL}/nodes`).then((r) => r.json()),
      fetch(`${API_URL}/inventory`).then((r) => r.json()),
      fetch(`${API_URL}/orders`).then((r) => r.json()),
    ]);

    updateDashboard(status, nodes, inventory, orders);
  } catch (err) {
    console.error("Failed to fetch data:", err);
  }
}

function updateDashboard(status, nodes, inventory, orders) {
  // KPIs
  animateValue(kpiTick, status.current_tick);
  animateValue(kpiActive, status.active_orders);
  animateValue(kpiCompleted, status.completed_orders);

  // Nodes Table
  tableNodes.innerHTML = nodes
    .map(
      (n) => `
        <tr>
            <td>#${n.id}</td>
            <td>${n.name}</td>
            <td><span class="status ${n.type === "WAREHOUSE" ? "status-pending" : n.type === "SUPPLIER" ? "status-transit" : "status-delivered"}">${n.type}</span></td>
            <td>${n.location}</td>
        </tr>
    `,
    )
    .join("");

  // Inventory Table
  tableInventory.innerHTML = inventory
    .map(
      (i) => `
        <tr>
            <td>Node #${i.node_id}</td>
            <td>Product #${i.product_id}</td>
            <td>${i.quantity}</td>
        </tr>
    `,
    )
    .join("");

  // Orders Table
  tableOrders.innerHTML = orders
    .slice(-10)
    .reverse()
    .map((o) => {
      let statusClass =
        o.status === "PENDING"
          ? "status-pending"
          : o.status === "IN_TRANSIT"
            ? "status-transit"
            : "status-delivered";
      let waitTime = o.delivery_time
        ? o.delivery_time - o.order_time
        : status.current_tick - o.order_time;
      return `
        <tr>
            <td>#${o.id}</td>
            <td><span class="status ${statusClass}">${o.status}</span></td>
            <td>$${o.total_cost.toFixed(2)}</td>
            <td>${waitTime}</td>
        </tr>
    `;
    })
    .join("");
}

function animateValue(obj, val) {
  if (obj.innerText !== val.toString()) {
    obj.innerText = val;
    obj.style.transform = "scale(1.2)";
    obj.style.color = "white";
    setTimeout(() => {
      obj.style.transform = "scale(1)";
      obj.style.color = "";
    }, 200);
  }
}

// Event Listeners
btnSeed.addEventListener("click", async () => {
  btnSeed.disabled = true;
  await fetch(`${API_URL}/seed`, { method: "POST" });
  await fetchData();
  btnSeed.disabled = false;
});

btnTick.addEventListener("click", async () => {
  btnTick.disabled = true;
  btnTick.innerText = "Processing...";
  await fetch(`${API_URL}/tick`, { method: "POST" });
  await fetchData();
  btnTick.innerText = "Tick Simulation (Day)";
  btnTick.disabled = false;
});

btnReset.addEventListener("click", async () => {
  if (confirm("Are you sure you want to completely reset the DB?")) {
    await fetch(`${API_URL}/reset`, { method: "POST" });
    await fetchData();
  }
});

formOrder.addEventListener("submit", async (e) => {
  e.preventDefault();
  const customer_id = parseInt(document.getElementById("order-customer").value);
  const product_id = parseInt(document.getElementById("order-product").value);
  const quantity = parseInt(document.getElementById("order-qty").value);

  const btn = formOrder.querySelector("button");
  btn.innerText = "Submitting...";
  btn.disabled = true;

  await fetch(`${API_URL}/orders`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ customer_id, product_id, quantity }),
  });

  await fetchData();
  document.getElementById("order-qty").value = "";
  btn.innerText = "Submit Order";
  btn.disabled = false;
});

// Auto-refresh loops
setInterval(fetchData, 2000);
fetchData();
