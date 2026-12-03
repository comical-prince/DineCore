# DineCore

A modular RESTful API for a food ordering platform, built using **FastAPI, SQLAlchemy, and MySQL**. DineCore provides user authentication, menu browsing, cart management, and transactional order checkout.

## Features

- **User Authentication:** Secure user registration and login using Argon2 password hashing and JWT-based authentication.
- **Menu Management:** Retrieve menu items and their prices.
- **Cart Management:** Add products to the cart, view cart items, update quantities, and clear the cart.
- **Transactional Checkout:** Convert cart items into an order using a database transaction, with product availability validation and price snapshots.
- **Profile Management:** Verify authenticated users and delete user profiles.
- **Data Integrity:** Database relationships and constraints help maintain consistency across users, carts, and orders.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.13+ | Programming Language |
| FastAPI | Backend Framework |
| MySQL | Relational Database |
| SQLAlchemy | ORM |
| PyMySQL | MySQL Database Driver |
| uv | Package and Dependency Manager |
| PyJWT | JWT Authentication |
| pwdlib (Argon2) | Password Hashing |
| Pydantic | Data Validation |
| Pydantic Settings | Environment Configuration |
| Uvicorn | ASGI Server |

## Project Structure

```text
DineCore/
│
├── controllers/           # Business logic and database operations
│   ├── cart.py
│   ├── products.py
│   └── users.py
│
├── models/                # SQLAlchemy database models
│   ├── cart.py
│   ├── orders.py
│   ├── products.py
│   └── users.py
│
├── routes/                # API route definitions
│   ├── cart.py
│   ├── products.py
│   └── users.py
│
├── schemas/               # Pydantic request/response schemas
│   ├── cart.py
│   ├── products.py
│   └── users.py
│
├── utils/                 # Database, authentication and utilities
│   ├── auth.py
│   ├── db.py
│   ├── jwt.py
│   └── settings.py
│
├── src/
│   └── foodorderingapi/
│       └── __init__.py
│
├── main.py                # Application entry point
├── pyproject.toml         # Project metadata and dependencies
├── uv.lock                # Locked dependency versions
├── .env.example           # Environment variable template
├── .gitignore
└── .python-version
```

## Database Design

DineCore uses a relational MySQL database with the following tables:

| Table | Description |
|---|---|
| Users | Stores user information and hashed passwords |
| Menu | Stores product names, prices, and availability |
| Cart | Stores users' cart items and quantities |
| Orders | Stores order details and total price |
| OrderItems | Stores individual products belonging to an order |

### Database Relationships

- A user can have multiple cart items.
- A user can place multiple orders.
- Each order can contain multiple order items.
- Cart items reference users and menu products.
- Order items reference their corresponding orders and menu products.

**Price Snapshot:** The `OrderItems` table stores the product price at checkout time, ensuring historical order prices remain unchanged if menu prices are updated later.

## API Endpoints

All application endpoints are grouped under `/api/v1`.

### Health Check

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check whether the API is running |

### User Authentication & Profile

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/users/register` | Register a new user |
| POST | `/api/v1/users/login` | Authenticate user and receive JWT |
| GET | `/api/v1/users/is_auth` | Verify authentication and retrieve user details |
| DELETE | `/api/v1/users/delete_profile` | Delete the authenticated user's profile |

### Menu

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/menu` | Retrieve menu items |

### Cart & Checkout

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/cart/add_item` | Add a product to the cart |
| GET | `/api/v1/cart/view_cart` | View cart items |
| PUT | `/api/v1/cart/update_cart` | Update cart item quantity |
| DELETE | `/api/v1/cart/clear_cart` | Clear the cart |
| POST | `/api/v1/cart/cart_checkout` | Checkout and create an order |

**Note:** Setting a cart item's quantity to `0` removes that item from the cart.

## Authentication

DineCore uses stateless authentication with JSON Web Tokens (JWT).

Authentication workflow:

1. A user registers with their details and password.
2. The password is hashed using Argon2 before being stored in the database.
3. The user logs in using valid credentials.
4. The server verifies the password and generates a signed JWT.
5. The client sends the token in the `Authorization` header for protected endpoints.
6. Authentication dependencies validate the token and identify the current user.

Example authorization header:

```http
Authorization: Bearer <access_token>
```

## Cart & Checkout Flow

The checkout endpoint converts the user's cart into a finalized order.

The process involves:

1. **Cart Validation:** Checks whether the user's cart contains items.
2. **Availability Check:** Verifies that the requested products are available.
3. **Total Calculation:** Calculates the total order price using product quantities and current menu prices.
4. **Order Creation:** Creates a new record in the `Orders` table.
5. **Order Items Creation:** Stores individual products, quantities, and price snapshots in `OrderItems`.
6. **Cart Clearing:** Removes the processed items from the user's cart.
7. **Transaction Commit:** Saves the database changes.

These operations are handled within a database transaction to maintain data consistency.

## Installation & Setup

### Prerequisites

Make sure you have the following installed:

- Python 3.13 or later
- MySQL Server
- uv package manager

### 1. Clone the Repository

```bash
git clone https://github.com/comical-prince/DineCore.git

cd DineCore
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure MySQL Database

1. Start your MySQL Server.
2. Create a database named `FoodOrdering_DB`.

```sql
CREATE DATABASE FoodOrdering_DB;
```

The application uses SQLAlchemy to create the required tables during startup through `Base.metadata.create_all(engine)`.

### 4. Configure Environment Variables

Create a local `.env` file using the provided example.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**Linux / macOS:**

```bash
cp .env.example .env
```

Update the `.env` file with your local configuration:

```env
DATABASE_URL="mysql+pymysql://username:password@localhost:3306/FoodOrdering_DB"

SECRET_KEY="your-secret-key"
ALGORITHM="HS256"
EXP_TIME=30
```

Replace the placeholder values with your actual database credentials and a secure secret key.

**Important:** Never commit your `.env` file or expose your actual database credentials and JWT secret key publicly.

## Running the Project

Start the FastAPI development server:

```bash
uv run uvicorn main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

## Interactive API Documentation

FastAPI automatically generates interactive API documentation.

| Documentation | URL |
|---|---|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

Use Swagger UI to explore endpoints and send API requests directly from your browser.

## Example API Workflow

A typical user workflow:

1. **Register:** Create a new account using `/api/v1/users/register`.
2. **Login:** Authenticate using `/api/v1/users/login` and receive an access token.
3. **Browse Menu:** Retrieve available products using `/api/v1/menu`.
4. **Add to Cart:** Add products using `/api/v1/cart/add_item`.
5. **View Cart:** Check cart items using `/api/v1/cart/view_cart`.
6. **Update Cart:** Modify quantities using `/api/v1/cart/update_cart`.
7. **Checkout:** Place an order using `/api/v1/cart/cart_checkout`.

Protected endpoints require a valid JWT access token in the Authorization header.

## Future Improvements

Potential enhancements for future versions:

- Order history and order tracking.
- Payment gateway integration.
- Automated testing.
- Order cancellation and management.

## Author

**Prince Gupta**

- GitHub: [@comical-prince](https://github.com/comical-prince)

---

If you find this project useful, feel free to explore the repository and its implementation.