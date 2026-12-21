# homelab-starter-kit

Plan a home lab startup order from service dependencies.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `python -c 'from app import layers; print(layers({"web":["db"],"db":[]}))'` to start db before web. Check each layer for readiness before starting the next. If a probe fails, stop new starts and recover the failed dependency.

## Limitations

An offline dependency planner. No host configuration or remote commands.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
