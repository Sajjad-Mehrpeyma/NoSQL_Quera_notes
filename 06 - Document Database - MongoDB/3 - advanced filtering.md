## Advanced Data Filtering in MongoDB

In the previous lesson, we learned how to use the `find()` command to write simple queries like:

```js
db.users.find({ age: 20 })
```

Now, we’ll explore **advanced filters** using **comparison** and **logical operators** to build more complex queries.

---

### 🔹 Comparison Operators

| Operator | Description                  | Example                                       |
| -------- | ---------------------------- | --------------------------------------------- |
| `$eq`    | Equal to (`==`)              | `{ age: { $eq: 30 } }`                        |
| `$ne`    | Not equal to (`!=`)          | `{ age: { $ne: 30 } }`                        |
| `$gt`    | Greater than (`>`)           | `{ age: { $gt: 30 } }`                        |
| `$gte`   | Greater than or equal (`>=`) | `{ age: { $gte: 30 } }`                       |
| `$lt`    | Less than (`<`)              | `{ age: { $lt: 30 } }`                        |
| `$lte`   | Less than or equal (`<=`)    | `{ age: { $lte: 30 } }`                       |
| `$in`    | Value exists in an array     | `{ status: { $in: ["active", "pending"] } }`  |
| `$nin`   | Value not in an array        | `{ status: { $nin: ["active", "pending"] } }` |

---

### 🔹 Logical Operators

Used to combine multiple conditions in a single query.

#### `$or`

Returns documents that match **at least one** condition:

```js
db.users.find({
  $or: [
    { status: "active" },
    { age: { $gt: 30 } }
  ]
})
```

#### `$and`

Returns documents that match **all** conditions:

```js
db.users.find({
  $and: [
    { status: "active" },
    { age: { $gt: 30 } }
  ]
})
```

#### `$nor`

Returns documents that match **none** of the conditions:

```js
db.users.find({
  $nor: [
    { status: "active" },
    { age: { $gt: 30 } }
  ]
})
```

#### `$not`

Negates another condition:

```js
db.products.find({ price: { $not: { $eq: 1.99 } } })
```

⚠️ Note: `{ $not: { $gt: 1.99 } }` is **not** the same as `{ $lte: 1.99 }` because `$not` also includes documents **without** the specified field.

---

### 🔹 `$exists` Operator

Checks whether a field exists in documents:

```js
db.products.find({ price: { $exists: true } })
```

This returns documents that **have** the `price` field.

---

### 🔹 Combining Filters

We can mix multiple operators to create advanced, real-world queries.
Example:

```js
db.users.find({
  status: "active",
  $or: [
    { $and: [ { country: "Iran" }, { age: { $lt: 30 } } ] },
    { email: { $exists: false } }
  ]
})
```

This query finds **active users** who either:

1. Live in Iran **and** are younger than 30, **or**
2. Don’t have an `email` field.

---

### ✅ Summary

* **Comparison operators** help check values (`$gt`, `$lte`, `$in`, etc.)
* **Logical operators** combine multiple conditions (`$and`, `$or`, `$not`, `$nor`)
* **`$exists`** checks for the presence of fields
* **Combining filters** allows creating powerful, real-world MongoDB queries