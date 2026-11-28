from helpers import Check, load_answers, norm

KEY = {
    "long_task_on_laptop": (
        {"auto"},
        "The mode interactive sessions start in: a classifier reviews actions instead of you.",
    ),
    "unfamiliar_sensitive_repo": ({"manual", "default"}, "The mode where you answer every prompt yourself."),
    "explore_before_editing": ({"plan"}, "The mode that blocks edits until you approve a plan."),
    "ci_with_allowlist": ({"dontask"}, "The mode that denies anything not pre-approved, instead of asking."),
    "disposable_container": ({"bypasspermissions"}, "Only ever in an isolated container or VM. Deny rules still hold."),
    "flaky_test": (
        {"high"},
        "Getting it right depends on cases that are quick to overlook. Not max: that is for hard problems you leave running.",
    ),
    "quick_rename": ({"low"}, "You are steering every step, so extra deliberation only adds waiting."),
    "everyday_feature": ({"medium"}, "The default is plenty for scoped feature work."),
    "corrected_twice": (
        {"clear-and-reprompt"},
        "A third correction adds to a conversation that already holds two failed attempts.",
    ),
    "one_hard_question": (
        {"ultrathink"},
        "It asks for deeper reasoning on one turn without touching the effort setting.",
    ),
}


def check(work):
    answers, loaded = load_answers(work, "lab-08-choices.toml")
    if answers is None:
        return [loaded]
    out = [Check(key, norm(answers.get(key, "")) in accepted, hint) for key, (accepted, hint) in KEY.items()]
    right = sum(c.ok for c in out)
    if right >= 9:
        for c in out:
            c.ok = True
    return [*out, Check("At least nine of ten", right >= 9, f"{right} of 10.")]
