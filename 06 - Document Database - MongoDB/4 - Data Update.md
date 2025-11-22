### 🧠 MongoDB Data Update

#### 🔹 Basic Idea

Unlike SQL (`UPDATE`), MongoDB uses:

* `updateOne()`
* `updateMany()`
* `replaceOne()`

These let us update part of a document or replace the whole thing.

---

### 🧩 `updateOne()`

Updates **the first document** matching the filter.

```js
db.users.updateOne(
  { name: "Ali" },
  { $set: { age: 26 } }
)
```

➡ Changes `age` to `26` for the first document where `name` = "Ali".

---

### 🧩 `updateMany()`

Updates **all documents** matching the filter.

```js
db.users.updateMany(
  { active: false },
  { $set: { active: true } }
)
```

➡ Sets `active: true` for all users where `active` was `false`.

---

### 🧩 `replaceOne()`

Replaces the **entire document** (not just fields).

```js
db.users.replaceOne(
  { name: "Ali" },
  { name: "Ali", age: 27, city: "Tehran" }
)
```

➡ Replaces the first matching document completely.

⚠ **Note:** You must include all fields (except `_id`) you want to keep — others will be lost.
If you don’t specify `_id`, Mongo keeps the same one; if you try to change `_id`, it throws an error.

---

### 🧩 `findOneAndUpdate()` / `findOneAndReplace()`

| Command               | Description                                       |
| --------------------- | ------------------------------------------------- |
| `findOneAndUpdate()`  | Like `updateOne`, but returns the old or new doc. |
| `findOneAndReplace()` | Like `replaceOne`, but returns the replaced doc.  |

Example:

```js
db.users.findOneAndUpdate(
  { name: "Ali" },
  { $set: { age: 29 } },
  { returnDocument: "after" }
)
```

➡ Returns the **updated** document (use `"before"` for the old one).

---

### 🧩 `upsert` Option

If no matching document exists → **insert** a new one.

```js
db.users.updateOne(
  { name: "Sara" },
  { $set: { age: 23 } },
  { upsert: true }
)
```

➡ Updates if found, inserts if not.

💡 In SQL, you’d need a mix of `IF EXISTS` + `INSERT` — much more complex!

👇 PostgreSQL equivalent:

INSERT INTO users (name, age)
VALUES ('Sara', 23)
ON CONFLICT (name)
DO UPDATE SET age = EXCLUDED.age;