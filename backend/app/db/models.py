import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON, Text
from sqlalchemy.orm import relationship, declarative_base
from pgvector.sqlalchemy import Vector

Base = declarative_base()

class Organization(Base):
    __tablename__ = "organizations"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    type = Column(String, nullable=False) # e.g., 'Cafe', 'Retail'
    api_key_hash = Column(String, unique=True, index=True) # For POS integration
    
    # Relationships
    users = relationship("User", back_populates="organization", cascade="all, delete-orphan")
    sales = relationship("SalesData", back_populates="organization", cascade="all, delete-orphan")
    inventory = relationship("Inventory", back_populates="organization", cascade="all, delete-orphan")
    reviews = relationship("CustomerReview", back_populates="organization", cascade="all, delete-orphan")

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    role = Column(String, default="viewer") # 'admin', 'manager', 'viewer'
    
    organization = relationship("Organization", back_populates="users")

class SalesData(Base):
    __tablename__ = "sales_data"
    
    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow, index=True)
    amount = Column(Float, nullable=False)
    items_json = Column(JSON, nullable=False) # Store arrays of {"item": "Latte", "qty": 2}
    
    # The "Magic" - Contextual Data ingested at POS time
    weather_condition = Column(String)  # e.g., 'Rainy', 'Clear'
    temperature_c = Column(Float)       # e.g., 22.5
    
    organization = relationship("Organization", back_populates="sales")

class Inventory(Base):
    __tablename__ = "inventory"
    
    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)
    item_name = Column(String, index=True, nullable=False)
    current_stock = Column(Float, nullable=False)
    unit = Column(String, nullable=False) # 'kg', 'liters', 'units'
    reorder_point = Column(Float, nullable=False)
    
    organization = relationship("Organization", back_populates="inventory")

class CustomerReview(Base):
    __tablename__ = "customer_reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    org_id = Column(Integer, ForeignKey("organizations.id"), nullable=False, index=True)
    source = Column(String, nullable=False) # 'Google', 'Zomato', 'Yelp'
    content = Column(Text, nullable=False)
    sentiment_score = Column(Float) # -1.0 to 1.0
    
    # 1536 is the standard dimension for OpenAI's text-embedding-3-small
    vector_embedding = Column(Vector(1536)) 
    
    organization = relationship("Organization", back_populates="reviews")