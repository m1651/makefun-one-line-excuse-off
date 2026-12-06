import os

EXCUSE = (
    "The cron job wasn't deleting backups, it was Marie Kondo-ing prod "
    "— and nothing in that S3 bucket sparked joy."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
