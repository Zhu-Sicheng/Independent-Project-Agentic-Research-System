"""Render small export tables without an optional tabulate dependency."""

def md_table(frame):
    def row(values):
        escaped = [str(value).replace("|", r"\|").replace("\n", " ") for value in values]
        return "| " + " | ".join(escaped) + " |"
    return "\n".join([row(frame.columns), row(["---"] * len(frame.columns)),
                      *(row(values) for values in frame.fillna("").itertuples(index=False, name=None))])
