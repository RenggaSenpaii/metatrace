import re


def extract_iocs(path):

    with open(
        path,
        "rb"
    ) as file:

        content = file.read().decode(
            errors="ignore"
        )

    ip_pattern = r"(?:\d{1,3}\.){3}\d{1,3}"

    domain_pattern = (
        r"\b(?:[a-zA-Z0-9-]+\.)+(?:com|net|org|io|gov|edu|co|id|ru|cn)\b"
    )

    email_pattern = (
        r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    )

    url_pattern = (
        r"https?://[^\s\"'<>]+"
    )

    ips = list(
        set(
            re.findall(
                ip_pattern,
                content
            )
        )
    )

    domains = list(
        set(
            re.findall(
                domain_pattern,
                content
            )
        )
    )

    emails = list(
        set(
            re.findall(
                email_pattern,
                content
            )
        )
    )

    urls = list(
        set(
            re.findall(
                url_pattern,
                content
            )
        )
    )

    return {

        "ips": ips,
        "domains": domains,
        "emails": emails,
        "urls": urls
    }