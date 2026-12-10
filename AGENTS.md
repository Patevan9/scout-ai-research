# Project Tolliver — Hardware integration safety policy

Owner-directed standing requirement (2026-12-09). Applies to all present and future Tolliver, Scout and Patevan projects, including Companion, AI/core, research, cleanup and robot adapters. Read before any embodiment work. This supplements existing project rules; it does not authorize implementation or change current priorities.

## Non-negotiable: stability over features

**Tolliver is a removable software guest of the robot, not a replacement for its operating system.**

- Never erase, replace, reflash, root or unlock the manufacturer's operating system, firmware, bootloader or protected control boards for Tolliver integration. Do not overwrite or repartition factory storage, or replace the native OS with Android.
- Never dismantle, rewire or physically modify a robot to install Tolliver. Manufacturer-approved routine maintenance is separate.
- Preserve factory motion control, balance, watchdogs, emergency stops and all safety systems. Never bypass them. A language model must not directly control actuators.
- Use only officially supported SDKs, documented APIs and supported application installation methods. Prefer an external Android device/computer over local Wi-Fi, or a removable application on a vendor-supported onboard development computer. If neither is supported, stop and reconsider the hardware.
- Require a documented non-destructive uninstall, rollback and recovery path. Disconnecting or removing Tolliver must leave ordinary factory operation intact. Do not assume a factory reset is an acceptable rollback.
- Verify the exact robot edition and its supported interfaces with the manufacturer; distinguish vendor claims, plans, simulation results and real hardware tests. Resolve conflicting answers before committing to hardware.
- Test in simulation first; then separately approved, supervised, low-risk hardware tests. Establish safe behavior for crashes, lost connections, low battery and reboot before expanding autonomy. Do not assume unattended operation is safe.
- Preserve Tolliver's model-independent identity and existing memory boundaries; keep truth and habits separate. Robot hardware is optional and replaceable. Keep recoverable backups of Tolliver's own data separate from factory software.
- No new hardware purchase, subscriptions, destructive experiments, implementation or architecture changes are authorized by this policy. Research and proposals only until Patrick explicitly approves each subsequent stage. Report uncertainties and blockers; never silently expand scope.

If any proposed integration requires violating a rule above, stop and report it to Patrick instead of proceeding. These constraints apply regardless of robot vendor, model, future hardware or project rename.

## Agent handoff

Read this policy in future sessions even if no previous conversation is available. Preserve it when creating or renaming repositories, and carry it into any future embodiment design, adapter or review. Existing repository-specific development and PR approval processes remain in force.
