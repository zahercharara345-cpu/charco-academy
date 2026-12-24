/**
 * Module 7 lab, part B: an offline queue.
 *
 * Branch internet drops. A stock count typed during an outage must not be lost, and must not
 * be saved twice when the connection comes back. Each change gets a client_tx_id when it is
 * created. The server keeps the ids it has seen and ignores repeats (idempotency).
 */

export interface Mutation {
  client_tx_id: string;
  kind: "receipt" | "count" | "waste";
  payload: unknown;
  attempts: number;
}

export type SendResult = "ok" | "duplicate" | "rejected" | "network_error";
export type Sender = (m: Mutation) => Promise<SendResult>;

export const MAX_ATTEMPTS = 5;

export class OfflineQueue {
  private items: Mutation[] = [];
  private failed: Mutation[] = [];
  private nextId = 1;

  constructor(private readonly deviceId: string) {}

  /** Add a change and return its client_tx_id, formatted `${deviceId}-${n}` with n = 1, 2, 3... */
  enqueue(kind: Mutation["kind"], payload: unknown): string {
    // TODO: your code here
    throw new Error("TODO");
  }

  get pending(): readonly Mutation[] {
    return this.items;
  }

  get rejected(): readonly Mutation[] {
    return this.failed;
  }

  /**
   * Send pending changes in order, oldest first. For each one, add 1 to attempts, then:
   *  - "ok" or "duplicate": remove it from the queue (the server has it)
   *  - "rejected": move it to the rejected list (bad data, a person must look)
   *  - "network_error": stop flushing and keep it and everything after it, in order.
   *    If its attempts reached MAX_ATTEMPTS, move it to rejected instead and carry on.
   * Return how many were sent successfully ("ok" or "duplicate").
   */
  async flush(send: Sender): Promise<number> {
    // TODO: your code here
    throw new Error("TODO");
  }
}

/** A fake server for tests and practice: remembers ids and answers "duplicate" for repeats. */
export class FakeServer {
  readonly saved: Mutation[] = [];
  private seen = new Set<string>();
  online = true;

  send: Sender = async (m) => {
    if (!this.online) return "network_error";
    if (this.seen.has(m.client_tx_id)) return "duplicate";
    if (m.payload === null) return "rejected";
    this.seen.add(m.client_tx_id);
    this.saved.push(m);
    return "ok";
  };
}
