# 📘 MongoDB Query Cheatsheet

## 🧱 Setup Example Collection

```js
db.users.insertMany([
  { name: "Mohammad", age: 20, grade: 14.35 },
  { name: "Kian", age: 21, grade: 17.8 },
  { name: "Matin", age: 19, grade: 16.26 },
  { name: "Amirhossein", age: 19, grade: 9.9 }
])
```

---

## 🔍 Basic Queries

### Find all documents

```js
db.users.find()
```

### Filter results

```js
db.users.find({ age: 19 })
```

→ Returns all users with `age = 19`.

---

## 🎯 Projection (select specific fields)

### Include only certain fields

```js
db.users.find({ age: 19 }, { name: 1 })
```

### Exclude a field

```js
db.users.find({ age: 19 }, { age: 0 })
```

### Exclude `_id` field

```js
db.users.find({ age: 19 }, { name: 1, _id: 0 })
```

---

## 🧩 Find a Single Document

```js
db.users.findOne({ age: 19 })
```

→ Returns the **first** matching document only.

---

## 📏 Limit & Skip (Pagination)

### Limit results

```js
db.users.find().limit(2)
```

### Skip and limit

```js
db.users.find().skip(1).limit(2)
```

→ Skips 1 document, returns next 2.

---

## 🔢 Sorting

### Sort ascending

```js
db.users.find().sort({ age: 1 })
```

### Sort descending

```js
db.users.find().sort({ age: -1 })
```

### Multi-field sort

```js
db.users.find().sort({ age: 1, name: -1 })
```

→ Sorts by `age` ascending, then `name` descending.

---

## 🧠 Combined Example (Advanced Query)

```js
db.users
  .find({ status: "active" })
  .sort({ age: -1 })
  .skip(1)
  .limit(2)
```

→ Returns the **2nd and 3rd oldest** active users.

---

## 💡 Notes

* `_id` is **included by default** unless explicitly excluded.
* In MongoDB, **collections use plural names** by convention (`users`, not `user`).

یه نکته اینکه در RDBMS ها معمولا جداول با اسم مفرد ساخته میشن(کلا موجودیت همه جا مفرد نوشته میشه) ولی در MongoDB ,قرادادی با اسم جمع .

#### Import from a file to DB
docker exec -i quera-mongo mongoimport --jsonArray --db quera --collection orders < data.json