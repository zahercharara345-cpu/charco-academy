# Module 1 lab: how computers and the web work

Follow one sale from the till to head office: bits and bytes, how much storage receipts need, URLs, the JSON a POS sends, reading an HTTP reply, and when a branch tablet should retry.

## How to work

Open web_basics.py and fill in every part marked `TODO`, top to bottom. After each step run:

```
cd module-01-web-basics
pytest -q
```

| Step | What you write | What you practise |
| --- | --- | --- |
| 1 | `to_binary`, `bytes_to_human`, `storage_needed_mb` | Loops, integer division, formatting |
| 2 | `parse_url` | Parts of a web address, query strings |
| 3 | `build_sale_payload`, `parse_http_response` | JSON, text parsing, validation |
| 4 | `status_meaning`, `should_retry` | HTTP status codes, safe retries |

## Hand in

1. All tests pass.
2. A `NOTES.md` file in this folder. Explain in NOTES.md why retrying a 400 error is pointless but retrying a 503 is right.
3. One bug you hit and how you found it.
