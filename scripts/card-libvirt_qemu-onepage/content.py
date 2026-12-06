"""libvirt and QEMU in scripts: virsh, qemu-img and plain QEMU without a
window, what goes wrong, the domain XML and the Python API, and tested
recipes, from the documentation in ~/Projects/zzz/docs/libvirt_qemu. The
typesetting keeps what fits into one page, the most important first."""
from pathlib import Path

SOFTWARE = {
    "name": "libvirt",
    "version": "11.3.0 · QEMU 10.0.13",
    "author": "Aljaž Mlinarič",
    # the folder of the scripts that make this card: this content and the
    # design in onepage.py
    "source": "https://github.com/aljazmc/libreoffice-scripts/tree/main/"
              f"scripts/{Path(__file__).parent.name}",
}


def code(*lines):
    return ("code", "\n".join(lines))


RUNNING = {"title": "Running VMs headless", "chapters": [
    {"title": "The pieces", "weight": 0, "blocks": [
        ("terms", [
            ("QEMU", "runs the VM: `qemu-system-x86_64`"),
            ("KVM", "the kernel's acceleration: `-accel kvm`"),
            ("qemu-img", "creates and converts disk images"),
            ("libvirt", "keeps VMs as XML \"domains\", with "
                        "networks and storage pools"),
            ("virsh", "libvirt's command line"),
            ("virt-install", "creates a domain from options"),
        ]),
    ]},
    {"title": "Two connections", "weight": 0, "blocks": [
        ("terms", [
            ("qemu:///session", "your VMs, run as you; user-mode "
                                "network; files in `~/.config` and "
                                "`~/.local/share/libvirt`"),
            ("qemu:///system", "run by libvirtd as libvirt-qemu; "
                               "NAT and bridges; virt-manager's "
                               "default"),
        ]),
        code("export LIBVIRT_DEFAULT_URI=\\",
             "  qemu:///session",
             "virsh -c qemu:///system list --all"),
        ("text", "Each connection has its own VMs: a VM made in one "
                 "is not listed in the other."),
    ]},
    {"title": "Life of a domain", "weight": 0.05, "blocks": [
        ("terms", [
            ("define f.xml", "store it; `undefine` forgets it"),
            ("start, destroy", "power on; pull the plug"),
            ("shutdown, reboot", "ask the guest, over ACPI"),
            ("suspend, resume", "pause and continue"),
            ("list --all", "also the stopped ones; `--name`"),
            ("domstate --reason", "\"shut off (destroyed)\""),
            ("dumpxml, edit", "show or edit, validated"),
            ("console", "the serial console; leave with Ctrl+]"),
        ]),
    ]},
    {"title": "Exit status", "weight": 0.1, "blocks": [
        ("text", "virsh exits 1 on an error, with \"error: failed to "
                 "get domain 'x'\" on stderr. `undefine` keeps the "
                 "disks; `--remove-all-storage` deletes them, an "
                 "overlay as well as a disk of its own."),
    ]},
    {"title": "No window", "weight": 0.1, "blocks": [
        ("terms", [
            ("-nographic", "serial console on stdin and stdout"),
            ("-display none", "no window, monitor elsewhere"),
            ("-no-reboot", "exit when the guest reboots"),
            ("-daemonize", "detach; give `-pidfile` an absolute "
                           "path, a relative one was never written"),
            ("-monitor unix:m.sock,\nserver,nowait",
             "commands for a running VM"),
        ]),
        ("text", "In libvirt: `--graphics none` and a serial console, "
                 "`--noautoconsole` so virt-install returns."),
    ]},
    {"title": "Information", "weight": 0.15, "blocks": [
        ("terms", [
            ("dominfo", "state, CPUs, memory"),
            ("domblklist", "the disks; `domiflist` the NICs"),
            ("domifaddr", "guest addresses, from DHCP leases"),
            ("nodeinfo", "the host's CPUs and memory"),
            ("virt-host-validate", "can this host run KVM"),
        ]),
    ]},
    {"title": "The QEMU monitor", "weight": 0.2, "blocks": [
        ("text", "For a QEMU started without libvirt:"),
        code("qemu-system-x86_64 … -monitor \\",
             "  unix:m.sock,server,nowait",
             "echo 'info status' |",
             "  socat - unix-connect:m.sock",
             "echo system_powerdown |",
             "  socat - unix-connect:m.sock"),
        ("text", "Under libvirt: `virsh qemu-monitor-command vm --hmp "
                 "'info status'`."),
    ]},
    {"title": "Where things are", "weight": 0.25, "blocks": [
        ("terms", [
            ("session XML", "`~/.config/libvirt/qemu/`"),
            ("session logs", "`~/.cache/libvirt/qemu/log/`"),
            ("system images", "`/var/lib/libvirt/images`"),
            ("system logs", "`/var/log/libvirt/qemu/`"),
        ]),
    ]},
    {"title": "This host", "weight": 0.3, "blocks": [
        ("text", "KVM works; the user is in the `kvm` and `libvirt` "
                 "groups, so `qemu:///system` needs no sudo. Not "
                 "installed: guestfish, virt-customize, virt-viewer."),
    ]},
]}

