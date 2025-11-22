# ============================================================
# Introduction to Non-Relational Databases (NoSQL)
# ============================================================

# NoSQL databases represent a different approach to data storage and management
# compared to traditional relational databases. Each model offers its own
# advantages and trade-offs depending on the use case.

# Relational databases (SQL-based) structure data in tables with predefined schemas.
# They emphasize data consistency and support complex transactions.
# 
# NoSQL databases, on the other hand, focus on scalability, flexibility,
# and performance — making them ideal for handling large volumes of
# unstructured or semi-structured data in distributed environments.

# ------------------------------------------------------------
# Examples
# ------------------------------------------------------------

# Relational Database Example:
# MySQL — a popular open-source relational database system.
# It is widely used in e-commerce platforms, banking systems,
# and enterprise resource management.

# Non-Relational Database Example:
# Apache Cassandra — a distributed NoSQL database designed for managing
# large amounts of semi-structured data across multiple data centers.
# It provides high availability and fast query performance,
# making it suitable for applications such as IoT (Internet of Things).

# ------------------------------------------------------------
# Comparison Table: NoSQL vs. Relational Databases
# ------------------------------------------------------------
#
# Comparison Aspect       | NoSQL Databases                   | Relational Databases
# ------------------------ | --------------------------------- | ----------------------------
# Data Model               | Flexible, non-relational          | Structured, relational
# Scalability              | Horizontal scaling                | Vertical scaling
# Schema                   | Dynamic and adaptable             | Fixed schema
# Transactions             | Eventual consistency              | ACID transactions
# Common Use Cases         | Big Data, Real-time analytics, IoT| Traditional business apps

# ============================================================
# Understanding Horizontal vs. Vertical Scalability
# ============================================================

# Horizontal Scaling:
# -------------------
# Means adding more servers (nodes) to the system to increase processing power.
# Think of it as adding more computers to a network.
# 
# This is common in NoSQL databases due to their distributed design.
# Data can be easily distributed across multiple servers, improving scalability.

# Vertical Scaling:
# -----------------
# Means upgrading the hardware of an existing server — for example,
# adding more CPU cores or RAM to increase performance.
# 
# This is more typical in relational databases where horizontal scaling
# is difficult to implement. However, vertical scaling becomes expensive
# as the system grows, making it less cost-effective than horizontal scaling.

# ============================================================
# Transactions and Consistency Models
# ============================================================

# A transaction is a set of related operations that must be executed as a single unit.
# Either all operations succeed, or none of them are applied.
# If any operation fails, the entire transaction is rolled back
# (similar to pressing Ctrl + Z to undo recent actions).

# ------------------------------------------------------------
# ACID Properties (Relational Databases)
# ------------------------------------------------------------
# A - Atomicity: Each transaction is all-or-nothing.
# C - Consistency: The database must always remain in a valid, consistent state.
# I - Isolation: Transactions execute independently without interfering.
# D - Durability: Once a transaction is committed, its changes are permanent.

# ------------------------------------------------------------
# Eventual Consistency (NoSQL Databases)
# ------------------------------------------------------------
# Instead of strict ACID guarantees, many NoSQL systems use *eventual consistency*.
# This means all nodes in a distributed system will eventually reach
# a consistent state — but temporary inconsistencies can exist.
# 
# This trade-off allows for higher availability and scalability,
# which is crucial for modern, distributed, and large-scale applications.
