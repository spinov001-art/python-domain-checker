# Python Domain Checker — No API Key

Check domain availability across multiple TLDs using direct WHOIS queries. No API key, no signup, zero dependencies.

## Quick Start

```bash
git clone https://github.com/spinov001-art/python-domain-checker.git
cd python-domain-checker

# Check specific domains
python domain_checker.py myapp.com myapp.io myapp.dev

# Or check all TLDs at once
python domain_checker.py
```

## Supported TLDs

.com, .net, .org, .io, .dev, .app, .co, .me, .ai, .xyz

## Use as Library

```python
from domain_checker import check_domain, check_variations

# Single domain
result = check_domain("example.com")
print(result["available"])  # True/False

# All TLDs
results = check_variations("myapp")
available = [r for r in results if r["available"]]
```

## Related

- [Domain Checker on Apify](https://apify.com/knotless_cadence/domain-availability-checker)
- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis)

## License

MIT
