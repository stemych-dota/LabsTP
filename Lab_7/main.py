from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, URL
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
from getpass import getpass

Base = declarative_base()


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

    products = relationship("Product", back_populates="category",
                            cascade="all, delete-orphan")


class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Float)
    category_id = Column(Integer, ForeignKey("categories.id"))

    category = relationship("Category", back_populates="products")


url = URL.create(
    "postgresql+psycopg2",
    username="labuser",
    password=getpass("Password: "),
    host="localhost",
    port=5432,
    database="lab7"
)

engine = create_engine(url)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

c1 = Category(name="Electronics")
c2 = Category(name="Food")

p1 = Product(name="Phone", price=500, category=c1)
p2 = Product(name="Laptop", price=1000, category=c1)
p3 = Product(name="Bread", price=2, category=c2)

session.add_all([c1, c2, p1, p2, p3])
session.commit()

categories = session.query(Category).all()

for c in categories:
    print(c.name)

    for p in c.products:
        print(p.name, p.price)

p2.category = c2
session.commit()

print("New category:", p2.category.name)

session.delete(c2)
session.commit()

print("Remaining products:")

for p in session.query(Product).all():
    print(p.name, p.price)

session.close()