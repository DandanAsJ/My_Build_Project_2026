import re

def extract_receiver_name(email_content):
    """
    Extracts the receiver's name from an email.
    Supports different greetings like:
    - "Hi John,"
    - "Hello Lisa,"
    - "Dear Mr. Smith,"
    - "Hey Alex,"
    """
    greetings = ["Hi", "Hello", "Dear", "Hey", "Mr", "Miss", "Mrs", "Dr"]
    # \b: A word boundary to ensure it matches the whole word.
    # ("|".join(greetings)): Creates an "OR" group for any of the words in the list.
    pattern = r"\b(" + "|".join(greetings) + r")\s+(\w+)" # Match "Greeting Name"

    match = re.search(pattern, email_content, re.IGNORECASE)
    return match.group(2) if match else None


def extract_sender_name(email_content):
    """
        Extracts the sender's name from an email.
        Assumes the sender's name appears after common closings like:
        "Regards,", "Cheers,", "Thanks,", "Best,", "Sincerely,", "Yours,"
    """
    closing_phrases = ["Regards,", "Cheers,", "Thanks,", "Best,", "Sincerely,", "Yours,"]
    # "|".join(...) creates an "OR" list (e.g., Regards,|Cheers,|Thanks...), \s+ looks for
    # one or more whitespace characters (like a newline or space) after the closing.
    # re.escape(phrase) ensures that characters like commas are treated as literal text, not special regex commands.
    # (\w+) defines a capture group to grab the next word, which is assumed to be the sender's name.
    pattern = r"(" + "|".join(re.escape(phrase) for phrase in closing_phrases) + r")\s+(\w+)"
    match = re.search(pattern, email_content, re.IGNORECASE)
    # group(0) is the whole group, like Best, Jon. group(2) is Jon, the sender's name.
    return match.group(2) if match else None