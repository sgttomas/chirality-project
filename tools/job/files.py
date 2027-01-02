"""Read and create local job files relative to a held POSIX directory."""

from contextlib import contextmanager
import os
from pathlib import Path
import secrets
import stat


_DIRECTORY = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW


def _parts(path: str) -> list[str]:
    if not isinstance(path, str) or not path.isprintable() or "\\" in path or ":" in path:
        raise ValueError("Expected a plain relative job path")
    parts = path.split("/")
    if any(part in ("", ".", "..") or part != part.strip() for part in parts):
        raise ValueError(f"Ambiguous job path: {path!r}")
    return parts


def _descend(fd, parts):
    for part in parts:
        try:
            child = os.open(part, _DIRECTORY, dir_fd=fd)
        except NotADirectoryError as error:
            raise ValueError(f"Expected an ordinary folder, without links: {part!r}") from error
        finally:
            os.close(fd)
        fd = child
    return fd


def _regular(info):
    return stat.S_ISREG(info.st_mode) and info.st_nlink == 1


def _open_file(parent, name, mode):
    def opener(leaf, flags):
        flags |= os.O_NOFOLLOW | os.O_NONBLOCK | os.O_NOCTTY
        return os.open(leaf, flags, 0o666, dir_fd=parent)

    return open(name, mode, opener=opener)


@contextmanager
def _staged(parent, prefix, data, mode):
    temporary = prefix + secrets.token_hex(16)
    fd = os.open(temporary, os.O_CREAT | os.O_EXCL | os.O_WRONLY, mode, dir_fd=parent)
    try:
        with os.fdopen(fd, "wb") as target:
            target.write(data)
            target.flush()
            os.fsync(target.fileno())
        yield temporary
    finally:
        try:
            os.unlink(temporary, dir_fd=parent)
        except FileNotFoundError:
            pass  # A completed replacement consumed the temporary name.


class Root:
    """Open an existing job directory without following links in its path."""

    def __init__(self, path: str | Path):
        if isinstance(path, Path):
            path = str(path)
        if not isinstance(path, str) or not path.startswith("/"):
            raise ValueError("Expected an absolute job directory")
        self._parts = _parts(path[1:].removesuffix("/"))
        self._fd = -1

    def __enter__(self):
        if self._fd != -1:
            raise ValueError("Job directory already open")
        self._fd = _descend(os.open("/", _DIRECTORY), self._parts)
        return self

    def __exit__(self, *exc):
        fd, self._fd = self._fd, -1
        os.close(fd)

    @property
    def identity(self) -> str:
        info = os.fstat(self._fd)
        return f"{info.st_dev}:{info.st_ino}"

    @contextmanager
    def _directory(self, parts):
        fd = _descend(os.dup(self._fd), parts)
        try:
            yield fd
        finally:
            os.close(fd)

    @contextmanager
    def _parent(self, path):
        *parents, name = _parts(path)
        with self._directory(parents) as fd:
            yield fd, name

    def names(self, path: str) -> list[str]:
        with self._directory(_parts(path)) as directory:
            return sorted(os.listdir(directory))

    def kind(self, path: str) -> str:
        try:
            with self._parent(path) as (parent, name):
                info = os.stat(name, dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            return "missing"
        if stat.S_ISDIR(info.st_mode):
            return "directory"
        if _regular(info):
            return "file"
        raise ValueError(f"Expected a regular file or folder without symbolic or hard links: {path!r}")

    def read(self, path: str) -> bytes:
        with self._parent(path) as (parent, name):
            before = os.stat(name, dir_fd=parent, follow_symlinks=False)
            if not _regular(before):
                raise ValueError(f"Expected a single regular file: {path!r}")
            with _open_file(parent, name, "rb") as source:
                opened = os.fstat(source.fileno())
                if not _regular(opened) or not os.path.samestat(before, opened):
                    raise ValueError(f"File changed while opening: {path!r}")
                return source.read()

    def mkdir(self, path: str) -> None:
        with self._parent(path) as (parent, name):
            os.mkdir(name, dir_fd=parent)

    def create(self, path: str, data: bytes) -> None:
        if not isinstance(data, bytes):
            raise ValueError("Expected file contents as bytes")
        with self._parent(path) as (parent, name):
            if name in {"deliverable.yaml", "ScopeOfWork.md"}:
                # Publish only complete setup records, without overwriting an intervening file.
                with _staged(parent, ".deliverable-", data, 0o666) as temporary:
                    os.link(temporary, name, src_dir_fd=parent, dst_dir_fd=parent, follow_symlinks=False)
                return
            with _open_file(parent, name, "xb") as target:
                target.write(data)

    def replace_prepared(self, path: str, original: bytes, data: bytes) -> None:
        """Publish a complete declaration beside its verified single-writer source."""
        with self._parent(path) as (parent, name):
            before = os.stat(name, dir_fd=parent, follow_symlinks=False)
            if (name != "deliverable.yaml" or not _regular(before)
                    or before.st_uid != os.geteuid() or not before.st_mode & stat.S_IWUSR):
                raise ValueError("Expected an owned, writable prepared declaration.")
            with _staged(parent, ".needs-", data, before.st_mode & 0o666) as temporary:
                if (self.read(path) != original
                        or not os.path.samestat(before, os.stat(name, dir_fd=parent, follow_symlinks=False))):
                    raise ValueError(f"Prepared declaration changed: {path}")
                os.replace(temporary, name, src_dir_fd=parent, dst_dir_fd=parent)
