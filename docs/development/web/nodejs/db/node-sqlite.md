# SQLite

[← back](../index.md)

## Create Database

Note: `node:sqlite` module is available since node v22.5.

```js
import { DatabaseSync } from 'node:sqlite';

const db = new DatabaseSync('app.db');
```

Create a database in memory:
```js
const db = new DatabaseSync(':memory:');
```

## Run command without parameters and result

```js
db.exec(`
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        age INTEGER
    )
`);
```

## Run command with parameters

### Positional parameters

```js
const stmt = db.prepare(`
    INSERT INTO users (name, age) VALUES (?, ?)
`);

const result = stmt.run('John', 35);
```

### Named parameters

```js
const stmt = db.prepare(`
    INSERT INTO users (name, age) VALUES (:name, :age)
`);

const result = stmt.run({
	name: 'John',
	age: 35
});
```

## Get query results

### Get a single line (as `fetch()` in PHP)

```js
const row = db.prepare(`
    SELECT * FROM users WHERE id = ?
`).get(1); // id == 1
```

Result:
```json
{ "id": 1, "name": "John", "age": 35 }
```

Note: there's no `fetchColumn`, so you need to fetch the whole line - and read a column from the object.

### Get multiple lines (as `fetchAll()` in PHP)

```js
const rows = db.prepare(`
    SELECT * FROM users WHERE age > ?
`).all(25); // age > 25
```

Result:
```json
[
    { "id": 1, "name": "John", "age": 35 },
    { "id": 2, "name": "Kate", "age": 28 },
    { "id": 3, "name": "Mark", "age": 42 }
]
```

### Number of changed records (as `rowCount()` in PHP)

```js
const result = db.prepare(`
    UPDATE users SET age = age + 1 WHERE age > ?
`).run(30);

console.log(result.changes); // 2
```

### Last added row ID

```js
const result = db.prepare(`
    INSERT INTO users (name, age) VALUES (?, ?)
`).run('John', 35);

const userId = result.lastInsertRowid;
```