PRACTICES = {"title": "Pitfalls and good practices", "chapters": [
    {"title": "shutdown only asks", "weight": 0, "blocks": [
        ("text", "`virsh shutdown` sends ACPI: a guest without an "
                 "ACPI handler (here a busybox shell) still ran 5 s "
                 "later. Wait with a timeout, then `destroy`:"),
        code("virsh shutdown vm",
             "for i in $(seq 60); do",
             "  [ \"$(virsh domstate vm)\" = \\",
             "    \"shut off\" ] && break",
             "  sleep 1",
             "done",
             "virsh destroy vm 2>/dev/null"),
    ]},
    {"title": "Overlays need -F", "weight": 0.05, "blocks": [
        ("text", "`qemu-img create -b base.qcow2` without `-F` "
                 "fails: \"Backing file specified without backing "
                 "format\". Never change a base that overlays use."),
    ]},
    {"title": "Memory for the guest", "weight": 0.05, "blocks": [
        ("text", "With 512 MiB the host's 94 MB initramfs failed: "
                 "\"Initramfs unpacking failed: write error\", then a "
                 "kernel panic. 1 GiB booted."),
    ]},
    {"title": "Session networking", "weight": 0.1, "blocks": [
        ("text", "Session VMs cannot use the system's `default` "
                 "network. User-mode networking is NAT only: no ping, "
                 "and nothing comes in without a port forward, "
                 "`hostfwd` in QEMU, `<portForward>` in libvirt."),
    ]},
    {"title": "Permissions", "weight": 0.1, "blocks": [
        ("text", "System VMs run as libvirt-qemu: images in your home "
                 "must be readable by it, or live in "
                 "`/var/lib/libvirt/images`."),
    ]},
    {"title": "Pools appear by themselves", "weight": 0.15, "blocks": [
        ("text", "virt-install and virt-clone register the folder of "
                 "every disk they use as a storage pool named after "
                 "it: a clone here left a pool `vm`. Remove it with "
                 "`pool-destroy` and `pool-undefine`."),
    ]},
    {"title": "The default network", "weight": 0.15, "blocks": [
        ("text", "Here it exists but is inactive and not "
                 "autostarted:"),
        code("virsh -c qemu:///system \\",
             "  net-start default",
             "virsh -c qemu:///system \\",
             "  net-autostart default"),
    ]},
    {"title": "UEFI and snapshots", "weight": 0.2, "blocks": [
        ("text", "UEFI VMs keep an NVRAM file: `undefine --nvram`. "
                 "Snapshots of UEFI VMs or of raw disks must be "
                 "external: `--disk-only`."),
    ]},
    {"title": "Good habits", "weight": 0.25, "blocks": [
        ("bullets", [
            "virtio for disk, network and video",
            "`host-passthrough` CPU unless VMs migrate",
            "`discard='unmap'` and `fstrim` keep images small",
            "throwaway VMs on qcow2 overlays",
            "`virsh edit`, never the files under `/etc/libvirt`",
        ]),
    ]},
    {"title": "Waiting for the guest", "weight": 0.3, "blocks": [
        ("text", "`virsh start` returns when QEMU runs, not when the "
                 "guest has booted. Poll for what you need: a line in "
                 "the serial log, `domifaddr`, an open SSH port. A "
                 "fixed `sleep` breaks on a busy host."),
    ]},
    {"title": "Clean up in scripts", "weight": 0.35, "blocks": [
        code("trap 'virsh destroy vm",
             "  2>/dev/null; virsh undefine",
             "  vm >/dev/null' EXIT"),
        ("text", "Otherwise a failed run leaves a defined VM, and the "
                 "next `define` fails: \"domain 'vm' already exists "
                 "with uuid …\"."),
    ]},
    {"title": "Redefining", "weight": 0.2, "blocks": [
        ("text", "XML without a `<uuid>` defines a new domain, so "
                 "defining it again under the same name fails. Edit "
                 "what `virsh dumpxml` gives, which has the uuid, and "
                 "`define` that."),
    ]},
    {"title": "Python prints errors too", "weight": 0.4, "blocks": [
        ("text", "libvirt writes every error to stderr even when the "
                 "exception is caught. Silence it:"),
        code("libvirt.registerErrorHandler(",
             "    lambda *a: None, None)"),
    ]},
]}

