import os

os.umask(0o022)

LINE = (
    "Sorry — I remembered at 11:58 p.m., panicked, and texted "
    "'HAPPY BIRTHDAY!!' to a Kevin I hadn't spoken to since 2019. "
    "He replied 'thanks?' so at least someone felt celebrated."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as entry:
        entry.write(LINE)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
