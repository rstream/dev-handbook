# Zed setup for TypeScript

[← back](../index.md)

## Support for `tsconfig.*.json` files

Enable auto-completion not only in `tsconfig.json`, but also `tsconfig.client.json`, `tsconfig.server.json` etc.

Open Zed settings: `Ctrl+Shift+P` → `zed: open settings file`.  

Add this block:
```json
{
  "lsp": {
    "json-language-server": {
      "settings": {
        "json": {
          "schemas": [
            {
              "fileMatch": [
                "tsconfig*.json"
              ],
              "url": "https://json.schemastore.org/tsconfig"
            }
          ]
        }
      }
    }
  }
}
```
