# MANIFEST — shift7_lemmas package

SHA-256 of every file in this package. Files under proofs/ and data/
and NOVELTY_AUDIT.md are byte-identical copies of pilot records; the
source path (relative to the pilot working tree) is given for each.
README.md, MANIFEST.md, and HANDOFF.md were written for this package.

```
241b65be19881c7553ba8a47d4f3688ffbc7075b748765118a769109656650b0  NOVELTY_AUDIT.md
35e37e08503682490cccc048c4f4df96b6c706ba07098bc46e977d580d5be4b1  proofs/ALLQR_CAP_PROOF.md
824ad40e47297c317c6e9b7be364e9f9318eff73bd3fa595d1afd4d2463d5c2e  proofs/N7QR_PROOF.md
4282983cce4cff0ec5cac9c012b1a7c85fadc3ed181939fbfcdb9d8c1e09941b  data/allqr.py
cc141f9b401127f7f424a416235c6f9cbcaeaba9b31a6274757aba8a588e8e4c  data/allqr_results.json
a1c86d511b9bd5647c4609913d579995decdb499fada1e8bba26711da3878217  data/n7qr.py
7638992426a9d3657097eafa69524691d24d0053f9ec7b032cfe994a014b77d2  data/n7qr_results.json
```

## Sources of the copies

| Package file | Pilot source |
|---|---|
| NOVELTY_AUDIT.md | audit_n7qr/NOVELTY_AUDIT.md |
| proofs/ALLQR_CAP_PROOF.md | cycle1024/theory/ALLQR_CAP_PROOF.md |
| proofs/N7QR_PROOF.md | cycle1022/theory/N7QR_PROOF.md |
| data/allqr.py | cycle1023/allqr/allqr.py |
| data/allqr_results.json | cycle1023/allqr/allqr_results.json |
| data/n7qr.py | cycle1022/n7qr/n7qr.py |
| data/n7qr_results.json | cycle1022/n7qr/n7qr_results.json |

Verification performed at assembly: each copied file's SHA-256 was
computed after copying and compared against the SHA-256 of its source;
all seven matched exactly.
