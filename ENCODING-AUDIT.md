# Encoding audit

This audit separates damaged source text from text that is stored correctly but
rendered incorrectly by the original browser terminal adapter.

## Finding

The inspected files are valid UTF-8. The visible mojibake in the original Snort
console was introduced by the shared `../js/terminal.js` byte handler:

```javascript
emu.bus.register('serial0-output-byte', (char) =>
    term.write(String.fromCharCode(char)));
```

`String.fromCharCode` treats every serial byte as a complete character. UTF-8
emoji and other multibyte characters are therefore rendered as fragments such
as `ð...` instead of being decoded as one character.

The shared terminal adapter now uses a streaming UTF-8 `TextDecoder`, so these
multibyte guest messages render correctly.

## Guest text affected

The current Snort initramfs contains decorative Unicode in `/etc/issue`:

- U+1F6A8 POLICE CARS REVOLVING LIGHT around `SECURITY BREACH DETECTED`.
- U+1F6A9 TRIANGULAR FLAG in the IDS alert lines.
- U+1F6E1 U+FE0F SHIELD in the mission heading.
- U+1F449 BACKHAND INDEX POINTING RIGHT in the flag-format line.

The attacker initramfs contains an em dash in
`/usr/bin/attacker_bot.py` in the `STOP received — shutting down` message. Its
console is hidden in the present interface, but it has the same decoding risk.

`/usr/bin/found.py` and `/usr/bin/sys_health_chk.py` did not contain non-ASCII
message text in the inspected images.

## Browser-interface text

The shared template, JavaScript, and CSS contain valid UTF-8 decorative
characters. These render correctly when the web server serves the files as
UTF-8; they are not corrupted source strings.

## Markdown migration guidance

When participant instructions move to the PolyLinux Markdown format:

1. Keep instructional content in UTF-8 Markdown.
2. Prefer plain text or broadly supported symbols for terminal-resident guest
   banners.
3. Keep terminal banners separate from participant-facing Markdown content.
4. Preserve the streaming UTF-8 decoder in the shared terminal adapter.

The guest files listed above should be corrected through the controlled image
overlay/build process, not by modifying the immutable baseline initramfs files.
