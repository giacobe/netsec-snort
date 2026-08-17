# Snort defender payload source

Files recovered byte-for-byte from the original `snort-rootfs.cpio.gz` for
publication as the defender payload repository used by the script 03 stage.

- Source rootfs SHA-256:
  `334b2c29ab634c22ef8f287eeb2ba9c227f0486c51425d256ce18e76c9ca0dfd`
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
