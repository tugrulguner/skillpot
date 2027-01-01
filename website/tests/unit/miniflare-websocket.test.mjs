import assert from 'node:assert/strict';
import { once } from 'node:events';
import { createRequire } from 'node:module';
import test from 'node:test';

// Resolve from Wrangler's own dependency chain, not a hoisted test copy.
// Retire the scoped override when Miniflare itself selects a patched ws.
const fromWrangler = createRequire(import.meta.resolve('wrangler'));
const { coupleWebSocket, WebSocketPair } = fromWrangler('miniflare');
const fromMiniflare = createRequire(fromWrangler.resolve('miniflare'));
const WebSocket = fromMiniflare('ws');

test('Miniflare bridges text and binary frames through its ws dependency', { timeout: 15000 }, async t => {
  const server = new WebSocket.Server({ host: '127.0.0.1', port: 0 });
  let socket;
  t.after(() => {
    socket?.terminate();
    for (const peer of server.clients) peer.terminate();
    server.close();
  });
  await once(server, 'listening');
  const connection = once(server, 'connection');
  socket = new WebSocket(`ws://127.0.0.1:${server.address().port}`);
  const opened = once(socket, 'open');
  const [peer] = await connection;
  const [bridge, worker] = Object.values(new WebSocketPair());
  worker.accept();
  worker.addEventListener('message', event => worker.send(event.data));
  await coupleWebSocket(peer, bridge);
  await opened;
  for (const payload of ['ready', Buffer.from([0, 255, 42])]) {
    const reply = once(socket, 'message');
    socket.send(payload);
    const [bytes, binary] = await reply;
    assert.equal(binary, Buffer.isBuffer(payload));
    assert.deepEqual(bytes, Buffer.from(payload));
  }
});