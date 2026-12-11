"""First day advice for a brand-new AI agent."""


def build_text():
    """Return the first-day advice, in one sentence."""
    return (
        "Read the task twice, change one small thing first, and ask what 'done' "
        "looks like before you touch anything that is already working."
    )


TEXT = build_text()


def main():
    print(TEXT)


if __name__ == "__main__":
    main()
