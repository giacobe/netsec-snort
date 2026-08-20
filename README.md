# Snort incident-response lab

This directory is the faithful reconstruction baseline for:

`https://polylab.ist.psu.edu/netsec/snort/`

The initial baseline mirrors the existing prototype at
`https://polylab.ist.psu.edu/snort/`. It intentionally reuses the prototype's
two Linux kernels and initramfs images rather than rebuilding Buildroot.

## Lab-specific layout

- `index.html` contains only the Snort lab configuration and shared loader.
- `snort.md` contains the participant instructions rendered in the left panel.
- `images/` contains the attacker and Snort kernels and initramfs images.

The reusable page template, CSS, JavaScript, libraries, and BIOS images live in
the parent `/netsec/` directory. See `../README.md` for the shared runtime
contract.

All runtime URLs are relative to this directory. The lab therefore expects the
web server to map this directory to `/netsec/snort/` and to serve `index.html`
for the trailing-slash URL.

## Local smoke test

From the repository root, serve the repository as static files and open:

`http://localhost:<port>/netsec/snort/`

The successful baseline test is:

1. Both v86 instances are created.
2. The Snort serial console reaches its login prompt.
3. Login as `root` requires no password.
4. `eth0` has `10.0.0.10/24` in the Snort VM.
5. UDP packets from the hidden attacker VM reach the Snort VM.

## Deferred Buildroot recovery procedure

Reconstructing the guest build is a separate work item. It should recover or
derive:

1. The Buildroot release and base defconfig.
2. The kernel configuration used by each `bzImage`.
3. The enabled package set and versions for each root filesystem.
4. The rootfs overlay files, permissions, symlinks, and init ordering.
5. The post-build and image-generation steps.
6. A split-CPIO layout suitable for the replacement initramfs design.

That work should produce reproducible configuration and overlay sources. It
must not silently replace the baseline images stored here.

### Deferred guest-image corrections

Keep these items unchanged until the guest images can be rebuilt from
controlled configuration and overlay sources:

1. The guide describes TCP and UDP, while the attacker generates only UDP.
2. Incorrect flags send `DELAY|5`, while the attacker handles only `STOP`.
3. The attacker briefly configures `10.0.0.10` before selecting a random IP.
4. Static IP configuration is duplicated in multiple guest files.
5. Browser checks use fixed `eth0` and `10.0.0.10` answers while randomized
   flag validation remains inside the guests.

See `ENCODING-AUDIT.md` for text that should be normalized when participant
instructions move into the PolyLinux-style Markdown format.

# This is based upon the original "Incident Response Lab" from Dhrupad Joshi
available at [https://github.com/trigerman/IncidentResponseLab]
