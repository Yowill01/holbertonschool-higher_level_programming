
#!/usr/bin/python3
"""Module that generates personalized invitation files from a template."""
import logging
import sys

logging.basicConfig(
    stream=sys.stdout, level=logging.INFO, format="%(message)s"
)

PLACEHOLDERS = ["name", "event_title", "event_date", "event_location"]


def generate_invitations(template, attendees):
    """Create output_X.txt files by filling the template for each attendee."""
    if not isinstance(template, str):
        logging.error(
            "Invalid input: template must be a string, got {}".format(
                type(template).__name__
            )
        )
        return
    if not isinstance(attendees, list) or not all(
        isinstance(item, dict) for item in attendees
    ):
        logging.error(
            "Invalid input: attendees must be a list of dictionaries"
        )
        return
    if not template:
        logging.error("Template is empty, no output files generated.")
        return
    if not attendees:
        logging.error("No data provided, no output files generated.")
        return

    for index, attendee in enumerate(attendees, start=1):
        content = template
        for key in PLACEHOLDERS:
            value = attendee.get(key)
            if value is None:
                value = "N/A"
            content = content.replace("{" + key + "}", str(value))
        with open("output_{}.txt".format(index), "w") as output_file:
            output_file.write(content)
