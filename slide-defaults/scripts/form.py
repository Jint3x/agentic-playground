"""The judges' form: reads form.json, builds what a judge is told, and checks what comes back.

form.json has an opening line and questions. Each question has its text ("ask") and its lines: the name of a field
and the words the judge sees. A judge gives one whole number for every line, for the whole presentation.
"at_most_one_per_slide" marks questions where no number can be higher than the number of slides. Judges don't see it.
"""
import hashlib
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SYSTEM = "You record facts about a presentation by filling in a short form. You describe it; you don't judge whether anything is good or bad."


class Form:
    def __init__(self, path=HERE / "form.json"):
        self.content = json.loads(pathlib.Path(path).read_text())
        if found := mistakes_in(self.content):
            raise ValueError(f"{path} cannot be used: " + "; ".join(found))
        self.questions = self.content["questions"]
        self.fields = [field for question in self.questions for field in question["lines"]]
        self.limited = {field for question in self.questions if question.get("at_most_one_per_slide") for field in question["lines"]}
        self.fingerprint = hashlib.sha256(json.dumps([SYSTEM, self.content], sort_keys=True).encode()).hexdigest()[:12]

    def message(self):
        text = [self.content["opening"]]
        for number, question in enumerate(self.questions, 1):
            text += ["", f"{number}. {question['ask']}", *(f"- {words}" for words in question["lines"].values())]
        return "\n".join(text)

    def schema(self):
        """The fields to fill in. Each carries its number and words from the text, so that no value ends up in the wrong place."""
        fields = {field: {"type": "integer", "description": f"{number}. {question['ask'].split('.')[0]}: {words}"}
                  for number, question in enumerate(self.questions, 1) for field, words in question["lines"].items()}
        return {"type": "object", "additionalProperties": False, "required": self.fields, "properties": fields}

    def problems_in(self, filled, slides):
        """List what is wrong with one judge's form. Nothing is ever repaired by guessing."""
        if not isinstance(filled, dict) or set(filled) != set(self.fields):
            return ["the lines differ from the form"]
        wrong = [f"{field}: {value!r} is not a whole number from 0 up" for field, value in filled.items() if type(value) is not int or value < 0]
        return wrong or [f"{field}: {filled[field]}, but there are only {slides} slides" for field in self.fields if field in self.limited and filled[field] > slides]


def mistakes_in(content):
    """Check form.json itself, so that a slip in it shows up before anything is started."""
    questions = content.get("questions") if isinstance(content, dict) else None
    if not isinstance(questions, list) or not questions or not isinstance(content.get("opening"), str):
        return ["the opening or the questions are missing"]
    found, seen = [], set()
    for number, question in enumerate(questions, 1):
        lines = question.get("lines")
        if set(question) - {"at_most_one_per_slide"} != {"ask", "lines"} or not str(question["ask"]).strip() or not isinstance(lines, dict) or not lines:
            found.append(f"question {number}: needs exactly ask and lines")
            continue
        found += [f"question {number}: {field!r} is taken, or has other characters than a-z, 0-9 and _"
                  for field in lines if field in seen or not re.fullmatch(r"[a-z][a-z0-9_]*", field)]
        seen |= set(lines)
    return found
