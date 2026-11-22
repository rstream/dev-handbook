# ReadableStream

[← back](../index.md)

A `ReadableStream` delivers data in chunks. Chunks can be strings, objects, or bytes.

## Summary

- [Create a stream](#create-a-stream)
- [Read with a reader](#read-with-a-reader)
- [Read with for await...of](#read-with-for-awaitof)
- [Asynchronous data](#asynchronous-data)

Examples with top-level `await` belong in a JavaScript module or an `async` function.

## Create a stream

```js
function createStream() {
    return new ReadableStream({
        start(controller) {
            controller.enqueue('Hello');
            controller.enqueue('streams');
            controller.close();
        }
    });
}
```

`start()` runs during construction. `enqueue()` adds a chunk; `close()` ends production while allowing queued chunks to be read. Use `controller.error(error)` to fail the stream.

## Read with a reader

Using `createStream()` above:

```js
const stream = createStream();
const reader = stream.getReader();

try {
    while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        console.log(value);
    }
} finally {
    reader.releaseLock();
}
// Hello
// streams
```

`read()` waits for a chunk or completion. Errors reject its promise.
The reader locks the stream; `releaseLock()` releases ownership without cancelling it.

## Read with for await...of

Create a fresh stream: consumed chunks cannot be read again.

```js
const stream = createStream();

for await (const chunk of stream) {
    console.log(chunk);
}
// Hello
// streams
```

Use **`for await...of`**, not plain `for...of`: `ReadableStream` is asynchronously iterable.
The loop manages the reader lock automatically. An early `break` cancels the stream by default.

## Asynchronous data

This complete example produces three numbers with a delay:

```js
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
let next = 1;

const stream = new ReadableStream({
    async pull(controller) {
        await delay(500);
        controller.enqueue(next++);

        if (next > 3) {
            controller.close();
        }
    }
});

console.log('Waiting...');

for await (const chunk of stream) {
    console.log(chunk);
}

console.log('Done');
// Waiting...
// 1 (after roughly 500 ms)
// 2 (after roughly 1000 ms)
// 3 (after roughly 1500 ms)
// Done
```

`pull()` runs when more data is needed, including to fill the queue. Its calls do not overlap: the stream waits for the returned promise. A rejected `pull()` promise errors the stream.

While awaiting data, other JavaScript work can run. The reader loop from the previous example also works with this asynchronous source.

## References

- [WHATWG Streams Standard](https://streams.spec.whatwg.org/#rs-class)
- [WHATWG: ReadableStream async iteration](https://github.com/whatwg/streams/blob/main/explainers/readable-stream-async-iteration.md)
