import uuid

# Simulated database of orders (same as before)
orders = {
    1: {"owner": "alice", "item": "Pizza",  "address": "123 Main St"},
    2: {"owner": "bob",   "item": "Burger", "address": "456 Oak Ave"},
    3: {"owner": "alice", "item": "Sushi",  "address": "123 Main St"},
    4: {"owner": "carol", "item": "Tacos",  "address": "789 Pine Rd"},
}

# This will store: { username: { token: real_order_id } }
user_token_map = {}

def generate_token_map(username):
    """
    For all orders owned by username, generate a random UUID token
    and store the mapping in user_token_map.
    Returns the token map for that user: { token: order_id }
    """
    token_map = {}

    for order_id, order in orders.items():
        if order["owner"] == username:
            token = str(uuid.uuid4())
            token_map[token] = order_id

    user_token_map[username] = token_map
    return token_map

def get_order_by_token(username, token):
    """
    Look up a token in username's personal token map.
    If found, return the corresponding order.
    If not found or not authorized, return None.
    """
    token_map = user_token_map.get(username, {})

    if token not in token_map:
        return None

    order_id = token_map[token]
    order = orders.get(order_id)

    if not order:
        return None

    if order["owner"] != username:
        return None

    return order

def print_user_session(username):
    """
    Print the token map for a user so they can look up their orders.
    Simulates what a web app would send to a logged-in user's dashboard.
    """
    token_map = user_token_map.get(username)

    if token_map is None:
        token_map = generate_token_map(username)

    print(f"\nUser session for {username}:")
    for token, order_id in token_map.items():
        print(f"  Token: {token} -> Order ID: {order_id}")
