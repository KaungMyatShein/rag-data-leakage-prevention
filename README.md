# RAG Data Leakage Prevention

Demonstrate authorization before retrieval and output redaction with a synthetic document store. Keyword retrieval is a teaching substitute for vector search.

**Maintainer:** [Kaung Myat Shein](https://github.com/KaungMyatShein) · **Status:** Educational proof of concept · **License:** MIT

## Quick start
Python 3.10+; standard library only.

```bash
python demo.py
python -m unittest -v
```

## Architecture
Synthetic input → security control → structured result. See `security.py` for the implementation and `test_security.py` for regression cases.

## Threat model and limitations
Assume inputs may be untrusted. This is an educational prototype using synthetic data and local execution. It does not establish production security, model robustness, or real-world detection accuracy. Trusted application code must supply identity and permissions where relevant.

## Next steps
Add realistic synthetic test cases, measure false positives and false negatives where relevant, document your own experiments and design decisions, and validate integrations before use.

## Provenance
Initial scaffold generated with AI assistance; no external repository source was intentionally copied.

## License
MIT.
