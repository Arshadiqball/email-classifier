# Email Classifier

Classify a support email as billing, bug, or sales. The label comes from the words in the message.

People look this up as `email classification github` when they want source code they can run, read, and change.

## Features

- Billing words map to billing.
- Bug words map to bug.
- Sales words map to sales.
- A message with no signal is rejected.

## Quick start

```bash
python email_classifier.py
python test_email_classifier.py
```

## Example

```python
from email_classifier import classify
print(classify("I need a refund on the invoice")["label"])
```

## How it fits together

classify() returns the label and the words that fired. Use it to route an inbox.

## Limits

Ties are rejected so a person can label the mixed message.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
