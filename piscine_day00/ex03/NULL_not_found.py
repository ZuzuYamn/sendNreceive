
def get_null_label(object: any) -> str:
    """Return the label of a 'Null' value, or an empty string otherwise."""
    if object is None:
        return "Nothing"
    if isinstance(object, float) and object != object:
        return "Cheese"
    if object is False:
        return "Fake"
    if type(object) is int and object == 0:
        return "Zero"
    if isinstance(object, str) and object == "":
        return "Empty"
    return ""


def NULL_not_found(object: any) -> int:
    """Print a 'Null' value with its type; return 1 if it is not Null."""
    label = get_null_label(object)
    if not label:
        print("Type not Found")
        return 1
    parts = (str(object), str(type(object)))
    details = " ".join(part for part in parts if part)
    print(f"{label}: {details}")
    return 0


def main():
    """Module entry point. Running this file alone prints nothing."""


if __name__ == "__main__":
    main()