API = {"title": "Domain XML and Python", "chapters": [
    {"title": "A domain", "weight": 0, "blocks": [
        code("<domain type='kvm'>",
             " <name>vm</name>",
             " <memory unit='GiB'>4</memory>",
             " <vcpu>4</vcpu>",
             " <os firmware='efi'>",
             "  <type arch='x86_64'",
             "   machine='q35'>hvm</type>",
             " </os>",
             " <cpu mode='host-passthrough'/>",
             " <devices>",
             "  <disk type='file' device='disk'>",
             "   <driver name='qemu'",
             "    type='qcow2' discard='unmap'/>",
             "   <source file='/v/vm.qcow2'/>",
             "   <target dev='vda'",
             "    bus='virtio'/>",
             "  </disk>",
             "  <interface type='network'>",
             "   <source network='default'/>",
             "   <model type='virtio'/>",
             "  </interface>",
             "  <console type='pty'/>",
             " </devices>",
             "</domain>"),
        ("text", "Leave out `firmware` for BIOS. In the session use "
                 "`<interface type='user'>`."),
    ]},
    {"title": "More devices", "weight": 0.05, "blocks": [
        ("terms", [
            ("cdrom", "`<disk device='cdrom'>` with `bus='sata'` "
                      "and `<readonly/>`"),
            ("serial to a file", "`<serial type='file'><source "
                                 "path='…'/>`"),
            ("kernel boot", "`<kernel>`, `<initrd>`, `<cmdline>` "
                            "in `<os>`"),
            ("shared folder", "`<filesystem>` with virtiofs, and "
                              "shared memfd memory"),
        ]),
    ]},
    {"title": "Python: libvirt", "weight": 0.05, "blocks": [
        code("import libvirt",
             "c = libvirt.open(",
             "    \"qemu:///session\")",
             "dom = c.defineXML(xml)",
             "dom.create()          # start",
             "state, maxmem, mem, ncpu, t = \\",
             "    dom.info()",
             "if state == (libvirt.",
             "        VIR_DOMAIN_RUNNING):",
             "    dom.destroy()",
             "dom.undefine()",
             "c.close()"),
    ]},
    {"title": "More of the API", "weight": 0.1, "blocks": [
        ("terms", [
            ("listAllDomains()", "every defined domain"),
            ("lookupByName(n)", "raises `libvirtError`; code 42 is "
                                "`VIR_ERR_NO_DOMAIN`"),
            ("dom.XMLDesc()", "the XML; parse with ElementTree"),
            ("dom.isActive()", "running or not"),
            ("dom.shutdown()", "the ACPI request"),
            ("openReadOnly(uri)", "for monitoring"),
            ("getLibVersion()", "11003000 is 11.3.0"),
        ]),
    ]},
    {"title": "Change a definition", "weight": 0.15, "blocks": [
        code("virt-xml vm --edit --memory 1536",
             "virt-xml vm --add-device \\",
             "  --disk size=10",
             "virsh setvcpus vm 4 --config",
             "virsh attach-disk vm /v/d.qcow2 \\",
             "  vdb --subdriver qcow2 \\",
             "  --persistent"),
        ("text", "`--config` changes the next start, `--live` the "
                 "running VM."),
    ]},
    {"title": "Events and stats", "weight": 0.2, "blocks": [
        ("terms", [
            ("virsh event --all\n--loop", "print lifecycle events"),
            ("domstats", "CPU, memory, block and net counters"),
            ("domblkstat vm vda", "reads and writes of one disk"),
            ("guestinfo", "needs the guest agent"),
        ]),
    ]},
]}

