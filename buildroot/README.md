# Rebuilding the Snort lab images

This directory contains Buildroot configuration sets for use with
[`giacobe/buildroot-builder2`](https://github.com/giacobe/buildroot-builder2).
There are separate baselines because the existing defender and attacker guests
do not contain identical userspaces.

## What was recovered from the existing images

Both initramfs archives identify themselves as Buildroot 2024.02.2 and contain
Linux modules for 6.1.24. The two bzImages do not include `IKCONFIG`, so their
complete original kernel `.config` cannot be recovered from the published
artifacts. The supplied `linux.config` therefore starts with the builder's
known-good qemu-x86/v86 configuration and explicitly adds initramfs, packet
capture/BPF, IPv4/netfilter, v86 NIC, serial-console, and VGA-console support.

Observed functional software:

| Function | Buildroot selections |
| --- | --- |
| IDS | `BR2_PACKAGE_SNORT`, which selects DAQ, libpcap, PCRE, libdnet, and zlib |
| Packet investigation | `BR2_PACKAGE_TCPDUMP`, `BR2_PACKAGE_LIBPCAP` |
| Lab programs | `BR2_PACKAGE_PYTHON3`; the programs use only the standard library |
| Static addressing | `BR2_PACKAGE_IPROUTE2`, `BR2_PACKAGE_IFUPDOWN` |
| Rules editing | Vim and Nano |
| Existing attacker extras | Nmap, nping, and ConnMan |
| Boot environment | BusyBox init, eudev, serial `ttyS0`, VGA `tty1` |
| Browser artifacts | full gzip-compressed cpio rootfs and x86 `bzImage` |

Buildroot 2025.02.15 supplies Snort 2.9.20 and DAQ 2.0.7, matching the Snort 2
configuration syntax used by the existing lab. It is the recommended release
for the first reproduction because the builder's supplied profiles were also
developed against it. Moving immediately to the builder's newer default may
introduce unrelated package or Kconfig changes.

## Install the profiles

From the cloned `buildroot-builder2` directory, copy both directories under
`config-sets/` into the builder's own `config-sets/` directory:

```sh
cp -a /path/to/Polylab-Netsec/netsec/snort/buildroot/config-sets/snort-defender config-sets/
cp -a /path/to/Polylab-Netsec/netsec/snort/buildroot/config-sets/snort-attacker config-sets/
```

Use the default builder directory layout. The kernel config paths in the two
defconfigs are relative to that layout.

## Configure and build

```sh
export BUILDROOT_VERSION=2025.02.15
scripts/01-setup-buildroot.sh

scripts/02-build-baseline.sh --config snort-defender
scripts/02-build-baseline.sh --config snort-attacker
```

Script 02 loads `defconfig`, appends `features.fragment`, runs
`make olddefconfig`, and builds. A first build of each profile establishes its
separate output directory under `work/build/`.

To inspect or modify the Buildroot selections interactively:

```sh
. ./.polylinux-builder.env
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-defender" menuconfig
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-attacker" menuconfig
```

To inspect or modify the Linux configuration:

```sh
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-defender" linux-menuconfig
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-attacker" linux-menuconfig
```

After making intentional menu changes, preserve them before rerunning script 02:

```sh
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-defender" savedefconfig
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-defender" linux-update-defconfig

make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-attacker" savedefconfig
make -C "$BUILDROOT_SRC" O="$BUILD_DIR/snort-attacker" linux-update-defconfig
```

Confirm where `savedefconfig` wrote its output before replacing the profile's
`defconfig`; script 02 otherwise restores the checked-in starting configuration
on its next run.

## Script 03 payload boundary

The configurations produced by script 02 are baseline images only. Recovered
guest-specific files are maintained separately under `netsec/snort/payloads/`
for publication and subsequent packaging through script 03. Extracting those
files does not make them part of the baseline.

The current script 03 contract places the selected repository content under
`/root` in the packaged archive. The recovered repositories retain their
original filesystem paths and metadata as source material; any installation or
bootstrapping step required to place them back under `/etc` and `/usr/bin` must
remain an explicit part of the payload workflow rather than a baseline overlay.

Drop-in script 03 replacements that add explicit rootfs-overlay support are
provided under `buildroot-builder2-patch/`. With that patch installed, select a
payload's `rootfs-overlay` directory and pass `--archive-dest /`; script 03 then
performs the guest-specific merge while script 02 remains baseline-only.

The duplicate static-IP scripts, initial attacker address conflict, UDP-only
generator, and unimplemented `DELAY|5` behavior remain exactly as recovered,
as requested. They should be corrected only when the guest images themselves
are deliberately revised.

## Validation after building

For each baseline, verify the commands in `required-commands.txt`, then boot the
pair in v86 with the page's current kernel command line. Functional acceptance
requires:

1. Both guests discover `eth0` and join the same emulated Ethernet segment.
2. The defender remains `10.0.0.10/24`.
3. The attacker replaces its initial address with a random `10.0.0.20-200/24`.
4. `tcpdump -ni eth0` sees the attacker's UDP packets.
5. Snort 2 loads `/etc/snort/snort.conf` and the participant's local rule.
6. `ATTACK_INFO` creates the expected flag file and `found` sends `STOP`.

The configurations have been symbol-checked against the Buildroot 2025.02.15
source tree. A full Linux build and v86 boot test must be performed on Linux;
Buildroot does not support building inside this Windows-synced workspace.
