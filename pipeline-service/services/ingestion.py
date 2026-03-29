import requests
from sqlalchemy.orm import Session
from models.customer import Customer
from datetime import datetime

FLASK_API = "http://mock-server:5000/api/customers"

def fetch_all_customers():
    all_data = []
    page = 1
    limit = 10

    while True:
        response = requests.get(f"{FLASK_API}?page={page}&limit={limit}")
        data = response.json()

        customers = data["data"]
        if not customers:
            break

        all_data.extend(customers)
        page += 1

    return all_data


def upsert_customers(db: Session, customers):
    for c in customers:
        existing = db.query(Customer).filter_by(customer_id=c["customer_id"]).first()

        if existing:
            for key, value in c.items():
                if key == "date_of_birth":
                    value = datetime.strptime(value, "%Y-%m-%d").date()
                if key == "created_at":
                    value = datetime.fromisoformat(value)
                setattr(existing, key, value)
        else:
            new_customer = Customer(
                customer_id=c["customer_id"],
                first_name=c["first_name"],
                last_name=c["last_name"],
                email=c["email"],
                phone=c["phone"],
                address=c["address"],
                date_of_birth=datetime.strptime(c["date_of_birth"], "%Y-%m-%d").date(),
                account_balance=c["account_balance"],
                created_at=datetime.fromisoformat(c["created_at"])
            )
            db.add(new_customer)

    db.commit()