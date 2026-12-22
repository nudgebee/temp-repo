"""HTTP API of the orders service. Many customers (tenants) share one database."""
from flask import Flask, abort, g, jsonify

from orders.auth import login_required
from orders.db import query

app = Flask(__name__)


@app.get("/orders")
@login_required
def list_orders():
    rows = query(
        "SELECT id, status, total FROM orders WHERE tenant_id = %s ORDER BY created_at DESC LIMIT 100",
        (g.tenant_id,),
    )
    return jsonify(rows)


@app.get("/orders/<int:order_id>")
@login_required
def get_order(order_id):
    rows = query(
        "SELECT id, status, total, created_at FROM orders WHERE id = %s AND tenant_id = %s",
        (order_id, g.tenant_id),
    )
    if not rows:
        abort(404)
    return jsonify(rows[0])


@app.get("/invoices/<int:invoice_id>")
@login_required
def get_invoice(invoice_id):
    rows = query(
        "SELECT id, order_id, customer_name, billing_address, total FROM invoices WHERE id = %s AND tenant_id = %s",
        (invoice_id, g.tenant_id),
    )
    if not rows:
        abort(404)
    return jsonify(rows[0])
