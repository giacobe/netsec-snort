# Snort attacker payload source

Files recovered byte-for-byte from the original `attacker-rootfs.cpio.gz` for
publication as the attacker payload repository used by the script 03 stage.

- Source rootfs SHA-256:
  `080f0b06d92427c9574f1a56e7dbd74bc7fe80c91f15da2319e75bd5df710cee`
- `rootfs-overlay/` preserves each file's original absolute destination beneath
  a repository-relative root.
- `permissions.txt` records original ownership and Unix modes.
- `SHA256SUMS` verifies the recovered bytes.

Verify on Linux with:

```sh
sha256sum -c SHA256SUMS
```

This repository is payload input. It is deliberately not referenced by the
script 02 Buildroot baseline configuration.
