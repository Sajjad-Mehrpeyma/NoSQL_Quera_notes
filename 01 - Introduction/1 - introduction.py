# =============================================================================
# 📘 Comparison of SQL and NoSQL Databases
# =============================================================================
# In this section, we explore NoSQL databases and compare them with traditional
# relational (SQL) databases.
# =============================================================================


# -----------------------------------------------------------------------------
# 🧩 What are NoSQL Databases?
# -----------------------------------------------------------------------------
# As the name suggests, NoSQL databases are “non-relational” databases.
# They store data in formats other than traditional tables used in SQL systems.
# Essentially, they offer more flexible data models.
#
# NoSQL databases can be broadly categorized into four main types:
#   1. Key-Value Databases
#   2. Column-Oriented Databases
#   3. Document Databases
#   4. Graph Databases
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# 🔑 Key-Value Databases
# -----------------------------------------------------------------------------
# The main idea behind key-value databases is simple:
# they store data as a collection of unique keys paired with values,
# similar to hash tables (dictionaries in Python).
#
# Example:
#   id = 123
#
# In this example, 'id' is the key, and '123' is the value.
#
# ✅ Example system: Redis
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# 📄 Document Databases
# -----------------------------------------------------------------------------
# Document databases can be seen as an evolution of key-value stores.
# Instead of a single value, each key can store a complex, nested data structure.
#
# Documents are stored in structured formats such as JSON or XML.
#
# Example (JSON document):
# {
#   "firstname": "Bob",
#   "lastname": "Smith",
#   "phones": [
#     { "type": "Cell", "number": "(123) 555-0178" },
#     { "type": "Work", "number": "(890) 555-0133" }
#   ],
#   "address": {
#     "type": "Home",
#     "street1": "123 Back St.",
#     "city": "Boys",
#     "state": "AR",
#     "zip": "32225",
#     "country": "US"
#   }
# }
#
# Each document represents a self-contained data record.
#
# ✅ Example system: MongoDB
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# 🧱 Column-Oriented Databases
# -----------------------------------------------------------------------------
# Unlike traditional relational databases (which store data in rows),
# column-oriented databases store data by columns.
#
# Example (Row-based / SQL style):
#   name      | password  | birth_date | favorite
#   --------- | ----------| -----------| ----------
#   abolfazl  | 123456789 | 1370/05/16 | SQL
#   nima      | 987512    | 1368/01/02 | null
#
# Example (Column-based):
#   - Data is grouped by columns rather than rows.
#   - Each dataset is stored within a "keyspace" that contains multiple
#     "column families" (analogous to tables).
#   - Each column family holds rows with unique keys (e.g., 'abolfazl', 'nima'),
#     and not all rows must have values for every column.
#
# ✅ Example system: Apache Cassandra
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# 🔗 Graph Databases
# -----------------------------------------------------------------------------
# Graph databases are designed based on graph theory concepts.
# Instead of using tables, data is stored as:
#   - Nodes (entities)
#   - Edges (relationships)
#   - Properties (attributes of nodes/edges)
#
# This model is ideal for representing complex, interconnected data
# such as social networks or recommendation systems.
#
# ✅ Example system: Neo4j
# -----------------------------------------------------------------------------


# -----------------------------------------------------------------------------
# ⚖️ Key Differences: SQL vs. NoSQL
# -----------------------------------------------------------------------------
# 1. Data Structure:
#    - SQL databases require a predefined schema (structured tables).
#    - NoSQL databases allow flexible, dynamic data structures.
#
# 2. Storage Model:
#    - SQL databases store data in tables.
#    - NoSQL databases can store data as key-value pairs, documents,
#      columns, or graphs.
#
# 3. Flexibility:
#    - SQL: Rigid structure — schema must be defined before inserting data.
#    - NoSQL: Schema-less — data can evolve over time.
#
# 4. Scalability:
#    - SQL: Typically vertically scalable (add more power to a single machine).
#    - NoSQL: Usually horizontally scalable (add more servers to distribute data).
#
# 💡 Choosing the right database depends on:
#    - The structure of your data.
#    - Your scalability requirements.
#    - Your experience and use case.
# -----------------------------------------------------------------------------
