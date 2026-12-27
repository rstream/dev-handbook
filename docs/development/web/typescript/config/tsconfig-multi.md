# Multiple configs setup

[← back](../index.md)

Common case is having separate configs for client and server.

## Create a joining `tsconfig.json`

```json
{
    "files": [],
    "references": [
        { "path": "tsconfig.client.json" },
        { "path": "tsconfig.server.json" }
    ]
}
```

* `"files": []` means that this config does not produce anything, it is just for joining
* `"references"`  - put links to separate TS configs here

> Note: this config files is for IDE, not for the compilation

## Client config

```json
{
    "compilerOptions": {
        "target": "es2022",
        "module": "es2022",
        "rootDir": "src/client",
        "outDir": "public",
        "lib": ["es2022", "dom"],
        "composite": true
    },
    "include": ["src/client/**/*.ts"]
}
```

* `lib` - specify DOM libs
* `composite` - generate declaration files (`*.d.ts`), enable if you need it 

## Server config

```json
{
    "compilerOptions": {
        "target": "es2024",
        "module": "nodenext",
        "rootDir": "src/server",
        "outDir": "server",
        "lib": ["es2024"],
        "types": ["node"],
        "composite": true
    },
    "include": ["src/server/**/*.ts"]
}
```

* `lib` - explicitly specify ES version, since by default it contains DOM - and we should restrict DOM for server
* `"types": "node"` - include build in types for node.js
* `"composite": true` - set for child configs

## Compilation

### Compile client and server

```sh
tsc -p tsconfig.client.json
tsc -p tsconfig.server.json
```

### Watch client and server

```sh
tsc -p tsconfig.client.json --watch
tsc -p tsconfig.server.json --watch
```

### Scripts - `package.json`

```json
{
  "scripts": {
    "compile:client": "tsc -p tsconfig.client.json",
    "compile:server": "tsc -p tsconfig.server.json",
    "compile": "npm run compile:client && npm run compile:server",
    "compile_p": "concurrently -k \"npm:compile:client\" \"npm:compile:server\"",
    "watch:client": "tsc -p tsconfig.client.json --watch",
    "watch:server": "tsc -p tsconfig.server.json --watch",
    "watch": "concurrently -k \"npm:watch:client\" \"npm:watch:server\"",
    "serve": "node --watch start.js",
    "dev": "concurrently -k \"npm:watch\" \"npm:serve\""
  }
}
```

* `compile` - serial compilation
* `compile_p` - parallel compilation
* `watch` - parallel watching
* `serve` - start node.js server + watching (auto-restart)
* `dev` - parallel watching + server auto-restart
