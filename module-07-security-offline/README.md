# Module 7 lab: security and offline sync

Decide who may do what at which branch, hide costs from people who should not see them, and keep branch changes safe while the internet is down.

## How to work

Open src/access.ts and src/offlineQueue.ts and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-07-security-offline
npm install && npm test
```

| Step | What you write | What you practise |
| --- | --- | --- |
| A | `can`, `showCost`, `stripCosts` | Roles, deny by default, data minimisation |
| B | `OfflineQueue.enqueue`, `OfflineQueue.flush` | Idempotency, retries, ordering |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. In NOTES.md, explain why the database must enforce the same rules as the app.
3. One bug you hit and how you found it.
