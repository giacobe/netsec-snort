---
title: "Snort Lab"
short_title: "Snort"
panel_title: "Investigation Guide"
---

## START: Did You See That?

Something feels off on this machine. There are no alerts, but the network is not quiet.

Snort is installed. It should be catching something. Either there is no attack, or the system is completely blind. Your job is to determine which is true.

Throughout the lab:

- Read each step carefully.
- Use the Snort terminal on the right to investigate.
- Record the interface, attacker address, destination port, and payload keyword you discover.
- Refer to the Quick Reference if you need help.

## 1: Get On the Machine

Wait for the Snort VM on the right to reach its login prompt.

At the prompt, enter:

```text
root
```

No password is required. Press **Enter**.

## 2: Find Where Traffic Arrives

A network interface is the connection point between the machine and the network. All incoming and outgoing traffic passes through it. You must identify the active interface before telling Snort what to monitor.

Run:

```bash
ip addr show
```

Look for an interface marked `UP` that has an IPv4 address. Record both its interface name and address.

> The defender in this lab uses `10.0.0.10`. Do not confuse that address with the randomized attacker address you will discover later.

## 3: Determine Why Snort Is Silent

Snort detects traffic by applying rules. Without appropriate rules, it can observe packets without reporting anything useful.

The local rules file is:

```text
/etc/snort/rules/local.rules
```

Inspect it:

```bash
cat /etc/snort/rules/local.rules
```

The file is intentionally mostly empty. You need to add a rule that reveals the suspicious traffic.

A basic Snort rule has this form:

```text
alert <protocol> <source-ip> <source-port> -> <destination-ip> <destination-port> (msg:"label"; sid:1000001; rev:1;)
```

Important fields:

- `alert` tells Snort to report a match.
- The protocol identifies the traffic type to inspect.
- Source and destination addresses may be specific addresses, networks, or `any`.
- Source and destination ports may be numbers or `any`.
- `msg` labels the resulting alert.
- `sid` is a unique rule identifier. Begin local rules at `1000001`.

## 4: Write the Rules

Open the rules file with the editor you prefer:

```bash
nano /etc/snort/rules/local.rules
```

or:

```bash
vi /etc/snort/rules/local.rules
```

Add your rules one per line and save the file.

In `nano`, save with **Ctrl+O** and exit with **Ctrl+X**.

In `vi`, press `i` to insert text. When finished, press **Esc**, enter `:wq`, and press **Enter**.

## 5: Start Snort

Start Snort and point it at the interface you found earlier:

```bash
snort -A console -q -i <interface>
```

Replace `<interface>` with the actual interface name.

- `-A console` prints alerts in the terminal.
- `-q` suppresses the startup banner.
- `-i` chooses the interface to monitor.

After Snort starts, the prompt will not immediately return. Snort is listening. Give it several seconds for alerts to appear.

## 6: Read the Alerts

A matching alert resembles:

```text
[**] [1:1000001:1] UDP TRAFFIC [**]
[Priority: 0] {UDP} 10.0.0.138:48752 -> 10.0.0.10:3306
```

Record:

1. The source address. This is the attacker.
2. The destination port on `10.0.0.10`.

For the flag, you will need only the final octet of the attacker's address. For example, the final octet of `10.0.0.138` is `138`.

## 7: Inspect the Packet Payload

The alerts reveal addresses and ports, but not the complete packet contents.

Stop Snort with **Ctrl+C**, then run it in packet-sniffer mode:

```bash
snort -v -d -e -i <interface>
```

Look at the readable text in the payload. You should see packets resembling:

```text
PKT:604 ghost
```

Record the keyword following the packet sequence number.

## 8: Build and Submit the Flag

Construct the flag in this format:

```text
<keyword>_<attacker-last-octet>_<destination-port>
```

Using example values, a flag might look like:

```text
ghost_138_3306
```

Use the values from your own session, not the example.

Run:

```bash
found
```

Enter your flag when prompted. A correct flag stops the attack.

## REF: Quick Reference

| Task | Command |
| --- | --- |
| Log in | `root` |
| Show interfaces and addresses | `ip addr show` |
| Read the local rules | `cat /etc/snort/rules/local.rules` |
| Edit with nano | `nano /etc/snort/rules/local.rules` |
| Edit with vi | `vi /etc/snort/rules/local.rules` |
| Run Snort alerts | `snort -A console -q -i <interface>` |
| Run Snort packet display | `snort -v -d -e -i <interface>` |
| Stop the foreground command | **Ctrl+C** |
| Submit the flag | `found` |
