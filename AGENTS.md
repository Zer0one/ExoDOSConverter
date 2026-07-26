# Repository guidelines

- The `macos-port` branch preserves the upstream Git history and contains the
  macOS compatibility work.
- Keep changes suitable for a future upstream pull request: small commits,
  portable behavior, and no personal paths.
- Never commit `conf/conf-exo.conf` with local paths, collection data, ROMs,
  generated sets, caches, virtual environments, or credentials.
- TLS verification must remain enabled by default. Any insecure compatibility
  mode must require explicit user opt-in and produce a warning.
- Run `python3 -m unittest discover -s test -p 'test_macos_port.py'` and the
  existing tests before committing.