RECIPES = {"title": "Recipes", "chapters": [
    {"title": "Disk images", "weight": 0, "blocks": [
        code("qemu-img create -f qcow2 \\",
             "  d.qcow2 20G",
             "qemu-img create -f qcow2 \\",
             "  -b base.qcow2 -F qcow2 ov.qcow2",
             "qemu-img info --backing-chain \\",
             "  ov.qcow2",
             "qemu-img resize d.qcow2 +10G",
             "qemu-img convert -O qcow2 \\",
             "  in.vmdk out.qcow2",
             "qemu-img check d.qcow2"),
        ("text", "qcow2 grows as written; `convert` also compacts, "
                 "and reads vdi, vhdx and vmdk."),
    ]},
    {"title": "Boot a kernel with QEMU", "weight": 0.05, "blocks": [
        code("v=$(uname -r)",
             "(sleep 10; echo 'uname -r'",
             " sleep 2; echo 'poweroff -f') |",
             "timeout 60 qemu-system-x86_64 \\",
             "  -accel kvm -cpu host -m 1024 \\",
             "  -nographic -no-reboot \\",
             "  -kernel /boot/vmlinuz-$v \\",
             "  -initrd /boot/initrd.img-$v \\",
             "  -append 'console=ttyS0 \\",
             "rdinit=/bin/sh quiet' \\",
             "  -drive file=ov.qcow2,if=virtio"),
        ("text", "The host's own kernel as a guest: a test VM with "
                 "nothing downloaded. Exit 0 after `poweroff -f`."),
    ]},
    {"title": "An installed VM", "weight": 0.1, "blocks": [
        code("virt-install --name deb13 \\",
             "  --memory 4096 --vcpus 4 \\",
             "  --osinfo debian13 \\",
             "  --disk size=20 \\",
             "  --cdrom debian-13-netinst.iso"),
        ("text", "`--import` with an existing disk skips the "
                 "installer; `--graphics none --noautoconsole` for "
                 "scripts."),
    ]},
    {"title": "Snapshots and clones", "weight": 0.15, "blocks": [
        code("virsh snapshot-create-as vm \\",
             "  --name clean",
             "virsh snapshot-list vm --name",
             "virsh snapshot-revert vm clean",
             "virsh snapshot-delete vm clean",
             "virt-clone --original vm \\",
             "  --name vm2 --auto-clone"),
    ]},
    {"title": "Storage pools", "weight": 0.2, "blocks": [
        code("virsh pool-define-as p dir \\",
             "  --target /v/pool",
             "virsh pool-build p",
             "virsh pool-start p",
             "virsh vol-create-as p d.qcow2 \\",
             "  10G --format qcow2"),
    ]},
    {"title": "SSH into a session VM", "weight": 0.25, "blocks": [
        code("qemu-system-x86_64 … -nic \\",
             "  user,model=virtio-net-pci,\\",
             "hostfwd=tcp::2222-:22",
             "ssh -p 2222 user@127.0.0.1"),
    ]},
    {"title": "Every VM, its state", "weight": 0.3, "blocks": [
        code("for d in $(virsh list --all \\",
             "    --name); do",
             "  printf '%s\\t%s\\n' \"$d\" \\",
             "    \"$(virsh domstate \"$d\")\"",
             "done"),
    ]},
    {"title": "A disk to a running VM", "weight": 0.35, "blocks": [
        code("qemu-img create -f qcow2 \\",
             "  /v/data.qcow2 10G",
             "virsh attach-disk vm \\",
             "  /v/data.qcow2 vdb \\",
             "  --subdriver qcow2 --live \\",
             "  --config"),
    ]},
    {"title": "Back up a VM's disk", "weight": 0.4, "blocks": [
        code("virsh destroy vm 2>/dev/null",
             "qemu-img convert -O qcow2 -c \\",
             "  /v/vm.qcow2 /backup/vm.qcow2",
             "virsh dumpxml vm > /backup/vm.xml",
             "# -c compresses; VM must be off"),
    ]},
]}

DOCUMENT = {
    "title": "libvirt and QEMU headless reference",
    "quarters": [RUNNING, PRACTICES, API, RECIPES],
}
