"""The excuse that is honest past the point of safety."""


class Confession:
    def __init__(self, attempts: int, culprit: str) -> None:
        self.attempts = attempts
        self.culprit = culprit

    def render(self) -> str:
        return (
            f"Honestly? I finished it {self.attempts} times; each time "
            f"{self.culprit} moved the goalposts, so version four is the "
            "one you'll get tomorrow."
        )


def emit() -> None:
    import pathlib

    line = Confession(3, "someone").render()
    assert "\n" not in line
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
