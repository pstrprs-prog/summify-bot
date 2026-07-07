def summarize(text):

    if len(text) < 1000:
        return text

    return text[:1000] + "\n\n..."