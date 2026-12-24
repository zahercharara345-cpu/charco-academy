# Module 6 lab: TypeScript and React logic for receiving

Write the rules behind the receiving screen in TypeScript: unit conversion, form validation, price alerts and a React-style reducer. Run `npm run typecheck` too: TypeScript errors count as failures.

## How to work

Open src/receiving.ts and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-06-typescript-receiving
npm install && npm test
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `toBaseUnits`, `costPerBaseUnit` | Types, interfaces, arrays |
| 2 | `validateLine`, `priceAlert`, `receiptTotal` | Validation, never trusting input |
| 3 | `receivingReducer` | Immutable state, the React way |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. Stretch: build a small Vite + React page that uses your reducer (`npm create vite@latest`).
3. One bug you hit and how you found it.
