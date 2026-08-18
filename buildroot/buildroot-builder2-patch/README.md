# buildroot-builder2 rootfs-overlay patch

Drop-in replacements for two files from `giacobe/buildroot-builder2`:

```text
scripts/03-package-payload.sh
scripts/package_rootfs_payload.py
```

The patch retains the original default behavior of placing ordinary payloads
under `/root`. It adds:

- `--archive-dest /` to merge a selected directory at the cpio filesystem root;
- safe archive names without a leading slash;
- `--permissions-file` for Buildroot device-table ownership and modes; and
- automatic discovery of `../permissions.txt` when the selected payload
  directory is named `rootfs-overlay`; and
- in-place replacement that preserves parent-directory ordering required by
  the kernel initramfs unpacker.

## Install in WSL

From `~/buildroot-builder2`:

```sh
cp "/mnt/c/Users/nxg13/OneDrive - The Pennsylvania State University/Documents/ChatGPT/Polylab-Netsec/netsec/snort/buildroot/buildroot-builder2-patch/scripts/03-package-payload.sh" scripts/
cp "/mnt/c/Users/nxg13/OneDrive - The Pennsylvania State University/Documents/ChatGPT/Polylab-Netsec/netsec/snort/buildroot/buildroot-builder2-patch/scripts/package_rootfs_payload.py" scripts/
chmod 755 scripts/03-package-payload.sh scripts/package_rootfs_payload.py
```

If the files were copied through a Windows filesystem, normalize line endings
in WSL before running them:

```sh
sed -i 's/\r$//' scripts/03-package-payload.sh scripts/package_rootfs_payload.py
```

## Package the attacker

```sh
scripts/03-package-payload.sh \
  --baseline artifacts/snort-attacker-20260817-122328 \
  --repo https://github.com/giacobe/netsec-snort \
  --payload-subdir payloads/attacker/rootfs-overlay \
  --archive-dest / \
  --output-prefix packaged-attacker \
  --output packaged \
  --force
```

## Package the defender

Replace the baseline timestamp with the defender artifact directory produced by
script 02:

```sh
scripts/03-package-payload.sh \
  --baseline artifacts/snort-defender-YYYYMMDD-HHMMSS \
  --repo https://github.com/giacobe/netsec-snort \
  --payload-subdir payloads/defender/rootfs-overlay \
  --archive-dest / \
  --output-prefix packaged-defender \
  --output packaged \
  --force
```

Do not put a leading slash on `--payload-subdir`; it is relative to the cloned
repository. The `/` supplied to `--archive-dest` is the destination inside the
cpio archive.

The packager automatically applies `payloads/<machine>/permissions.txt`. An
explicit repository-relative file can instead be selected with:

```sh
--permissions-file payloads/attacker/permissions.txt
```
