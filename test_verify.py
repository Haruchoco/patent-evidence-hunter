from hunt import check, norm
docs = {"A": norm("The server places a telephone call to the user when the user enters the area."), "B": norm("Nothing relevant is here.")}
q = "places a telephone call to the user when"
assert check("A", q, docs) == "verified"
assert check("B", q, docs) == "wrong_doc:A"
assert check("A", "places a video call to the user when", docs) == "not_found"
assert check("A", "telephone call", docs) == "too_short"
print("verifier ok")
