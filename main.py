import os

ENTRY = """Subject options:
1. {{first_name}}, quick idea for {{company}}
2. {{trigger}} -> {{outcome}}?
3. Worth a look, {{first_name}}?
4. {{company}} + {{outcome}}

Hi {{first_name}} - saw {{trigger: launch/hiring/post}} at {{company}}; congrats on {{detail only they would know}}. Most {{role}} teams lose {{pain metric}} when {{current process}} breaks at {{moment}}.

{{Product}} helps {{similar company/role}} {{outcome}} by {{mechanism in 6 words}} - e.g. {{proof: result + timeframe}}. No rip-and-replace: works with {{existing tool}}, live in {{timeframe}}.

Open to a 12-min look Thursday? I'll show how it'd work for {{company}}; if not relevant, I'll close the loop.

- {{sender}}, {{title}}
P.S. Prefer proof first? Reply "send" for a 2-min teardown of {{their page/process}}.

Follow-up (day 3):
{{first_name}}, floating this up - if {{pain}} isn't a priority, reply "later" and I'll check back {{month}}. If it is, 12 mins Thursday?
Day 7: Should I close your file, {{first_name}}?
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
