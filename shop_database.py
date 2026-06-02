from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Boolean, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

engine = create_engine('sqlite:///shop.db')
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class User(Base):
    __tablename__ = 'users'

    id    = Column(Integer, primary_key=True)
    name  = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    orders = relationship('Order', back_populates='user')

class Product(Base):
    __tablename__ = 'products'

    id    = Column(Integer, primary_key=True)
    name  = Column(String, nullable=False)
    price = Column(Integer, nullable=False)

    orders = relationship('Order', back_populates='product')

class Order(Base):
    __tablename__ = 'orders'

    id         = Column(Integer, primary_key=True)
    user_id    = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity   = Column(Integer, nullable=False)
    status     = Column(Boolean, default=False)

    user    = relationship('User', back_populates='orders')
    product = relationship('Product', back_populates='orders')

# Base.metadata.create_all(engine)
# print("Tables created.")

# user1 = User(name='Alice Johnson', email='alice@example.com')
# user2 = User(name='Bob Smith',     email='bob@example.com')

# session.add_all([user1, user2])
# session.commit()

# product1 = Product(name='Keyboard', price=75)
# product2 = Product(name='Monitor',  price=300)
# product3 = Product(name='Mouse',    price=40)

# session.add_all([product1, product2, product3])
# session.commit()

# order1 = Order(user_id=user1.id, product_id=product1.id, quantity=2, status=True)
# order2 = Order(user_id=user1.id, product_id=product3.id, quantity=1, status=False)
# order3 = Order(user_id=user2.id, product_id=product2.id, quantity=1, status=True)
# order4 = Order(user_id=user2.id, product_id=product1.id, quantity=3, status=False)

# session.add_all([order1, order2, order3, order4])
# session.commit()

# print("Data inserted.")

print("=== All Users ===")
users = session.query(User).all()
for user in users:
    print(f"  ID: {user.id}  Name: {user.name}  Email: {user.email}")

print("\n=== All Products ===")
products = session.query(Product).all()
for product in products:
    print(f"  ID: {product.id}  Name: {product.name}  Price: ${product.price}")

print("\n=== All Orders ===")
orders = session.query(Order).all()
for order in orders:
    print(
        f"  Order #{order.id} | User: {order.user.name} | "
        f"Product: {order.product.name} | Quantity: {order.quantity} | "
        f"Shipped: {order.status}"
    )

product_to_update = session.query(Product).filter_by(name='Monitor').first()
product_to_update.price = 275
session.commit()
print(f"\nUpdated Monitor price to ${product_to_update.price}")

user_to_delete = session.query(User).filter_by(id=2).first()
if user_to_delete:
    session.query(Order).filter_by(user_id=user_to_delete.id).delete()
    session.delete(user_to_delete)
    session.commit()
    print(f"\nDeleted user with ID 2 and their associated orders.")