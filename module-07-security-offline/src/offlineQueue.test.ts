import { describe, expect, it } from "vitest";
import { FakeServer, MAX_ATTEMPTS, OfflineQueue } from "./offlineQueue";

describe("offline queue", () => {
  it("gives each change a device-scoped id", () => {
    const q = new OfflineQueue("tab7");
    expect(q.enqueue("count", { item: "ING-004", qty: 9400 })).toBe("tab7-1");
    expect(q.enqueue("waste", { item: "ING-009", qty: 300 })).toBe("tab7-2");
    expect(q.pending).toHaveLength(2);
  });

  it("keeps everything while offline, in order", async () => {
    const q = new OfflineQueue("tab7");
    const server = new FakeServer();
    server.online = false;
    q.enqueue("count", 1);
    q.enqueue("count", 2);
    expect(await q.flush(server.send)).toBe(0);
    expect(q.pending.map((m) => m.payload)).toEqual([1, 2]);
    expect(q.pending[0]!.attempts).toBe(1);
  });

  it("sends when back online and never saves twice", async () => {
    const q = new OfflineQueue("tab7");
    const server = new FakeServer();
    q.enqueue("count", 1);
    await server.send({ ...q.pending[0]!, attempts: 0 }); // it reached the server, but the reply was lost
    q.enqueue("count", 2);
    expect(await q.flush(server.send)).toBe(2);
    expect(server.saved.map((m) => m.payload)).toEqual([1, 2]);
    expect(q.pending).toHaveLength(0);
  });

  it("moves bad data aside and carries on", async () => {
    const q = new OfflineQueue("tab7");
    const server = new FakeServer();
    q.enqueue("waste", null);
    q.enqueue("waste", 5);
    expect(await q.flush(server.send)).toBe(1);
    expect(q.rejected.map((m) => m.payload)).toEqual([null]);
  });

  it("gives up after MAX_ATTEMPTS network errors", async () => {
    const q = new OfflineQueue("tab7");
    const server = new FakeServer();
    server.online = false;
    q.enqueue("count", 1);
    for (let i = 0; i < MAX_ATTEMPTS; i++) await q.flush(server.send);
    expect(q.pending).toHaveLength(0);
    expect(q.rejected).toHaveLength(1);
  });
});
