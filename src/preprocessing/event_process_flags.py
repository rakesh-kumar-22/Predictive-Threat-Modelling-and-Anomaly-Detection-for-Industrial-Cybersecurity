import pandas as pd

def process_flags(p):
    return pd.Series({
        "is_systemd": int(p.startswith("systemd")),
        "is_remote_access": int(p == "sshd"),
        "is_container": int(p in ["docker", "dockerd", "containerd-shim"]),
        "is_cloud_agent": int("ssm" in p or "amazon" in p),
        "is_scheduler": int(p in ["cron", "atd", "run-parts"]),
        "is_shell_or_user_tool": int(p in ["sh", "ps"]),
        "is_kernel_worker": int(p.startswith("kworker"))
    })

def event_flags(e):
    return pd.Series({
        "is_file_event": int(e in [
            "openat","close","stat","fstat","lstat",
            "access","fchmod","getdents64"
        ]),
        "is_exec_event": int(e in ["execve","clone","sched_process_exit"]),
        "is_network_event": int(e in [
            "socket","connect","accept4","bind","getsockname"
        ]),
        "is_privilege_event": int(e in [
            "setgid","cap_capable","prctl","mount","umount"
        ]),
        "is_security_event": int(e in [
            "security_file_open","security_bprm_check"
        ]),
        "is_process_control_event": int(e in ["kill","dup","dup2"]),
        "is_memory_event": int(e in [
            "memfd_create","mem_prot_alert"
        ])
    })
